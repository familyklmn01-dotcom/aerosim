"""Pipeline test with disposable noise fixtures. Not artistic assets."""
import json, tempfile, subprocess, shutil
from pathlib import Path
r=Path(__file__).resolve().parents[1]
voices=json.loads((r/'assets/SCN01-VOICE-CUES.json').read_text());tracks=json.loads((r/'assets/SCN01-SOUND-CUES.json').read_text())
with tempfile.TemporaryDirectory() as tmp:
 t=Path(tmp);inputs=t/'input';(inputs/'recordings').mkdir(parents=True);(inputs/'voice').mkdir();rights={}
 def fixture(p,d):subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','anoisesrc=color=pink:amplitude=0.035:r=24000','-t',str(d),'-ac','1',str(p)],check=True)
 fixture(t/'long.wav',70);fixture(t/'voice.wav',2)
 for cue in voices:
  rel='voice/'+Path(cue['file']).name;shutil.copyfile(t/'voice.wav',inputs/rel);rights[rel]={'approved_for_intended_use':True,'source':'disposable test fixture','license':'test fixture only'}
 for e in [e for track in tracks for e in track['events']]:
  rel=e['source'];shutil.copyfile(t/'long.wav',inputs/rel);rights[rel]={'approved_for_intended_use':True,'source':'disposable test fixture','license':'test fixture only'}
 (inputs/'rights.json').write_text(json.dumps(rights));out=t/'stage'
 subprocess.run(['python',str(r/'tools/prepare-audio.py'),'--inputs',str(inputs),'--output',str(out)],check=True)
 report=json.loads((out/'audio-build-report.json').read_text());assert len(report)==17;assert all(0<entry['duration_seconds']<=max(c['maximum_seconds'] for c in voices if Path(c['file']).name==entry['file'])+.02 for entry in report[:12]);assert all(abs(e['duration_seconds']-150)<.15 for e in report[12:]);print('PASS 12 voice and 5 stem staging outputs; durations valid (test fixtures only)')
 rights[next(iter(rights))]['approved_for_intended_use']=False;(inputs/'rights.json').write_text(json.dumps(rights));bad=t/'blocked';res=subprocess.run(['python',str(r/'tools/prepare-audio.py'),'--inputs',str(inputs),'--output',str(bad)],capture_output=True,text=True);assert res.returncode and not bad.exists();print('PASS missing rights approval blocks export')
