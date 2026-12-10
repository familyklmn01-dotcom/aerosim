"""Offline audio mastering from supplied recordings / licensed Piper models.
Outputs staging files only. No network, automatic approval or runtime dependencies.
Usage: python tools/prepare-audio.py --inputs PATH --output PATH [--voice-map JSON]
"""
import argparse, json, math, subprocess, tempfile, shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
CUES=json.loads((ROOT/'assets/SCN01-VOICE-CUES.json').read_text())
TRACKS=json.loads((ROOT/'assets/SCN01-SOUND-CUES.json').read_text())

def run(args, **kw):
    return subprocess.run(args,check=True,**kw)
def ff(*args):run(['ffmpeg','-hide_banner','-loglevel','error','-y',*map(str,args)])
def duration(p):return float(run(['ffprobe','-v','error','-show_entries','format=duration','-of','default=nw=1:nk=1',str(p)],capture_output=True,text=True).stdout)
def source(root, rel):
    p=(root/rel).resolve()
    if not p.is_relative_to(root):raise ValueError('Unsafe source path: '+rel)
    if not p.is_file():raise FileNotFoundError(p)
    return p

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--inputs',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--voice-map',type=Path);args=p.parse_args()
    root=args.inputs.resolve();out=args.output.resolve()
    if out==ROOT or out.is_relative_to(ROOT/'assets/audio') or out.is_relative_to(ROOT/'assets/review'):p.error('Use an external staging folder, not a deployed assets directory.')
    if out.exists():p.error('Output directory already exists; choose a new staging folder.')
    for exe in ['ffmpeg','ffprobe']:
        if not shutil.which(exe):p.error(exe+' is required on PATH.')
    # Each input asset needs provenance and permission for the intended corporate training use.
    rights=json.loads(source(root,'rights.json').read_text());voice_map=json.loads(args.voice_map.read_text()) if args.voice_map else {}
    def cleared(rel):
        info=rights.get(rel,{})
        if not info.get('approved_for_intended_use') or not info.get('source') or not info.get('license'):raise ValueError('Missing rights review: '+rel)
        return source(root,rel)
    voice_inputs={}
    for cue in CUES:
        name=Path(cue['file']).name; rel='voice/'+name
        if (root/rel).is_file():voice_inputs[name]=cleared(rel)
        else:
            entry=voice_map.get(cue['role'],{});model=entry.get('model');exe=entry.get('executable','piper')
            if not model or not entry.get('approved_for_intended_use') or not entry.get('license') or not entry.get('source'):raise ValueError('Missing cleared recording or neural model for '+name)
            model=Path(model).resolve()
            if not model.is_file() or not Path(str(model)+'.json').is_file() or not shutil.which(exe):raise ValueError('Piper model/config/executable missing for '+cue['role'])
            voice_inputs[name]=(exe,model)
    for track in TRACKS:
        for event in track['events']:cleared(event['source'])
    out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='aerosim-audio-',dir=out.parent) as temp:
        stage=Path(temp)/'mastered';stage.mkdir();report=[]
        for cue in CUES:
            name=Path(cue['file']).name;raw=voice_inputs[name]
            if isinstance(raw,tuple):
                exe,model=raw;raw=Path(temp)/('raw-'+name)
                run([exe,'-m',str(model),'-f',str(raw)],input=cue['text'],text=True,encoding='utf-8')
            target=stage/name;radio=cue['role'] in ('atc','copilot','station_mgr');filters=['highpass=f=75','lowpass=f=10000']
            if radio:filters+=['highpass=f=300','lowpass=f=3400']
            filters+=['loudnorm=I=-19:TP=-3:LRA=7']
            ff('-i',raw,'-vn','-af',','.join(filters),'-ar','48000','-ac','1','-c:a','pcm_s16le',target)
            seconds=duration(target)
            if seconds>cue['maximum_seconds']+.02:raise ValueError(f'{name}: {seconds:.2f}s exceeds {cue["maximum_seconds"]}s. Re-record; do not truncate dialogue.')
            if seconds<.4:raise ValueError('Voice too short: '+name)
            report.append({'file':name,'duration_seconds':seconds,'source':'cleared recording or approved model','status':'listening review required'})
        for track in TRACKS:
            cmd=[]; filters=[]; labels=[]
            for i,e in enumerate(track['events']):
                src=cleared(e['source']);start=float(e['start']);end=float(e['end']);length=end-start
                if not 0<=start<end<=150:raise ValueError('Invalid event bounds')
                offset=float(e.get('source_offset',0));f=float(e.get('fade',.5));f=min(f,length/2);gain=float(e['gain_db']);loop=bool(e.get('loop',False))
                if offset<0 or (not loop and duration(src)+.02<offset+length):raise ValueError('Insufficient recorded duration: '+e['source'])
                if loop:cmd+=['-stream_loop','-1']
                cmd+=['-ss',str(offset),'-t',str(length),'-i',str(src)]
                filters.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=duration={length},asetpts=PTS-STARTPTS,afade=t=in:d={f},afade=t=out:st={length-f}:d={f},volume={gain}dB,adelay={round(start*1000)}:all=1[a{i}]');labels.append(f'[a{i}]')
            filters.append(''.join(labels)+f'amix=inputs={len(labels)}:normalize=0:duration=longest,apad,atrim=duration=150,alimiter=limit=0.75:level=0[m]')
            target=stage/track['file'];ff(*cmd,'-filter_complex',';'.join(filters),'-map','[m]','-ar','48000','-ac','2','-c:a','libmp3lame','-b:a','160k',target)
            report.append({'file':target.name,'duration_seconds':duration(target),'status':'listening review required'})
        (stage/'audio-build-report.json').write_text(json.dumps(report,indent=2))
        (stage/'rights-review.json').write_text(json.dumps({'recordings':rights,'voice_models':voice_map},indent=2))
        shutil.move(str(stage),str(out))
    print('Staged 12 dialogue files and 5 stems. Listen, verify pronunciation, timing, mix and rights before manually approving production assets.')
if __name__=='__main__':main()
