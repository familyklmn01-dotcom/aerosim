/* Verify actual packaged review media, separate from production QA. Run from project root. */
const fs=require('node:fs');const path=require('node:path');
global.window={};require(path.resolve('js/scn01-timeline.js'));
const t=window.AeroTimeline;
const groups={visuals:t.shots.map(s=>s.reviewMedia||s.media),sound:t.tracks.filter(x=>x.reviewSrc).map(x=>x.reviewSrc),draftDialogue:t.shots.filter(s=>s.reviewVoice).map(s=>s.reviewVoice)};
let missing=[];
for(const [label,files] of Object.entries(groups)){
  let count=0;
  for(const f of files){if(fs.existsSync(f)&&fs.statSync(f).isFile()&&fs.statSync(f).size>0)count++;else missing.push(f);}
  console.log(`${label}: ${count}/${files.length}`);
}
const voices=t.shots.filter(s=>s.voice);console.log(`dialogue: ${voices.filter(s=>fs.existsSync(s.voice)).length}/${voices.length} (production assets)`);
for(const f of missing)console.error('MISSING',f);
process.exitCode=missing.length?1:0;
