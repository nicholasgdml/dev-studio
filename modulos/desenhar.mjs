import fs from 'node:fs';
const [, ,input,out]=process.argv;
if(!input||!out)throw Error('node desenhar.mjs entrada.json destino');
const elements=[], svg=[],ids=new Set();
let W=0,H=0;
const esc=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
for(const [key,x,y,w,h,t,k='box'] of JSON.parse(fs.readFileSync(input,'utf8'))){
 if(!/^[a-zA-Z][\w-]*$/.test(key)||ids.has(key)||![x,y,w,h].every(Number.isFinite)||Math.min(x,y,x+w,y+h)<0||typeof t!=='string'||!['box','title','label','action','arrow'].includes(k)|| (k==='arrow'?(!w&&!h):(w<=0||h<=0)))throw Error('Linha inválida '+key);
 ids.add(key);W=Math.max(W,x,x+w);H=Math.max(H,y,y+h);
 const color=k==='action'?'#2455b9':'#34445b',fill=k==='action'?'#e6efff':'#ffffff';
 function add(type,extra){
 const n=elements.length+1;
 elements.push({id:key+'_'+type,type,x,y,width:w,height:h,angle:0,strokeColor:color,backgroundColor:'transparent',fillStyle:'solid',strokeWidth:1,strokeStyle:'solid',roughness:0,opacity:100,groupIds:k==='box'||k==='action'?['g_'+key]:[],frameId:null,roundness:null,seed:n*739,version:1,versionNonce:n*887,isDeleted:false,boundElements:null,updated:1,link:null,locked:false,...extra});
 }
 if(k==='arrow'){
 add('arrow',{width:Math.abs(w),height:Math.abs(h),points:[[0,0],[w,h]],startBinding:null,endBinding:null,startArrowhead:null,endArrowhead:'arrow',elbowed:false,lastCommittedPoint:null});
 svg.push(`<path d="M${x} ${y} l${w} ${h}" stroke="${color}" marker-end="url(#a)"/>`);continue;
 }
 const box=k==='box'||k==='action';
 if(box){
 add('rectangle',{backgroundColor:fill,roundness:{type:3}});
 svg.push(`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="10" stroke="${color}" fill="${fill}"/>`);
 }
 if(!t)continue;
 const f=k==='title'?24:16,dx=x+(box?14:0),lines=t.split('\n'),lh=f*1.25,dy=y+(h-lh*lines.length)/2;
 if(dy<y)throw Error('Altura insuficiente '+key);
 add('text',{x:dx,y:dy,width:w-(box?28:0),height:lh*lines.length,text:t,originalText:t,fontSize:f,fontFamily:2,textAlign:'left',verticalAlign:'top',containerId:null,lineHeight:1.25,autoResize:false});
 lines.forEach((s,i)=>svg.push(`<text x="${dx}" y="${dy+i*lh+f}" font-size="${f}" fill="${color}">${esc(s)}</text>`));
}
if(!elements.length||['.svg','.excalidraw'].some(ext=>fs.existsSync(out+ext)))throw Error('Cena vazia ou saída já existente');
fs.writeFileSync(out+'.excalidraw',JSON.stringify({type:'excalidraw',version:2,source:'Dev Studio 2.4',elements,appState:{viewBackgroundColor:'#f6f8fc',gridSize:null},files:{}},null,2),{flag:'wx'});
fs.writeFileSync(out+'.svg',`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W+32} ${H+32}" font-family="Arial,sans-serif"><defs><marker id="a" markerWidth="10" markerHeight="10" refX="9" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#34445b"/></marker></defs><rect width="100%" height="100%" fill="#f6f8fc"/>${svg.join('')}</svg>`,{flag:'wx'});
