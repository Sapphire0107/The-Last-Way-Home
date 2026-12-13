let scene=[],walls=[],seed=21
function rnd(){seed=seed*16807%2147483647;return seed/2147483647}
const black="101820",trim="253239",panel="344e50",paint="606864",wood="684b39",oak="996848",cream="d7c49a",cold="82afb0",teal="42605f",amber="ffc347",rust="793632"
function b(x,y,z,w,d,h,c,id="set"){scene.push([x,y,z,w,d,h,c,id])}
function block(x,y,w,d){walls.push([x,y,w,d])}
for(let i=0;i<3;i++){
 let o=i*720
 b(o,0,-10,720,560,10,"394749")
 for(let n=0;n<18;n++)b(o+40*n,0,0,1,560,.3,trim)
 for(let n=0;n<14;n++)b(o,n*40,0,720,1,.3,trim)
 b(o,-24,0,720,24,210,paint);b(o,0,0,720,5,70,panel)
 for(let z of [0,68,198])b(o,3,z,720,7,7,black)
 for(let x of [o+76,o+470]){
 b(x,6,80,162,10,113,black);b(x+6,16,86,150,2,101,cold)
 for(let j=0;j<5;j++)b(x+6+j*37,18,86,4,3,102,trim)
 for(let j=0;j<3;j++)b(x,19,100+j*32,161,2,3,trim)
 b(x-5,7,75,172,24,7,teal)
 }
 b(o+265,8,108,180,6,76,wood);b(o+270,14,113,170,3,66,"544039")
 for(let j=0;j<12;j++)b(o+274+rnd()*145,18+j*.4,118+rnd()*33,13+rnd()*10,1,21,j%4?cream:rust)
 b(o,560,0,720,14,32,trim);b(o,560,32,720,16,3,black)
}
for(let [x,y,d] of [[0,0,560],[710,0,320],[710,466,94],[1430,0,100],[1430,239,321],[2150,0,560]]){
 block(x,y,18,d);b(x,y,0,18,d,127,panel);b(x-2,y,127,22,d,6,black)
 for(let j of [y,y+d-14])b(x-4,j,0,26,14,145,trim)
}
function desk(x,y){
 block(x,y,194,70)
 b(x+6,y+6,0,182,60,59,wood);b(x,y,59,194,70,8,oak);b(x,y+70,61,194,2,3,cream)
 for(let j=0;j<3;j++){b(x+10+j*59,y+66,8,55,2,44,"49382e");b(x+30+j*59,y+69,42,14,2,2,cream)}
 for(let j=0;j<5;j++)b(x+117+rnd()*21,y+14+rnd()*13,67+j,30,33,1,j%2?cream:paint)
 b(x+23,y+20,67,35,29,10,black);b(x+19,y+22,78,44,9,6,trim)
 for(let j=0;j<3;j++)b(x+34,y+34+j*4,77,14,2,1,cream)
}
desk(330,115);desk(1090,340);desk(1740,305)
b(366,157,79,9,6,3,"ff4837","led")
for(let [x,y,n] of [[24,18,3],[535,18,3],[780,20,3],[1200,22,3],[1510,22,2],[1950,20,3],[930,220,2],[466,360,2],[1600,278,2]]){
 block(x,y,n*50,44)
 for(let j=0;j<n;j++){
 let a=x+50*j;b(a,y,0,48,44,106,trim)
 for(let k=0;k<4;k++){b(a+2,y+43,k*26+2,44,3,23,teal);b(a+15,y+46,k*26+12,18,1,6,cream);b(a+18,y+47,k*26+6,12,2,3,black)}
 }
}
for(let [x,y] of [[126,382],[798,420],[1790,128]]){
 block(x,y,162,49);b(x,y,0,162,49,25,black);b(x,y,25,162,47,12,"57352f");b(x,y,35,162,10,39,wood)
 for(let i of [0,53,106,154])b(x+i,y,29,8,49,19,trim)
}
for(let j=0;j<65;j++)b(50+rnd()*2050,95+rnd()*425,1,9+rnd()*14,14+rnd()*9,1,j%3?paint:wood)
b(1210,126,2,35,25,2,cream,"photo");b(1213,129,4,29,17,1,teal,"photo")
function actor(id,x,y,c,f,s){
 function p(a,l,z,w,d,h,col){b(x+a*s,y+l*s,z*s,w*s,d*s,h*s,col,id)}
 for(let i of [-13,3]){p(i,-6,0,10,15,39,black);p(i,-7,0,15,18,7,"211d1c")}
 p(-18,-11,30,36,22,46,c);p(-20,-12,31,40,25,13,c);p(-13,-10,77,26,22,23,f)
 p(-14,-11,95,28,23,9,id=="boy"?amber:trim);p(-14,-11,83,8,24,16,id=="boy"?amber:paint)
 p(-15,10,48,12,10,26,c);p(-6,12,47,28,10,10,c);p(21,12,47,8,9,9,f)
 if(id=="zhou"){p(27,11,46,14,11,11,black);p(39,10,45,4,13,13,cream);p(1,12,88,13,2,4,black)}
 if(id=="cop"){p(-16,-15,96,33,32,9,black);p(-6,16,96,9,2,6,cream)}
 if(id=="boy")p(-17,-14,75,31,25,27,amber)
}
actor("zhou",202,274,"946044","dca97c",1)
actor("cop",1100,295,"26394c","ded9c0",1.06)
actor("boy",1600,174,amber,wood,.68)
if(typeof module!="undefined")require("fs").writeFileSync("layout.json",JSON.stringify({scene,walls}))
