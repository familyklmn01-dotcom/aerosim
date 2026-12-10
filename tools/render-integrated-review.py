"""Offline 150s review assembly; no network, no production promotion.
Requires Node, FFmpeg, and a local TrueType font. Effects approximate browser visuals.
Optional subtitles are the unrecorded storyboard dialogue, not synthesized voices.
"""
import argparse, json, subprocess, tempfile, textwrap, os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; W,H,FPS=1280,720,24
DISCLAIMER=['Video ini merupakan dramatisasi fiktif yang disusun khusus untuk kepentingan simulasi dan pelatihan.', 'Tidak merepresentasikan kejadian penerbangan yang sebenarnya.']
def run(args): subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_threads','2','-filter_complex_threads','2',*map(str,args)],check=True,cwd=ROOT)
def timestamp(s):
 ms=round(s*1000); h,ms=divmod(ms,3600000); m,ms=divmod(ms,60000); sec,ms=divmod(ms,1000); return f'{h:02}:{m:02}:{sec:02},{ms:03}'
def main():
 p=argparse.ArgumentParser();p.add_argument('--output',required=True,type=Path);a=p.parse_args();out=a.output.resolve();out.parent.mkdir(parents=True,exist_ok=True)
 timeline=json.loads(subprocess.check_output(['node','-e',"global.window={};require('./js/scn01-timeline.js');console.log(JSON.stringify(window.AeroTimeline))"],cwd=ROOT));shots=timeline['shots'];duration=timeline['duration']; assert len(shots)==15 and shots[0]['start']==0 and shots[-1]['end']==duration and all(x['end']==y['start'] for x,y in zip(shots,shots[1:]))
 cues=json.loads((ROOT/'assets/SCN01-VOICE-CUES.json').read_text());srt=out.with_suffix('.srt');srt.write_text('\n\n'.join(f'{i}\n{timestamp(c["start_seconds"])} --> {timestamp(c["end_seconds"]-.15)}\n'+ '\n'.join(textwrap.wrap(c['text'],width=68)) for i,c in enumerate(cues,1))+'\n',encoding='utf-8')
 with tempfile.TemporaryDirectory(prefix='aero_review_') as d:
  tmp=Path(d); segments=[]
  for s in shots:
   i=s['id'];length=s['end']-s['start'];n=length*FPS;dest=tmp/f'{i:02}.mp4';src=ROOT/(s['reviewMedia'] if s['type']=='video' else s['media']); assert src.is_file(),src
   common=['-an','-frames:v',n,'-r',FPS,'-c:v','libx264','-threads',2,'-preset','ultrafast','-crf',20,'-pix_fmt','yuv420p']
   if s['type']=='video':
    run(['-i',src,'-vf',f'scale={W}:{H},setsar=1,fps={FPS}',*common,dest])
   else:
    if i in (3,15):
     vf=f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS},fade=t=in:st=0:d={length*.13:.3f}'
     if i==15:vf+=',fade=t=out:st=4.5:d=0.5'
     run(['-loop',1,'-framerate',FPS,'-i',src,'-vf',vf,*common,dest])
    else:
     base=f'scale=2560:1440:force_original_aspect_ratio=increase,crop=2560:1440,zoompan=z=\'1.035+0.025*on/{n-1}\':x=\'iw/2-iw/zoom/2\':y=\'ih/2-ih/zoom/2\':d={n}:s={W}x{H}:fps={FPS},setsar=1'
     if i in (11,12):
      mix=f'A*(1-min(1,T/{length}))+B*min(1,T/{length})' if i==11 else f'A*min(1,T/{length})+B*(1-min(1,T/{length}))'
      run(['-i',src,'-filter_complex',base+f',split[a][b];[b]gblur=sigma=7[blur];[a][blur]blend=all_expr=\'{mix}\'[v]','-map','[v]',*common,dest])
     else:run(['-i',src,'-vf',base,*common,dest])
   segments.append(dest);print(f'Encoded scene {i:02} ({length}s)',flush=True)
  concat=tmp/'concat.txt';concat.write_text(''.join(f"file '{x.name}'\n" for x in segments))
  silent=tmp/'assembled.mp4';run(['-f','concat','-safe',0,'-i',concat,'-c','copy',silent]);
  font=Path(os.environ.get('AERO_REGULAR_FONT','/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')); assert font.is_file(), 'Set AERO_REGULAR_FONT to a local TrueType font'
  disclaimer=tmp/'disclaimer.txt';disclaimer.write_text('\n'.join(DISCLAIMER),encoding='utf-8')
  vf=f'drawbox=x=0:y=h-52:w=iw:h=52:color=black@0.76:t=fill,drawtext=fontfile={font}:textfile={disclaimer}:fontsize=15:fontcolor=white:line_spacing=4:x=(w-tw)/2:y=h-47'
  run(['-i',silent,'-i',ROOT/'assets/review/audio/sound-design-mix-review.mp3','-i',srt,'-map','0:v','-map','1:a','-map','2:s','-vf',vf,'-c:v','libx264','-threads',2,'-preset','veryfast','-crf',22,'-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-c:s','mov_text','-metadata:s:s:0','title=Storyboard dialogue (unrecorded)','-metadata:s:s:0','language=und','-disposition:s:0','0','-t',duration,'-movflags','+faststart',out]);print('Integrated review:',out,flush=True)
if __name__=='__main__':main()
