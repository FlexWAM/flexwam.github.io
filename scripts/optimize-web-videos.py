"""Create reviewed web encodes from an immutable backup, never from prior outputs.

Outputs are staged outside public/. Copy them into public/videos only after review.
Requires ffmpeg with libx264 and ffprobe alongside it.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--ffmpeg', required=True, type=Path)
parser.add_argument('--workspace', required=True, type=Path)
parser.add_argument('--groups', nargs='+', choices=['router', 'random', 'evaluation', 'overview'], required=True)
parser.add_argument('--overview-bytes', type=int, default=50_000_000)
parser.add_argument('--workers', type=int, default=3)
args = parser.parse_args()
project = Path(__file__).resolve().parents[1]
public = project / 'public/videos'
backup = args.workspace / 'originals'
staging = args.workspace / 'optimized'
reports = args.workspace / 'reports'
probe = args.ffmpeg.with_name('ffprobe')


def metadata(path):
    return json.loads(subprocess.check_output([
        str(probe), '-v', 'error', '-show_streams', '-show_format', '-of', 'json', str(path)
    ]))


def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


jobs = []
if 'router' in args.groups:
    jobs.extend(public.glob('router/compact/*.mp4'))
if 'random' in args.groups:
    # These are the four sequences currently linked by PrecisionTrial.astro.
    jobs.extend(public / f'success/{name}-intro.mp4' for name in
                ['cable', 'cable-more', 'peg-l-more', 'peg-round-more'])
if 'evaluation' in args.groups:
    jobs.extend(public.glob('evaluation/*.mp4'))
if 'overview' in args.groups:
    jobs.append(public / 'overview.mp4')


def encode(source):
    relative = source.relative_to(public)
    original = backup / relative
    target = staging / relative
    report = reports / relative.with_suffix('.json')
    for path in [original, target, report]:
        path.parent.mkdir(parents=True, exist_ok=True)
    if not original.exists():
        shutil.copy2(source, original)
    info = metadata(original)
    video = next(s for s in info['streams'] if s['codec_type'] == 'video')
    audio = [s for s in info['streams'] if s['codec_type'] == 'audio']
    speed = (3 if source.name.startswith(('pencil-', 'conveyor-')) else 2) if relative.parts[0] == 'router' else 1
    duration = float(info['format']['duration']) / speed
    budget = args.overview_bytes if relative.name == 'overview.mp4' else round(original.stat().st_size * 2 / 3)
    audio_rate = sum(int(s.get('bit_rate', 192000)) for s in audio) if speed == 1 else len(audio) * 128000
    bitrate = int(budget * .99 * 8 / duration - audio_rate)
    fps = video['r_frame_rate']
    filters = f'setpts=(PTS-STARTPTS)/{speed},fps={fps}'
    settings = dict(speed=speed, target_bytes=budget, video_bitrate=bitrate, source_sha256=digest(original))
    if report.exists() and target.exists():
        previous = json.loads(report.read_text())
        if previous['settings'] == settings and previous['output_sha256'] == digest(target):
            print(f'Already verified: {relative}', flush=True)
            return
    passlog = target.with_suffix('.pass')
    common = [str(args.ffmpeg), '-hide_banner', '-loglevel', 'warning', '-y',
              '-i', str(original), '-map', '0:v:0', '-vf', filters,
              '-c:v', 'libx264', '-preset', 'slow', '-b:v', str(bitrate),
              '-maxrate', str(int(bitrate * 1.6)), '-bufsize', str(bitrate * 2),
              '-pix_fmt', 'yuv420p', '-threads', '4', '-g', str(round(float(Fraction(fps)) * 2)),
              '-passlogfile', str(passlog)]
    with target.with_suffix('.encode.log').open('w') as log:
        subprocess.run(common + ['-pass:v', '1', '-an', '-f', 'null', '/dev/null'], check=True, stderr=log)
        audio_options = ['-c:a', 'copy']
        if speed != 1 and audio:
            # Preserve and retime any source audio alongside the baked video.
            tempo = 'atempo=2' if speed == 2 else 'atempo=2,atempo=1.5'
            audio_options = ['-af', tempo, '-c:a', 'aac', '-b:a', '128k']
        subprocess.run(common + ['-pass:v', '2', '-map', '0:a?'] + audio_options + [
                                '-movflags', '+faststart', str(target)], check=True, stderr=log)
    result = metadata(target)
    out_video = next(s for s in result['streams'] if s['codec_type'] == 'video')
    assert (video['width'], video['height']) == (out_video['width'], out_video['height'])
    assert Fraction(out_video['r_frame_rate']) == Fraction(fps)
    assert abs(float(result['format']['duration']) - duration) < .12
    assert len(audio) == len([s for s in result['streams'] if s['codec_type'] == 'audio'])
    assert target.stat().st_size < original.stat().st_size
    report.write_text(json.dumps(dict(
        path=str(relative), settings=settings, source_bytes=original.stat().st_size,
        output_bytes=target.stat().st_size, source_duration=float(info['format']['duration']),
        output_duration=float(result['format']['duration']), width=video['width'],
        height=video['height'], fps=fps, output_sha256=digest(target)
    ), indent=2) + '\n')
    for temp in target.parent.glob(passlog.name + '*'):
        temp.unlink()
    print(f'{relative}: {original.stat().st_size / 1e6:.2f} → {target.stat().st_size / 1e6:.2f} MB; baked {speed}x', flush=True)


with ThreadPoolExecutor(max_workers=args.workers) as pool:
    for future in as_completed([pool.submit(encode, job) for job in jobs]):
        future.result()
