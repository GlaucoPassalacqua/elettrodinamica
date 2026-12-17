// Verifica indipendente delle viste ortogonali e tavola a partire dalle mesh CAD.
// Richiede solo Node.js e il file build/tavola.json prodotto da vista.py.
const fs=require('fs'),path=require('path'),zlib=require('zlib'),assert=require('assert/strict');
const data=JSON.parse(fs.readFileSync(path.join(__dirname,'../build/tavola.json'),'utf8'));
const palette={blu:0x29516a,azzurro:0x7eacc3,verde:0x179787,ambra:0xf9a94c,acciaio:0xc2d1d9,metallo:0x98abba,legno:0xe4c89e,nero:0x273945,avorio:0xf8f2db,rame:0xda7440};
const {cos,sin,PI,max,min,ceil,floor,abs,hypot}=Math;
const unpack=(s,F)=>{const a=Buffer.from(s,'base64');return new F(a.buffer,a.byteOffset,a.length/2)};
const meshes=data.map(([group,c,pivot,spin,p,f])=>{
 const pts=Array.from(unpack(p,Int16Array),x=>x/100),tris=unpack(f,Uint16Array);
 assert.equal(pts.length%3,0);assert.equal(tris.length%3,0);
 for(let i of tris)assert.ok(i<pts.length/3);
 return {group,c,pivot,spin,pts,tris}
});
const W=2880,H=1680,scale=4.94;
let depth=new Float32Array(W*H).fill(-10000),color=new Uint32Array(W*H),normal=new Float32Array(W*H*3);
function triangle(a,b,c,shade){
 let x=b[0]-a[0],y=b[1]-a[1],z=b[2]-a[2],u=c[0]-a[0],v=c[1]-a[1],w=c[2]-a[2],D=x*v-y*u;
 if(D>=-1e-8)return;
 let nx=z*v-y*w,ny=x*w-z*u,nz=-D,L=hypot(nx,ny,nz);nx/=L;ny/=L;nz/=L;
 let gain=.72+.35*max(0,nz*.74-ny*.6-nx*.34)-.10*ny+.055*nx;
 let r=min(255,(shade>>16)*gain)|0,g=min(255,((shade>>8)&255)*gain)|0,bv=min(255,(shade&255)*gain)|0;
 const co=r*65536+g*256+bv;
 let i0=max(0,ceil(min(a[0],b[0],c[0]))),i1=min(W-1,floor(max(a[0],b[0],c[0]))),j0=max(0,ceil(min(a[1],b[1],c[1]))),j1=min(H-1,floor(max(a[1],b[1],c[1])));
 for(let j=j0;j<=j1;++j)for(let i=i0;i<=i1;++i){
   let s=((i-a[0])*v-(j-a[1])*u)/D,t=(x*(j-a[1])-y*(i-a[0]))/D;
   if(s<0||t<0||s+t>1)continue;
   let d=a[2]+s*z+t*w,k=i+W*j;
   if(d>depth[k]){depth[k]=d;color[k]=co;normal[k*3]=nx;normal[k*3+1]=ny;normal[k*3+2]=nz}
 }
}
function draw(mode,n,doRender=false){
 let az=[.58,2.81,2.45,-1.23,-.81][mode],el=[.53,.61,.66,.29,.26][mode];
 let [tx,ty,tz]=mode===4?[0,2,0]:mode===3?[0,-9,-145]:[35,-49,0];
 let xmin=1e5,xmax=-1e5,ymin=1e5,ymax=-1e5;
 function proj(x,y,z){
   x-=tx;y-=ty;z-=tz;
   let X=x*sin(az)+z*cos(az),Y=sin(el)*(x*cos(az)-z*sin(az))+y*cos(el),Z=cos(el)*(-x*cos(az)+z*sin(az))+y*sin(el);
   xmin=min(xmin,X);xmax=max(xmax,X);ymin=min(ymin,Y);ymax=max(ymax,Y);
   return [W/2+scale*X,H/2-scale*Y,scale*Z]
 }
 for(let {group,c,pivot,spin,pts,tris} of meshes){
   if(mode===4?!['prova','mobile'].includes(group):!['fisso','rotore','guida','ottico',['G27','A16','R16','G27'][mode],mode===0||mode===3?'campo':'sonda'].includes(group))continue;
   let p=[],a=spin*2*PI*n,off=group==='guida'?[27/31,16/68,-16/68,27/31][mode]*(n-[50,15,15,0][mode]):0;
   for(let i=0;i<pts.length;i+=3){
     const x=pts[i],y=pts[i+1];
     p.push(proj(x*cos(a)-y*sin(a)+pivot[0],y*cos(a)+x*sin(a)+pivot[1]+(group==='mobile'?n:0),pts[i+2]+off))
   }
   if(doRender)for(let i=0;i<tris.length;i+=3)triangle(p[tris[i]],p[tris[i+1]],p[tris[i+2]],palette[c]);
 }
 if(mode!==3){
  const limit=[515,540,580,207,67][mode]*.5;
  assert.ok(max(abs(xmin),abs(xmax))<limit && max(abs(ymin),abs(ymax))<limit*(mode===4?.96:.66));
 }
 console.log('Vista',mode,'giri o mm',n,'limiti',...[xmin,xmax,ymin,ymax].map(Math.round));
 if(!doRender)return;
 // Spire in sezione circolare sul guscio da 40.
 const V=(i,j,k)=>proj((20.435+.433*cos(PI*j/6))*cos(i*PI/84),(20.435+.433*cos(PI*j/6))*sin(i*PI/84),(k-49.5)*27/31+.433*sin(PI*j/6));
 for(let k=0;k<n;k++)for(let i=0;i<168;i++)for(let j=0;j<12;j++){
  const a=V(i,j,k),b=V(i+1,j,k),c=V(i+1,j+1,k),d=V(i,j+1,k);
  triangle(a,b,c,palette.rame);triangle(a,c,d,palette.rame)
 }
}
for(let i=0;i<5;i++)for(let n of [0,[100,30,30,1,5][i]])draw(i,n);
draw(0,62,true);
const offsets=[];
for(let n=0;n<40;n++){let r=2+68*(n/40)**2,dx=Math.round(cos(2.4*n)*r),dy=Math.round(sin(2.4*n)*r);offsets.push([dx,dy,dx+dy*W,r])}
const rows=Buffer.alloc((W/2*3+1)*H/2);
function pixel(k,i,j){
 if(!color[k])return [242,246,247];
 let sum=0;
 for(let [x,y,t,r] of offsets){
   let dz=depth[k+t]-depth[k];
   if(!Number.isFinite(dz)||dz< -100||dz>400)continue;
   let d=(x*normal[3*k]+y*normal[3*k+1]+dz*normal[3*k+2])/Math.sqrt(dz*dz+r*r);
   sum+=max(0,d-.07)/(1+abs(dz)/70);
 }
 let v=1-min(.40,sum*.022),co=color[k];return [(co>>16)*v,((co>>8)&255)*v,(co&255)*v]
}
for(let j=0;j<H;j+=2)for(let i=0;i<W;i+=2){
 let k=j*W+i,N=j/2*(W/2*3+1)+1+3*i/2;
 let a=pixel(k),b=pixel(k+1),c=pixel(k+W),d=pixel(k+W+1);
 for(let h=0;h<3;h++)rows[N+h]=Math.round((a[h]+b[h]+c[h]+d[h])/4)
}
function chunk(t,b){
 const buf=Buffer.alloc(b.length+12);buf.writeUInt32BE(b.length);buf.write(t,4);b.copy(buf,8);
 let crc=-1;for(let x of buf.subarray(4,b.length+8)){crc^=x;for(let j=0;j<8;j++)crc=(crc>>>1)^((crc&1)?0xedb88320:0)}
 buf.writeUInt32BE((crc^-1)>>>0,b.length+8);return buf
}
const ih=Buffer.alloc(13);ih.writeUInt32BE(W/2);ih.writeUInt32BE(H/2,4);ih[8]=8;ih[9]=2;
fs.writeFileSync(path.join(__dirname,'Montaggio.png'),Buffer.concat([Buffer.from('89504e470d0a1a0a','hex'),chunk('IHDR',ih),chunk('IDAT',zlib.deflateSync(rows)),chunk('IEND',Buffer.alloc(0))]));
