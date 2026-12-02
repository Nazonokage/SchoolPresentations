import {createInterface} from 'node:readline/promises';
import {stdin,stdout} from 'node:process';
import {spawn} from 'node:child_process';
import {fileURLToPath,pathToFileURL} from 'node:url';
import path from 'node:path';
const base=path.join(fileURLToPath(new URL('.',import.meta.url)),'current');
const prompt=createInterface({input:stdin,output:stdout});
const n=Number(await prompt.question('Current EDP basics module (1-21): '));prompt.close();
if(!Number.isInteger(n)||n<1||n>21){console.error('Enter a module from 1 to 21.');process.exit(1);}
const id=String(n).padStart(2,'0');
console.log('Current lesson: '+path.join(base,'modules',`EDP_M${id}.md`));
if((n>=9&&n<=16)||[18,20,21].includes(n)){
 console.log('Open this HTML page in your browser:');
 console.log(pathToFileURL(path.join(base,'examples','basics',`m${id}.html`)).href);
 console.log('For the slides, open: '+pathToFileURL(path.join(base,'presentations',`EDP_M${id}.html`)).href);
}else{
 const file=n<=5?path.join(base,'examples','prelims',`m${id}.js`):n<=8?path.join(base,'examples','basics','dist',`m${id}.js`):path.join(base,'examples','basics',`m${id}.js`);
 if(n>=6&&n<=8)console.log('Running the supplied compiled TypeScript example. Check/rebuild changed .ts source using the TypeScript setup guide.');
 const child=spawn(process.execPath,[file],{stdio:'inherit'});child.on('exit',code=>process.exitCode=code??1);
}
