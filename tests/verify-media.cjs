/* Offline media audit. Run from the merged project root: node tests/verify-media.cjs */
const fs = require('node:fs');
const path = require('node:path');
const {spawnSync} = require('node:child_process');
global.window = {};
require(path.resolve('js/scn01-timeline.js'));
const t=window.AeroTimeline;
const items=[];
for(const s of t.shots){items.push({file:s.media,kind:s.type,max:s.end-s.start});if(s.voice)items.push({file:s.voice,kind:'voice',max:s.end-s.start});}
for(const tr of t.tracks)items.push({file:tr.src,kind:'stem',max:t.duration});
let missing=0,review=0,pass=0;
for(const a of items){
  if(!fs.existsSync(a.file)){missing++;console.log('MISSING',a.file);continue;}
  const r=spawnSync('ffprobe',['-v','error','-show_streams','-show_format','-of','json',a.file],{encoding:'utf8'});
  if(r.error||r.status!==0){review++;console.log('REVIEW',a.file,r.error?.message||'decode probe failed');continue;}
  const p=JSON.parse(r.stdout),v=p.streams.find(s=>s.codec_type==='video'),audio=p.streams.find(s=>s.codec_type==='audio'),d=Number(p.format.duration),issues=[];
  if(a.kind==='picture'||a.kind==='video'){
    if(!v)issues.push('no visual stream');else{if(Math.abs(v.width/v.height-16/9)>.01)issues.push('not 16:9');if(v.width<1920||v.height<1080)issues.push(`below Full HD (${v.width}x${v.height})`);}
    if(a.kind==='video'){if(!Number.isFinite(d)||Math.abs(d-a.max)>.15)issues.push(`duration ${d}s; expected ${a.max}s`);if(v?.codec_name!=='h264'||v?.pix_fmt!=='yuv420p')issues.push('expected H.264/yuv420p');if(audio)issues.push('embedded audio');}
  }else{if(!audio)issues.push('no audio stream');if(!Number.isFinite(d)||d<=0)issues.push('invalid duration');else if(a.kind==='stem'&&Math.abs(d-a.max)>.15)issues.push(`duration ${d}s; expected ${a.max}s`);else if(a.kind==='voice'&&d>a.max+.02)issues.push(`voice exceeds cue (${d}s > ${a.max}s)`);}
  if(issues.length){review++;console.log('REVIEW',a.file,issues.join('; '));}else{pass++;console.log('FORMAT OK',a.file);}
}
console.log(`\n${items.length} required: ${pass} format OK, ${review} review, ${missing} missing. Format OK is not artistic or playback approval.`);
process.exitCode=missing||review?1:0;
