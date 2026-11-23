"""Fetch selected web/PDF sources and build traceable Vietnamese KB entries."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import date
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
import unicodedata
from urllib.parse import quote, urlsplit
from urllib.robotparser import RobotFileParser

from lxml import html
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
AGENT = 'DiaLearnMAS'
HOSTS = frozenset({'www.niddk.nih.gov', 'www.nhs.uk', 'www.vinmec.com', 'iris.who.int'})
LIMIT = 12 * 1024 * 1024


def allowed(url):
    location = urlsplit(url)
    if (location.scheme != 'https' or location.netloc.lower() not in HOSTS
            or location.username or location.password):
        raise ValueError(f'URL ngoài danh mục HTTPS: {url}')
    return location.netloc


def download(url, output):
    host = allowed(url)
    for _ in range(4):
        result = subprocess.run(
            ['curl', '--silent', '--show-error', '--connect-timeout', '10', '--max-time', '24',
             '--max-filesize', str(LIMIT), '--proto', '=https', '--user-agent',
             f'{AGENT}/2.1 (educational KB; source verification)', '--output', str(output),
             '--write-out', '%{http_code} %{redirect_url}', url],
            check=True, capture_output=True, text=True, timeout=30,
        )
        status, _, redirect = result.stdout.partition(' ')
        if status.startswith('3') and redirect:
            if allowed(redirect) != host:
                raise ValueError(f'Không theo chuyển hướng khác máy chủ: {redirect}')
            url = redirect
            continue
        return int(status), output.read_bytes()
    raise ValueError('Quá nhiều chuyển hướng')


def fetch_bytes(url):
    host = allowed(url)
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / 'response'
        status, robots = download(f'https://{host}/robots.txt', path)
        if status not in {200, 404}:
            raise ValueError(f'robots.txt trả HTTP {status}')
        parser = RobotFileParser()
        if status == 200:
            parser.parse(robots.decode('utf-8', errors='replace').splitlines())
        if status == 200 and not parser.can_fetch(AGENT, url):
            raise ValueError(f'robots.txt không cho phép tải: {url}')
        status, data = download(url, path)
        if status != 200 or len(data) > LIMIT:
            raise ValueError(f'Nguồn trả HTTP {status} hoặc vượt dung lượng: {url}')
        return data


def normalized(value):
    return ' '.join(unicodedata.normalize('NFKC', value).replace('\u00ad', '').split())


def extract_web(data):
    root = html.fromstring(data, parser=html.HTMLParser(encoding='utf-8'))
    for node in root.xpath('//script|//style|//nav|//header|//footer|//aside|//noscript'):
        if node.getparent() is not None:
            node.drop_tree()
    scope = (root.xpath('//main') or root.xpath('//article') or root.xpath('//body') or [root])[0]
    title = next((normalized(node.text_content()) for node in scope.xpath('.//h1') if normalized(node.text_content())), '')
    if not title:
        title = normalized(' '.join(root.xpath('//title/text()')))
    sections = []
    current = {'heading': title, 'anchor': '', 'blocks': []}
    for node in scope.xpath('.//h2|.//h3|.//h4|.//p|.//li'):
        value = normalized(node.text_content())
        if not value:
            continue
        if node.tag in {'h2', 'h3', 'h4'}:
            if current['blocks']:
                sections.append(current)
            anchor = node.get('id') or next((p.get('id') for p in node.iterancestors()
                                            if p.get('id') and p.tag in {'section', 'div'}), '')
            current = {'heading': value, 'anchor': anchor, 'blocks': []}
        elif len(value) >= 24 and not node.xpath('./ul|./ol'):
            current['blocks'].append(value)
    if current['blocks']:
        sections.append(current)
    return title, sections


def snapshot(source, cache, offline):
    name = source['id']
    allowed(source['url'])
    if source.get('download'):
        allowed(source['download'])
    if not re.fullmatch(r'[a-z0-9-]+', name):
        raise ValueError(f'ID nguồn không hợp lệ: {name}')
    is_book = source.get('kind') == 'book'
    path = cache / (name + ('.pdf' if is_book else '.html'))
    if offline:
        payload = path.read_bytes()
    else:
        payload = fetch_bytes(source.get('download', source['url']))
    if is_book:
        if not payload.startswith(b'%PDF-'):
            raise ValueError(f'{name}: nguồn tải về không phải PDF')
        from io import BytesIO
        reader = PdfReader(BytesIO(payload))
        title = source['title']
        sections = [{'page': number, 'blocks': [normalized(page.extract_text() or '')]}
                    for number, page in enumerate(reader.pages, 1)]
    else:
        title, sections = extract_web(payload)
        if not sections:
            raise ValueError(f'{name}: không tìm thấy nội dung bài viết')
    if not offline:
        path.write_bytes(payload)
    return {'id': name, 'title': title, 'sha256': hashlib.sha256(payload).hexdigest(),
            'bytes': len(payload), 'sections': sections}


def atomic_json(path, value):
    with tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=path.parent, delete=False) as output:
        json.dump(value, output, ensure_ascii=False, indent=2)
        output.write('\n')
        temporary = Path(output.name)
    temporary.replace(path)


def make_cards(sources, snapshots, selections, originals, checked):
    source_by_id = {s['id']: s for s in sources}
    original_by_id = {c['id']: c for c in originals}
    cards, updates = [], {}
    seen_ids, seen_text, seen_passages = set(), {c['text'] for c in originals}, set()
    source_counts = dict.fromkeys(source_by_id, 0)
    quote_words = dict.fromkeys(source_by_id, 0)
    for row in selections:
        card_id = row['id']
        if not re.fullmatch(r'K\d+', card_id) or card_id in seen_ids:
            raise ValueError('ID thẻ không hợp lệ hoặc trùng: ' + card_id)
        seen_ids.add(card_id)
        source = source_by_id[row['source']]
        document = snapshots[row['source']]
        page, section = row.get('page'), row['section']
        matches = [s for s in document['sections']
                   if (s['page'] == page if page else s.get('heading') == section)]
        if 'starts_with' in row:
            matches = [s for s in matches if s['blocks'][0].startswith(row['starts_with'])]
        if len(matches) != 1:
            raise ValueError(f'{card_id}: cần đúng một mục nguồn "{section}", tìm được {len(matches)}')
        selected = matches[0]
        passage = ' '.join(selected['blocks'])
        if page:
            start = passage.index(row['start'])
            end = passage.index(row['end'], start + len(row['start']))
            passage = passage[start:end].strip()
        if len(passage) < 40:
            raise ValueError(f'{card_id}: đoạn nguồn quá ngắn')
        digest = hashlib.sha256(passage.encode()).hexdigest()
        key = (row['source'], digest)
        if key in seen_passages:
            raise ValueError(f'{card_id}: đoạn nguồn bị trùng')
        seen_passages.add(key)
        source_counts[row['source']] += 1
        source_link = source.get('download', source['url'])
        if page:
            source_link += '#page=' + str(page)
        elif selected['anchor'] and selected['anchor'] not in {'maincontent', 'content', 'main'}:
            source_link += '#' + quote(selected['anchor'], safe='')
        else:
            source_link += '#:~:text=' + quote(section, safe='').replace('-', '%2D')
        provenance = {'source_id': source['id'], 'publisher': source['site'], 'section': section,
                      'source_link': source_link, 'source_sha256': document['sha256'],
                      'passage_sha256': digest, 'source_checked': checked,
                      'locator': f'PDF tr.{page} · {section}' if page else f'Mục: {section}'}
        if page:
            provenance['pdf_page'] = page
        if 'quote' in row:
            excerpt = normalized(row['quote'])
            if not excerpt or excerpt not in passage:
                raise ValueError(f'{card_id}: không tìm thấy trích đoạn nguyên văn ở mục/trang đã chọn')
            quote_words[row['source']] += len(excerpt.split())
            if quote_words[row['source']] > 25:
                raise ValueError(f'{card_id}: đã vượt giới hạn trích đoạn của tài liệu')
            provenance.update(quote_excerpt=excerpt,
                              quote_lang='vi' if source['site'] == 'Vinmec' else 'en')
        if card_id in original_by_id:
            if original_by_id[card_id]['url'] != source['url'] or 'text' in row:
                raise ValueError(f'{card_id}: bản gốc chỉ được bổ sung vị trí nguồn')
            updates[card_id] = provenance
            continue
        if row['text'] in seen_text:
            raise ValueError(f'{card_id}: nội dung thẻ bị trùng')
        seen_text.add(row['text'])
        cards.append(dict(provenance, id=card_id, title=row['title'], text=row['text'],
                          entities=row['entities'], topics=row['topics'], kind=source.get('kind', 'web'),
                          source_title=source.get('title') or document['title'], url=source['url'],
                          accessed=checked, extraction='verified_section_vietnamese_summary',
                          content_sha256=hashlib.sha256(row['text'].encode()).hexdigest()))
    unused = [name for name, count in source_counts.items() if not count]
    if unused:
        raise ValueError('Nguồn chưa có đoạn được chọn: ' + ', '.join(unused))
    return {'cards': cards, 'original_locators': updates,
            'snapshots': [{k: v for k, v in s.items() if k != 'sections'} for s in snapshots.values()]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache', type=Path, default=ROOT / 'tmp' / 'kb_sources')
    parser.add_argument('--offline', action='store_true', help='Read downloaded source snapshots')
    parser.add_argument('--inspect', action='store_true', help='Write parsed sections for source selection')
    parser.add_argument('--source', action='append', help='Only inspect these IDs, repeatable')
    parser.add_argument('--checked-on', type=date.fromisoformat, default=date.today(), help='Source verification date')
    parser.add_argument('--accept-source-changes', action='store_true',
                        help='Accept changed source passages after checking the Vietnamese summaries')
    args = parser.parse_args()
    if args.source and not args.inspect:
        parser.error('--source is only supported with --inspect')
    sources = json.loads((DATA / 'kb_ingest_sources.json').read_text(encoding='utf-8'))
    if args.source:
        requested = set(args.source)
        sources = [source for source in sources if source['id'] in requested]
        if requested != {source['id'] for source in sources}:
            parser.error('Unknown source ID')
    args.cache.mkdir(parents=True, exist_ok=True)
    failed = []
    snapshots = {}
    with ThreadPoolExecutor(max_workers=5) as executor:
        pending = [executor.submit(snapshot, source, args.cache, args.offline) for source in sources]
        for source, future in zip(sources, pending):
            try:
                data = future.result()
                snapshots[source['id']] = data
                print(source['id'], len(data['sections']), data['title'], flush=True)
                if args.inspect:
                    atomic_json(args.cache / (source['id'] + '.sections.json'), data)
            except Exception as exc:
                failed.append(source['id'])
                print(f"{source['id']}: {type(exc).__name__}: {exc}", flush=True)
    if failed:
        raise SystemExit('Nguồn chưa xử lý được: ' + ', '.join(failed))
    if args.inspect:
        return
    selected = json.loads((DATA / 'kb_passages.json').read_text(encoding='utf-8'))
    originals = json.loads((DATA / 'knowledge.json').read_text(encoding='utf-8'))
    generated = make_cards(sources, snapshots, selected, originals, args.checked_on.isoformat())
    target = DATA / 'kb_imported.json'
    if target.exists() and not args.accept_source_changes:
        previous = json.loads(target.read_text(encoding='utf-8'))
        old_hashes = {c['id']: c['passage_sha256'] for c in previous['cards']}
        old_hashes.update({k: c['passage_sha256'] for k, c in previous['original_locators'].items()})
        current = [*generated['cards'], *[dict(c, id=k) for k, c in generated['original_locators'].items()]]
        changed = [c['id'] for c in current if c['id'] in old_hashes and c['passage_sha256'] != old_hashes[c['id']]]
        if changed:
            raise SystemExit('Đoạn nguồn đã đổi, kiểm tra bản tóm lược trước khi nhập lại: ' + ', '.join(changed))
    atomic_json(target, generated)
    print(f"Đã ghi {len(generated['cards'])} thẻ mới và {len(generated['original_locators'])} vị trí nguồn.", flush=True)


if __name__ == '__main__':
    main()
