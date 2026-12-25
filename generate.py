#!/usr/bin/env python3
import random, subprocess, sys
from pathlib import Path
from datetime import datetime, timezone, timedelta

ROOT = Path(__file__).resolve().parent
DURATION = 3600
THEMES = [
 ("forest_day","Hutan tropis"), ("rain_cafe","Cafe saat hujan"),
 ("ocean","Pantai dan ombak"), ("mountain","Pegunungan dan sungai"),
 ("cafe_night","Cafe malam - kalimba"), ("night_sky","Langit malam - ambient"),
 ("forest_night","Hutan malam")
]
now = datetime.now(timezone.utc) + timedelta(hours=7)
key, name = THEMES[now.weekday()]
folder = ROOT/"assets"/key
videos = [p for p in (folder/"video").glob("*") if p.suffix.lower() in {".mp4",".mov",".mkv",".webm"}]
audios = [p for p in (folder/"audio").glob("*") if p.suffix.lower() in {".mp3",".wav",".m4a",".ogg",".flac"}]
if not videos or not audios:
 print(f"ASSET BELUM LENGKAP untuk tema {key}.")
 print(f"Masukkan video nyata ke assets/{key}/video/ dan audio berlisensi ke assets/{key}/audio/.")
 sys.exit(2)
video, audio = random.choice(videos), random.choice(audios)
out = ROOT/"cozy_rainy_cafe.mp4"
print(f"Tema: {name}; video: {video.name}; audio: {audio.name}")
cmd = ["ffmpeg","-hide_banner","-y","-stream_loop","-1","-i",str(video),
 "-stream_loop","-1","-i",str(audio),"-t",str(DURATION),"-map","0:v:0","-map","1:a:0",
 "-vf","scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,format=yuv420p",
 "-af","aresample=48000,loudnorm=I=-20:TP=-2:LRA=11",
 "-c:v","libx264","-preset","veryfast","-b:v","2000k","-maxrate","2500k","-bufsize","5000k",
 "-c:a","aac","-b:a","128k","-ar","48000","-movflags","+faststart",str(out)]
subprocess.run(cmd,check=True)
if not out.exists() or out.stat().st_size < 1000000: raise RuntimeError("Video output invalid")
print(f"Berhasil: {out} ({out.stat().st_size/1e9:.2f} GB)")
