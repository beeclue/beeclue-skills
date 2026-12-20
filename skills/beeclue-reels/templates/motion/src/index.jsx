import React from 'react';
import {AbsoluteFill, Audio, Composition, Img, OffthreadVideo, Sequence, interpolate, registerRoot, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import brief from './brief.json';

const ramp=(n,a,b)=>interpolate(n,[a,b],[0,1],{extrapolateLeft:'clamp',extrapolateRight:'clamp'});
const face='Arial, sans-serif';
const serif='Georgia, serif';

export function Headline({shot,colors}){
  const frame=useCurrentFrame(), {fps}=useVideoConfig();
  return <div style={{position:'absolute',top:320,left:93,width:810,fontFamily:serif,letterSpacing:-6,fontSize:134,lineHeight:1.04}}>
    <div style={{fontFamily:face,fontSize:27,letterSpacing:5,fontWeight:700,marginBottom:50}}>{shot.label}</div>
    {[shot.headline,shot.accent].map((line,i)=>{
      const k=ramp(frame/fps,i*.18,i*.18+.34);
      return <div key={i} style={{opacity:k,transform:'translateY('+((1-k)**3*88)+'px)',fontStyle:i?'italic':'normal',color:i?colors[2]:colors[1]}}>{line}</div>
    })}
  </div>
}

export function WebDemo({focus,colors,items=['Services','About','Gallery','Book now','Shop','FAQ']}){
  const f=useCurrentFrame(),{fps}=useVideoConfig(),t=f/fps;
  const k=spring({frame:f,fps,config:{damping:19}});
  const x=focus?380:interpolate(t,[0,.5,1.12,2],[670,205,568,242]);
  const y=focus?254:interpolate(t,[0,.5,1.12,2],[350,128,214,286]);
  return <div style={{position:'absolute',left:94,top:835,width:800,height:410,borderRadius:42,background:'#fffef9',boxShadow:'0 26px 60px #30241028',transform:'translateY('+(1-k)*100+'px)'}}>
    <div style={{padding:'34px 44px',display:'flex',gap:12,borderBottom:'2px solid #e6e0d5'}}>{colors.map(c=><div key={c} style={{background:c,width:19,height:19,borderRadius:20}}/>)}</div>
    <div style={{padding:32,display:'grid',gap:16,gridTemplateColumns:focus?'1fr':'1fr 1fr 1fr'}}>
      {(focus?[items[3]]:items).map((label,i)=><div key={i} style={{fontFamily:face,fontWeight:700,textAlign:'center',fontSize:focus?65:36,padding:focus?'64px 0':'35px 0',background:focus?colors[1]:colors[0],color:focus?colors[0]:colors[1],borderRadius:22,transform:focus?'scale('+(1-.07*Math.sin(Math.PI*ramp(t,.86,1.1)))+')':'none'}}>{label}</div>)}
    </div>
    <svg width="92" height="107" style={{position:'absolute',left:x,top:y,filter:'drop-shadow(1px 5px 3px #0004)'}}><path d="M6 6L12 91L33 70L50 101L68 91L49 61L81 58Z" stroke="white" strokeWidth="6" strokeLinejoin="round" fill={colors[2]}/></svg>
  </div>
}

function Lens({colors}){
 const f=useCurrentFrame(),{fps,width,height}=useVideoConfig();
 const t=f/fps;
 return <ThreeCanvas width={width} height={height} camera={{position:[0,0,7],fov:43}} gl={{alpha:true,antialias:true}}>
  <ambientLight intensity={1.5}/><directionalLight position={[3,5,4]} intensity={3}/>
  <group position={[-.19+.13*Math.sin(t*3),-.13,0]} rotation={[.12,Math.cos(t*3)*.46,-.7]}>
   <mesh><torusGeometry args={[.46,.078,24,96]}/><meshStandardMaterial color={colors[2]} metalness={.3} roughness={.25}/></mesh>
   <mesh position={[0,-.81,0]}><capsuleGeometry args={[.087,.53,10,20]}/><meshStandardMaterial color={colors[1]}/></mesh>
   <mesh><sphereGeometry args={[.43,48,24]}/><meshStandardMaterial transparent opacity={.22} color="#65ced4" roughness={.16}/></mesh>
  </group>
 </ThreeCanvas>
}

function Shot({shot,colors,variant}){
 const f=useCurrentFrame(),{fps}=useVideoConfig();
 const t=f/fps;
 return <AbsoluteFill style={{background:colors[0],color:colors[1],overflow:'hidden'}}>
  {shot.media && (shot.kind==='video'?<OffthreadVideo muted src={staticFile(shot.media)} style={{width:'100%',height:'100%',objectFit:'cover'}}/>:<Img src={staticFile(shot.media)} style={{width:'100%',height:'100%',objectFit:'cover',transform:'scale('+(1+t*.024)+')'}}/>)}
  <Headline shot={shot} colors={colors}/>
  {shot.kind==='web' && <WebDemo focus={shot.focus} items={shot.items} colors={colors}/>}
  {shot.kind==='lens' && <Lens colors={colors}/>}
  {shot.kind==='type' && <div style={{position:'absolute',top:885,left:94,width:800,display:'flex',gap:12,flexWrap:'wrap'}}>{(shot.tags||['About','Shop','Help','News','Book now','Contact']).map((tag,i)=><div key={i} style={{font:'bold 46px '+face,border:'3px solid',borderRadius:90,padding:'26px 42px',transform:'translateY('+(90*(1-ramp(t,.14*i,.14*i+.29)))+'px)',opacity:ramp(t,.14*i,.14*i+.29)}}>{tag}</div>)}</div>}
  {variant==='B' && <div style={{position:'absolute',top:245,left:96,width:120,height:11,background:colors[2]}}/>}
 </AbsoluteFill>
}

export function Story({scenes,lines,sounds=[],palette,variant}){
 const {fps}=useVideoConfig();
 const frames=t=>Math.round(t*fps);
 return <AbsoluteFill>
   {scenes.map((shot,i)=><Sequence key={i} name={shot.shot} from={frames(shot.start)} durationInFrames={frames(shot.end)-frames(shot.start)}><Shot shot={shot} colors={palette} variant={variant}/></Sequence>)}
   {lines.map((line,i)=><Sequence key={i} name={line.role} from={frames(line.start)} durationInFrames={frames(line.end)-frames(line.start)}>
     {line.src && <Audio src={staticFile(line.src)} volume={line.volume??1}/>}
     <div style={{position:'absolute',top:1320,left:82,width:810,textAlign:'center'}}><span style={{display:'inline-block',padding:'14px 23px',borderRadius:23,font:'bold 43px/1.2 '+face,color:palette[0],background:palette[1]}}>{line.text}</span></div>
   </Sequence>)}
   {sounds.map((a,i)=><Sequence key={i} name={a.src} from={frames(a.start)}><Audio src={staticFile(a.src)} volume={n=>(a.volume??.4)*(a.kind==='music'?1-.65*Math.max(0,...lines.map(l=>Math.min(ramp(n/fps+a.start,l.start-.15,l.start),1-ramp(n/fps+a.start,l.end,l.end+.22)))):1)}/></Sequence>)}
 </AbsoluteFill>
}
const Root=()=> <>{['A','B'].map(variant=><Composition key={variant} id={'Editorial-'+variant} width={1080} height={1920} fps={brief.fps} durationInFrames={Math.round(brief.duration*brief.fps)} component={Story}
 defaultProps={{...brief,variant}} calculateMetadata={({props})=>({fps:props.fps,durationInFrames:Math.round(props.duration*props.fps),props:variant==='A'?props:{...props,variant,palette:props.altPalette||['#182937','#fff6df','#ffb85b'],scenes:props.altScenes||props.scenes.map((s,i)=>i===0&&s.kind==='type'?{...s,kind:'lens'}:s)}})}/>)}</>;
registerRoot(Root);
