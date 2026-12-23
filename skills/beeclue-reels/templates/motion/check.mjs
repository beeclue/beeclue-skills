import fs from 'node:fs';
import {choose} from './choose.mjs';
import path from 'node:path';
import {spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
const here=path.dirname(fileURLToPath(import.meta.url));
export function route(data) {
  if (data.engine && !['auto','hyperframes','remotion'].includes(data.engine)) throw Error('Unknown renderer');
  if (data.engine && data.engine!=='auto') return data.engine;
  if(['html','gsap','hyperframes'].includes(data.format))return 'hyperframes';
  const result=choose(data);
  if(!['hyperframes','remotion'].includes(result.engine))throw Error('Use the renderer guide for native workflows. Selection: '+JSON.stringify(result));
  return result.engine;
}
function luminance(hex){
  if(!/^#[0-9a-f]{6}$/i.test(hex)) throw Error('Use #RRGGBB');
  return hex.slice(1).match(/../g).map(v=>parseInt(v,16)/255).reduce((sum,c,i)=>
    sum+[.2126,.7152,.0722][i]*(c<=.04045?c/12.92:((c+.055)/1.055)**2.4),0);
}
export function audit(d) {
  const errors=[],review=[],engine=route(d);
  const require=(condition,message)=>{if(!condition) errors.push(message)};
  if(engine==='hyperframes'){
    require(Boolean(d.project && fs.existsSync(path.resolve(d.project,'index.html'))),'Missing trusted HTML project');
    return {engine,errors,review};
  }
  const asset=(src)=>{
    if(!src || src.split(/[\\/]/).includes('..') || /^([a-z]+:|\/)/i.test(src))return false;
    const file=path.join(here,'public',src);
    return fs.existsSync(file)&&fs.statSync(file).isFile()&&fs.realpathSync(file).startsWith(fs.realpathSync(path.join(here,'public'))+path.sep);
  };
  require(['proof','production'].includes(d.mode),'Set mode');
  require(Number.isInteger(d.fps)&&d.fps>0&&d.duration>0,'Check timing');
  const roles=new Set(d.lines.map(l=>l.role));
  require(roles.size>=(d.minimumNarrators??1),'Missing narrator');
  for(const palette of [d.palette,d.altPalette||['#182937','#fff6df','#ffb85b']]){
    const [bg,fg,accent]=palette.map(luminance);
    const ratio=x=>(Math.max(bg,x)+.05)/(Math.min(bg,x)+.05);
    require(ratio(fg)>=4.5&&ratio(accent)>=3,'Text or accent contrast too low');
  }
  for(const scenes of [d.scenes,...(d.altScenes?[d.altScenes]:[])]){
    let cut=0;
    for(const [i,s] of scenes.entries()){
      require(s.start===cut && s.end>s.start,'Gap or overlap at scene '+i);
      require(['web','type','lens','image','video'].includes(s.kind),'Unsupported scene '+i);
      if(['image','video'].includes(s.kind))require(asset(s.media),'Check footage '+i);
      if(s.kind==='web'&&s.items)require(s.items.length===6,'Web scene needs six items');
      if(!s.cue||!s.shot)review.push('Specify shot and sound at '+s.start);
      if(s.end-s.start<.65||s.end-s.start>6)review.push('Review pace at '+s.start);
      for (const line of [s.headline,s.accent]) if(!line||line.length>12) review.push('Check headline width '+i);
      cut=s.end;
    }
    require(cut===d.duration,'Scene duration mismatch');
    let last=0;
    for(const [i,l] of d.lines.entries()){
      const shot=scenes[l.scene];
      require(l.role&&d.roles.includes(l.role)&&l.text?.trim(),'Missing role or text '+i);
      require(l.start>=last&&l.start<l.end,'Narrator overlap or invalid duration '+i);
      require(shot && shot.start<=l.start && l.end<=shot.end,'Line crosses its visual cue '+i);
      if(l.start-last>1)review.push('Listen to pause before '+i);
      if(l.text.length/(l.end-l.start)>20||l.text.length>55)review.push('Check caption reading time '+i);
      if(d.mode==='production'||l.src){
        require(asset(l.src),'Missing local narration '+i);
        if(asset(l.src)){
          const probe=spawnSync('ffprobe',['-v','error','-show_entries','format=duration','-of','csv=p=0',path.join(here,'public',l.src)],{encoding:'utf8'});
          const length=Number(probe.stdout);
          require(length>0&&length<=l.end-l.start+.025,'Invalid or clipped narration '+i);
          if(length<l.end-l.start-.4) review.push('Check voice ending '+i);
        }
      }
      last=l.end;
    }
  }
  for (const a of d.sounds||[])require(asset(a.src)&&a.start>=0&&a.start<d.duration,'Missing or mistimed sound');
  return {engine,errors,review:[...new Set(review)],mode:d.mode};
}
if(path.resolve(process.argv[1])===fileURLToPath(import.meta.url)){
  const [file='src/brief.json',out,id='Editorial-A']=process.argv.slice(2);
  const data=JSON.parse(fs.readFileSync(file));
  const result=audit(data);
  console.log(JSON.stringify(result));
  if(result.errors.length) process.exit(1);
  if(out){
    if(fs.existsSync(out)||!out.endsWith('.mp4'))throw Error('Choose a new MP4');
    if(!['Editorial-A','Editorial-B'].includes(id))throw Error('Unknown composition');
    const hf=result.engine==='hyperframes';
    const cli=hf?process.env.HF_BIN:path.join(here,'node_modules/.bin/remotion');
    if(!cli)throw Error('Set HF_BIN to installed HyperFrames');
    function execute(args){
      const r=spawnSync(cli,args,{stdio:'inherit',cwd:here,env:{...process.env,HF_TELEMETRY_DISABLED:'1'}});
      if(r.status!==0)process.exit(1);
    }
    if(hf){
      execute(['check',path.resolve(data.project)]);
      execute(['render',path.resolve(data.project),'--fps',String(data.fps),'-o',path.resolve(out)]);
    }else execute(['render','src/index.jsx',id,path.resolve(out),'--props='+path.resolve(file),'--gl=angle','--concurrency=3']);
  }
}
