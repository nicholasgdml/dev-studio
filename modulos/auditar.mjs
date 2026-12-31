import fs from 'node:fs';
const [mode,file,matrix]=process.argv.slice(2);
const defaults=new URL('./acoes.json',import.meta.url);
const read=p=>JSON.parse(fs.readFileSync(p,'utf8').replace(/^\uFEFF/,''));
const ok=x=>typeof x==='string'&&!!x.trim();
const requireThat=(b,msg)=>{if(!b)throw Error(msg)};
const blank=()=>({caminho:'',inicio:'',resultado:'',revisao:'',validado:false});
function inspect(){
 const d=read(file);
 requireThat(d.type==='excalidraw'&&Array.isArray(d.elements),'Cena inválida');
 let map=new Map();
 for(const e of d.elements.filter(e=>!e.isDeleted)){
 requireThat(ok(e.id)&&!map.has(e.id),'ID vazio ou duplicado');
 map.set(e.id,e);
 }
 requireThat(map.size,'Cena vazia');return map;
}
function run(){
 const source=mode==='verificar'?process.argv[5]:matrix;
 const actions=read(source||defaults);
 requireThat(Array.isArray(actions)&&actions.length,'Informe as ações do projeto');
 const keys=new Set();
 const normalize=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().trim();
 const seeds=actions.map(({id,acao,termos,obrigatoria})=>{
  requireThat(ok(id)&&/^[a-z0-9_-]+$/.test(id)&&!keys.has(id)&&ok(acao)&&
   Array.isArray(termos)&&termos.length&&termos.every(ok)&&typeof obrigatoria==='boolean','Ação inválida ou duplicada');
  keys.add(id);
  return [id,acao,termos.map(normalize),obrigatoria];
 });
 if(mode==='iniciar'){
 const itens=seeds.map(([id,acao])=>({id,acao,fonte:'',perfil:'',condicao:'',destino:'',justificativa:'',confirmacao:'',falha:'',retorno:'',desktop:blank(),celular:blank()}));
 fs.writeFileSync(file,JSON.stringify({escopo:'',inventarioConferido:false,revisor:'',itens},null,2),{flag:'wx'});return;
 }
 requireThat(['procurar','verificar'].includes(mode),'Use iniciar matriz.json, procurar cena.excalidraw ou verificar cena.excalidraw matriz.json');
 const map=inspect();
 if(mode==='procurar'){
 console.log('# Rótulos candidatos • revisão humana pendente\n');
 for(const [,label,terms] of seeds){
 let ids=[];
 for(const [id,e] of map){
 if(e.type!=='text')continue;
 const s=normalize(e.text);
 if(s.length<=65&&terms.some(t=>s.includes(t)))ids.push(id);
 }
 console.log('- '+label+' — '+(ids.join(', ')||'sem rótulo explícito reconhecido'));
 }return;
 }
 const m=read(matrix),pending=[],seen=new Set();let reviewed=0,except=0;
 requireThat(Array.isArray(m.itens),'Matriz inválida');
 if(!ok(m.escopo)||!ok(m.revisor)||m.inventarioConferido!==true)pending.push('Conferir escopo, inventário e revisor.');
 for(const row of m.itens){
 const id=row.id;
 requireThat(ok(id)&&/^[a-z0-9_-]+$/.test(id)&&!seen.has(id),'ID de ação inválido ou duplicado');
 seen.add(id);
 const seed=seeds.find(([key])=>key===id);
 if(seed&&seed[1]!==row.acao)pending.push(id+' — ação diferente da lista original');
 const missing=['acao','fonte'].filter(k=>!ok(row[k]));
 if(['fora-do-escopo','retirada-aprovada'].includes(row.destino)){
 if(!ok(row.justificativa)||seeds.some(([key,,,required])=>key===id&&required))missing.push('decisão de escopo ou ação solicitada');
 if(!missing.length){except++;console.log('- Exceção declarada — '+id+' • '+row.justificativa)}
 }else{
 if(!['manter','mover','unificar','automatizar'].includes(row.destino))missing.push('destino');
 for(const k of ['perfil','condicao','confirmacao','falha','retorno'])if(!ok(row[k]))missing.push(k);
 const ids=new Set();
 for(const device of ['desktop','celular']){
 const v=row[device]||{};
 if(!ok(v.caminho)||!ok(v.revisao)||v.validado!==true)missing.push(device+' sem revisão');
 for(const k of ['inicio','resultado']){
 const e=map.get(v[k]);
 if(!e||ids.has(v[k])||e.opacity===0||!(e.width>0&&e.height>0))missing.push(device+' '+k+' inválido');
 ids.add(v[k]);
 }
 }
 if(!missing.length)reviewed++;
 }
 if(missing.length)pending.push(id+' — '+missing.join(', '));
 }
 for(const [id] of seeds)if(!seen.has(id))pending.push('Linha obrigatória ausente — '+id);
 console.log('\n## Auditoria documental\n\nItens revisados em ambas as larguras: '+reviewed+'. Exceções: '+except+'. Pendências agrupadas: '+pending.length+'.');
 pending.forEach(s=>console.log('- '+s));
 if(pending.length)process.exitCode=2;
}
try{run()}catch(e){console.error(e.message);process.exitCode=1}
