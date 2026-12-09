"""Frame-exact graded camera plate from the EDL: one ffmpeg per kept take (select= the kept frames), house LUT, 1920x1080 @24.
usage: python3 cam_plate.py RAW.MP4 [LUT.cube]   (or set CL_LUT; no LUT = no colour transform, fine for Rec.709 footage)  -> remotion/public/camera_plate.mp4 (frame count must equal edl frames)"""
import json, subprocess, os, sys
from concurrent.futures import ThreadPoolExecutor
SRC = os.path.expanduser(sys.argv[1])
LUT = sys.argv[2] if len(sys.argv) > 2 else os.environ.get('CL_LUT', '')
LUT = os.path.expanduser(LUT) if LUT else ''
E = json.load(open('edl.json')); SF = E['src_fps']
os.makedirs('camtmp', exist_ok=True)
groups = {}
for e in E['edl']: groups.setdefault(tuple(e['seg']), []).append(e)
jobs = []
for gi, (seg, es) in enumerate(groups.items()):
    ss = max(0, es[0]['src'] - 0.5)
    terms = [f"between(t,{e['src'] - ss - 0.5/SF:.4f},{e['src'] - ss + (e['n'] - 0.5)/SF:.4f})" for e in es]
    nfr = sum(e['n'] for e in es); dur = es[-1]['src'] + es[-1]['n'] / SF - ss + 0.3
    vf = f"select='{'+'.join(terms)}',setpts=N/24/TB,scale=1920:1080:flags=lanczos," + (f"format=rgb48le,lut3d={LUT}:interp=tetrahedral," if LUT else '') + "format=yuv420p"
    out = f'camtmp/g{gi:03d}.mp4'
    jobs.append((out, ['ffmpeg', '-loglevel', 'error', '-y', '-ss', f'{ss:.4f}', '-t', f'{dur:.3f}', '-i', SRC, '-an', '-vf', vf, '-r', '24', '-frames:v', str(nfr),
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-g', '48', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out], nfr))
def run(j):
    out, cmd, nfr = j
    if not os.path.exists(out): subprocess.run(cmd, check=True)
    got = int(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout.strip())
    return out, nfr, got
with ThreadPoolExecutor(3) as ex: res = list(ex.map(run, jobs))
bad = [r for r in res if r[1] != r[2]]
print('frame mismatches (must be []):', bad)
with open('camtmp/list.txt', 'w') as f:
    for r in res: f.write(f"file '{os.path.basename(r[0])}'\n")
os.makedirs('remotion/public', exist_ok=True)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'camtmp/list.txt', '-c', 'copy', 'remotion/public/camera_plate.mp4'], check=True)
print('done', sum(r[2] for r in res), 'frames; expected', E['frames'])
