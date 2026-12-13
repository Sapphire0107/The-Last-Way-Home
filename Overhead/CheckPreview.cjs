const fs=require('fs'),vm=require('vm')
const g=new Proxy({createRadialGradient:()=>({addColorStop(){}}),createImageData:()=>({data:new Uint8Array(4)})},{get:(o,p)=>o[p]||(()=>{})})
const canvas=()=>({getContext:()=>g})
vm.runInNewContext(fs.readFileSync('Layout.js','utf8')+'\n'+fs.readFileSync('Play.html','utf8').split('<script>')[1].split('</script>')[0]+`
let n=0
function run(count,k='',expected){
 keys={};hit={}
 for(let a of k.split(' ').filter(Boolean))keys[a]=hit[a]=1
 for(let i=0;i<count;i++)frame(++n*50)
 if(expected!=null&&expected!==stage)throw Error([stage,expected,x,y].join(' '))
}
run(22,'KeyD');run(8,'KeyW');run(1,'KeyE',1);run(112,'',2);run(12,'KeyS KeyF');run(32,'KeyD');run(13,'KeyS');run(20,'KeyD',3)
run(115,'',9);run(45,'',3);run(44,'Space',4)
run(9,'KeyW');run(59,'KeyD');run(20,'KeyW')
for(let i=5;i<8;i++){run(1,'KeyE',i);run(1)}
run(7,'KeyS');run(110,'KeyD',8);run(1,'KeyR',0)
`,{document:{querySelector:canvas,createElement:canvas},requestAnimationFrame(){}})
console.log('Overhead preview passed')
