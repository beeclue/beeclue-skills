import {existsSync,readFileSync,accessSync,constants} from 'node:fs';
import {resolve,delimiter,join} from 'node:path';
import {fileURLToPath} from 'node:url';
const here=fileURLToPath(new URL('.',import.meta.url));
const tool=name=>[process.env[name.toUpperCase()+'_BIN'],...(process.env.PATH||'').split(delimiter).map(p=>join(p,name)),...['node_modules/.bin/',here+'node_modules/.bin/'].map(p=>p+name),...name==='blender'?['/Applications/Blender.app/Contents/MacOS/Blender']:[]].filter(Boolean).find(p=>{try{accessSync(p,constants.X_OK);return true}catch{return false}});
const lib=name=>['node_modules/',here+'node_modules/'].some(p=>existsSync(p+name+'/package.json'));
export const catalog={
 hyperframes:['html','gsap','web','transformation','comparison','type','editorial','svg'],
 ffmpeg:['cut','demo','screen','comparison','footage','editorial'],
 remotion:['editorial','react','data','web','type','comparison','demo'],
 'three-webgl':['3d','product','transformation','physics'],
 'three-webgpu':['3d','product','physics'],
 'three-pathtracer':['macro','product','lighting'],
 'blender-eevee':['3d','physics','product','transformation'],
 'blender-cycles':['macro','lighting','physics'],
 godot:['game','interactive','physics'],
 manim:['diagram','math','data'],
 'canvas-svg':['svg','diagram','type','transformation'],
 'lottie-web':['vector','icons','type'],
 'opentoonz':['cartoon','cel'],
 'synfig':['vector','cartoon'],
 'kdenlive':['footage','cut'],
 'shotcut':['cut','footage'],
 'olive':['cut','footage'],
 'natron':['composite','tracking'],
 'krita':['cel','illustration'],
 'povray':['lighting','macro'],
 'unreal':['world','physics'],
 'rive':['interactive','icons'],
 'resolve':['footage','grade']
};
export function probe(){
 const browser=tool('chromium')||tool('google-chrome')||existsSync('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome');
 const hf=!!(process.env.HF_BIN ? tool('hf') : tool('hyperframes'));
 const web=!!browser||hf;
 return Object.keys(catalog).filter(k=>{
 if(k==='hyperframes')return hf;
 if(k==='canvas-svg')return web;
 if(k==='lottie-web')return web&&lib(k);
 if(k.startsWith('three-'))return web&&lib('three')&&(k!=='three-pathtracer'||lib('three-gpu-pathtracer'));
 return !!tool(k.startsWith('blender-')?'blender':k);
 });
}
export function choose(b,detected=probe()){
 const ok=new Set(b.verified||[]);
 const gated=['remotion','unreal','rive','resolve','three-webgpu','three-pathtracer'];
 const allowed=k=>detected.includes(k)&&(!gated.includes(k)||ok.has(k));
 const explicit=b.engine&&b.engine!=='auto'?b.engine:null;
 if(explicit&&!Object.hasOwn(catalog,explicit))throw Error('Unknown engine '+explicit);
 const opening=b.opening||b.format;
 if(!opening)throw Error('Supply a visual format for the opening');
 // The hook can differ from the rest of the video. First shortlist by hook.
 const formats=Array.isArray(b.openingFormats)?b.openingFormats:[opening];
 if(!formats.length||formats.some(f=>typeof f!=='string'))throw Error('Invalid opening formats');
 const ranked=[...new Set(formats.flatMap(f=>Object.keys(catalog).filter(k=>catalog[k].includes(f)&&allowed(k))))];
 // Compare the opening, subsequent shots and payoff before using catalog order to break ties.
 const needs=[opening,b.format,b.payoffFormat,...(b.sceneFormats||[])].filter(Boolean);
 const scores=Object.fromEntries(ranked.map(k=>[k,needs.reduce((sum,f,i)=>
   sum+(catalog[k].includes(f)?(i===0?6:i===1?3:2):0),0)]));
 ranked.sort((a,b)=>scores[b]-scores[a]);
 const engine=explicit||ranked[0]||null;
 return {format:b.format,opening,hook:b.hook,goal:b.goal,engine,ready:!!engine&&allowed(engine),alternatives:ranked.filter(k=>k!==engine),detected,
 scores,reason:explicit?'Explicit request':engine?'Eligible match for opening and planned shots':'No eligible match. Check dependencies or choose a new treatment.',
 action:!engine||!allowed(engine)?'Hold for setup or eligibility': ['hyperframes','remotion'].includes(engine)?'Use check.mjs or project CLI':'Use native workflow, export frames or video, then finish and verify'};
}
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const arg=process.argv[2];
 if(arg==='--list')console.log(JSON.stringify({catalog,detected:probe()},null,2));
 else {const result=choose(JSON.parse(readFileSync(arg))); console.log(JSON.stringify(result,null,2));if(!result.ready)process.exitCode=2}
}
