const boxes=[];
function box(id,x,y,w,h,c,z=0,d=4){boxes.push([id,x,y,w,h,c,z,d])}
let seed=77;function rand(){seed=seed*16807%2147483647;return seed/2147483647}
let ink="0a1116",iron="233238",jade="395456",glass="82afb0",paper="cab997",gold="ffc347";
function b(...a){box("station",...a)}
b(-120,-80,2460,400,"344448",-110,10);
for(let x=-100;x<2300;x+=280){
 b(x,170,280,113,"203b3c",-101); b(x,167,280,5,"112329",-96);
 b(x,271,280,12,ink,-94);b(x,0,12,283,iron,-94);
 for(let j=0;j<85;j++)b(x+rand()*277,rand()*250,1+rand()*3,rand()*19,"293c40",-92,1);
 if(x===460||x===1300||x===1860){
 b(x+75,69,112,215,ink,-80);b(x+82,76,98,205,iron,-75);
 b(x+94,90,74,68,"527172",-70);b(x+89,179,12,5,paper,-66);
 for(let i=0;i<8;i++)b(x+94,90+i*8,74,3,ink,-66);
 }else{
 b(x+40,43,188,111,ink,-81);b(x+45,48,178,101,glass,-77);
 for(let i=0;i<26;i++){let h=rand()*55;b(x+45+i*6.6,149-h,7,h,"527679",-73,1)}
 for(let i=0;i<5;i++)b(x+45+i*43,45,4,107,iron,-70);
 for(let i=0;i<3;i++)b(x+43,50+i*43,182,3,iron,-69);
 b(x+35,151,198,6,"15242a",-66);
 }
 b(x+16,3,5,274,"16252a",-61);
 for(let y of [50,177,260])b(x+14,y,10,4,jade,-57);
 b(x+65,20,128,9,ink,-15);b(x+71,29,116,4,"c8fff0",-15);
}
b(-200,284,2650,65,"19272e",-20,230);
for(let x=10;x<2200;x+=48)b(x,283,46,2,jade,-15,125);
for(let y of [3,11,17])b(-100,y,2500,4,ink,-50);
for(let x of [15,664,1100,1560,1640]){
 b(x,142,72,141,ink,-46,44);
 for(let i=0;i<4;i++){b(x+3,145+i*34,66,31,jade,-21);b(x+25,150+i*34,22,7,"848f7c",-17);b(x+27,161+i*34,18,4,ink,-17)}
}
for(let x of [325,1180]){
 b(x,219,158,65,iron,-40,45);b(x-6,214,170,8,ink,-36,60);
 for(let i=0;i<10;i++)b(x+92+rand()*7,212-i*2,42,2,i%2?paper:"726957",-32);
 b(x+15,207,33,7,ink,-30);b(x+12,201,39,5,ink,-30);
}
box("led",353,208,5,3,"ff4837",-24)
box("photo",1360,274,20,9,paper,8)
function person(id,coat,face,hair,s=1){
 function p(x,y,w,h,c,z=4){box(id,x*s,(y-105)*s,w*s,h*s,c,z,8)}
 p(-12,48,10,55,ink);p(3,48,10,55,"172128");p(-12,99,15,6,ink);p(3,99,16,6,ink);
 p(-15,24,30,44,coat,10);p(-18,46,35,23,coat,11);p(8,27,4,37,iron,15);
 p(-8,3,20,20,face,11);p(10,12,5,4,face,12);p(-10,0,22,7,hair,16);p(-11,5,9,15,hair,16);
 p(-14,21,27,7,coat,18);p(-11,30,11,25,iron,18);p(-4,46,26,10,coat,23);p(21,47,7,7,face,24);
 if(id==="zhou"){p(6,10,7,3,ink,17);p(-8,5,10,3,"b4b1a4",19);p(26,45,13,9,ink,28);p(37,45,3,9,paper,29)}
 if(id==="cop"){p(-14,-3,28,9,ink,20);p(-10,5,30,4,ink,21);p(3,-1,5,5,paper,22);p(-16,52,32,5,ink,30)}
 if(id==="boy"){p(-15,-3,27,29,gold,19);p(6,6,8,15,ink,23);p(-19,55,38,19,gold,26)}
}
person("zhou","89624b","d1a580","55585a")
person("cop","263b50","c6c4af",ink,1.08)
person("boy",gold,"e4a98a",gold,.64)
if(typeof module!=="undefined")module.exports=boxes
