import fs from 'node:fs/promises';
import {FileBlob,SpreadsheetFile} from '@oai/artifact-tool';
const path=process.argv[2];
const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(path));
console.log((await wb.inspect({kind:'sheet',include:'id,name',maxChars:1500})).ndjson);
wb.recalculate();
for (const [name,range] of [['README','A1:A12'],['Summary','A1:G9'],...(process.argv[3]==='after'?[['Clauses','AL1:AP8'],['Codebook_fields','A29:B30']]:[])]) {
 const pic=await wb.render({sheetName:name,range,scale:1,format:'png'});
 await fs.writeFile(new URL(`./${process.argv[3]||'before'}_${name}.png`,import.meta.url),new Uint8Array(await pic.arrayBuffer()));
}
