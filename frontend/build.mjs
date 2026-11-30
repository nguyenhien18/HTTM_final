import {build, context} from 'esbuild';
import {readFile, writeFile, mkdir} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import path from 'node:path';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const output = path.join(root, 'app', 'static');
const options = {
  absWorkingDir: root, entryPoints: ['frontend/src/main.jsx'], outfile: path.join(output, 'assets', 'app.js'),
  bundle: true, format: 'iife', target: ['es2020'], jsx: 'automatic', minify: true,
  define: {'process.env.NODE_ENV': '"production"'}, legalComments: 'eof',
  plugins: [{name: 'html', setup(builder) {
    builder.onEnd(async result => {
      if (result.errors.length) return;
      const [js, css, template] = await Promise.all([
        readFile(path.join(output, 'assets', 'app.js')), readFile(path.join(output, 'assets', 'app.css')),
        readFile(path.join(root, 'frontend', 'index.html'), 'utf8')
      ]);
      const hash = createHash('sha256').update(js).update(css).digest('hex').slice(0, 12);
      await writeFile(path.join(output, 'index.html'), template.replaceAll('__ASSET_HASH__', hash));
      console.log(`React build ready: app/static (revision ${hash})`);
    });
  }}]
};
await mkdir(path.join(output, 'assets'), {recursive: true});
if (process.argv.includes('--watch')) {
  const watcher = await context(options); await watcher.watch();
  console.log('Watching frontend/src. Open the FastAPI app and reload after changes.');
} else await build(options);
