import {fileURLToPath} from 'node:url';
import {readdir,readFile} from 'node:fs/promises';
import {execFileSync} from 'node:child_process';
for(const dir of ['src','tools','tests'])for(const file of await readdir(new URL(`../${dir}/`,import.meta.url)))if(file.endsWith('.mjs'))execFileSync(process.execPath,['--check',fileURLToPath(new URL(`../${dir}/${file}`,import.meta.url))],{stdio:'inherit'});
for(const file of await readdir(new URL('../schemas/',import.meta.url)))if(file.endsWith('.json'))JSON.parse(await readFile(new URL(`../schemas/${file}`,import.meta.url),'utf8'));
console.log('Syntax and schema JSON parsing OK');
