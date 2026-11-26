// Chạy từng khối trong Neo4j Browser sau khi nạp data/kb/.

// 1. Số nút theo loại, chỉ trong namespace của DiaLearn.
MATCH (n:DLNode {kb_id:'dialearn-v2'})
RETURN n.kind AS kind, count(*) AS nodes ORDER BY kind;

// 2. Số cạnh theo loại.
MATCH (:DLNode {kb_id:'dialearn-v2'})-[r]->(:DLNode {kb_id:'dialearn-v2'})
RETURN type(r) AS relation, count(*) AS edges ORDER BY relation;

// 3. Đồ thị nguồn của một thẻ web.
MATCH (d:DLDocument {kb_id:'dialearn-v2',card_id:'K33'})
      -[r:MENTIONS|SOURCED_FROM]->(n)
RETURN d,r,n;

// 4. Quan hệ G01 và các thẻ bằng chứng.
MATCH p=(a:DLEntity {kb_id:'dialearn-v2'})
  -[r:MAY_CAUSE_COMPLICATION {relation_id:'G01'}]->(b:DLEntity {kb_id:'dialearn-v2'})
  -[e:SUPPORTED_BY]->(d:DLDocument {kb_id:'dialearn-v2'})
  -[:SOURCED_FROM]->(s:DLSource {kb_id:'dialearn-v2'})
WHERE r.kb_id='dialearn-v2' AND e.kb_id=r.kb_id AND e.relation_id=r.relation_id
RETURN p,d.card_id;

// 5. Thẻ PDF và vị trí nguồn; nội dung đầy đủ ở thuộc tính body.
MATCH (d:DLDocument {kb_id:'dialearn-v2'})-[:SOURCED_FROM]->(s:DLSource {source_kind:'book'})
RETURN d.card_id,d.label,d.locator,d.source_link,s.url ORDER BY d.card_id;

// 6. Trạng thái vector index do ứng dụng tạo khi embedding đã sẵn sàng.
SHOW VECTOR INDEXES;
