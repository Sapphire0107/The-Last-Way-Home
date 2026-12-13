const fs=require("fs"),vm=require("vm"),assert=require("assert")
const ctx=new Proxy({createRadialGradient:()=>({addColorStop(){}})},{get:(a,p)=>a[p]||(()=>{})})
const env={document:{querySelector:()=>({getContext:()=>ctx})},requestAnimationFrame(){}}
vm.runInNewContext(fs.readFileSync("Scene.js","utf8")+"\n"+fs.readFileSync("Play.html","utf8").split("<script>")[1].split("</script>")[0]+`
let n=0
function test(count,k="",goal){
 keys={};hit={};for(let c of k.split(" ").filter(Boolean))keys[c]=hit[c]=1
 for(let i=0;i<count;i++)frame(++n*50)
 if(goal!==s)throw Error("Expected "+goal+" got "+s+" x="+x)
}
test(65,"KeyD",0);test(1,"KeyE",1);test(122,"",2);test(29,"KeyF KeyD",3);test(85,"",9);test(50,"",3);test(45,"Space",4);test(150,"KeyD",4)
for(let j=5;j<=7;j++){test(1,"KeyE",j);test(1,"",j)}
test(95,"KeyD",8);test(1,"KeyR",0)
`,env)
console.log("Preview sequence passed")
