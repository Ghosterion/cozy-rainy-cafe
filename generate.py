#!/usr/bin/env python3
import math, random, subprocess, wave
from pathlib import Path

DURATION, SR, FPS = 300, 22050, 24
OUT, AUDIO, IMAGE = Path("cozy_rainy_cafe.mp4"), Path("rain.wav"), Path("cafe_scene.svg")

def make_scene():
    rng = random.Random(23)
    rain = []
    for _ in range(170):
        x, y, length = rng.randint(330, 950), rng.randint(70, 590), rng.randint(10, 30)
        opacity = rng.uniform(.18, .48)
        rain.append(f'<path d="M{x} {y} l-5 {length}" stroke="#a9d9ef" stroke-opacity="{opacity:.2f}" stroke-width="2"/>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720">
    <defs>
      <linearGradient id="wall" x2="0" y2="1"><stop stop-color="#202b3c"/><stop offset="1" stop-color="#392b2a"/></linearGradient>
      <linearGradient id="glass" x2="0" y2="1"><stop stop-color="#172c43"/><stop offset="1" stop-color="#40566a"/></linearGradient>
    </defs>
    <rect width="1280" height="720" fill="url(#wall)"/>
    <rect x="280" y="45" width="730" height="545" rx="18" fill="#120f14" stroke="#9a7657" stroke-width="18"/>
    <rect x="305" y="70" width="680" height="495" fill="url(#glass)"/>
    <circle cx="430" cy="170" r="40" fill="#e6b66f" opacity=".55"/>
    <path d="M305 420 Q430 300 550 405 T760 380 T985 410 V565 H305Z" fill="#243342"/>
    <path d="M305 475 Q470 400 620 470 T985 450 V565 H305Z" fill="#172532"/>
    {''.join(rain)}
    <path d="M645 70 V565 M305 315 H985" stroke="#765b49" stroke-width="13"/>
    <rect x="0" y="590" width="1280" height="130" fill="#211a19"/>
    <rect x="0" y="580" width="1280" height="22" fill="#76533d"/>
    <rect x="130" y="430" width="190" height="150" rx="8" fill="#5b382b"/>
    <rect x="145" y="445" width="160" height="115" rx="5" fill="#b87845"/>
    <rect x="1040" y="420" width="150" height="160" rx="8" fill="#493026"/>
    <path d="M1080 420 Q1060 330 1120 290 Q1180 340 1160 420Z" fill="#536b4d"/>
    <path d="M1120 420 Q1090 350 1160 320 Q1210 370 1180 420Z" fill="#71835a"/>
    <ellipse cx="680" cy="620" rx="300" ry="32" fill="#120f12" opacity=".55"/>
    <rect x="450" y="540" width="390" height="22" rx="10" fill="#8a5b3d"/>
    <rect x="475" y="560" width="18" height="110" fill="#63432f"/>
    <rect x="800" y="560" width="18" height="110" fill="#63432f"/>
    <ellipse cx="650" cy="535" rx="50" ry="15" fill="#e8d4b7"/>
    <path d="M610 535 Q615 600 650 600 Q685 600 690 535Z" fill="#f0e2cd"/>
    <path d="M690 550 Q730 540 720 570 Q710 585 690 575" fill="none" stroke="#f0e2cd" stroke-width="9"/>
    <text x="640" y="680" text-anchor="middle" font-family="sans-serif" font-size="25" fill="#e9d4b8">COZY RAINY CAFE</text>
    </svg>'''
    IMAGE.write_text(svg, encoding="utf-8")

def make_audio():
    rng, smooth = random.Random(42), 0.0
    with wave.open(str(AUDIO), "wb") as wav:
        wav.setnchannels(1); wav.setsampwidth(2); wav.setframerate(SR)
        buf = bytearray()
        for i in range(DURATION * SR):
            white = rng.uniform(-1, 1)
            smooth = .985 * smooth + .015 * white
            high = white - smooth
            t = i / SR
            swell = .72 + .12 * math.sin(2 * math.pi * t / 17) + .06 * math.sin(2 * math.pi * t / 5.3)
            sample = max(-1.0, min(1.0, (.58 * high + .42 * smooth) * swell * .48))
            buf.extend(int(sample * 32767).to_bytes(2, "little", signed=True))
        wav.writeframes(buf)

def main():
    make_scene(); make_audio()
    subprocess.run([
        "ffmpeg", "-y", "-loop", "1", "-framerate", str(FPS), "-i", str(IMAGE),
        "-i", str(AUDIO), "-t", str(DURATION), "-vf", "scale=1280:720,format=yuv420p",
        "-c:v", "libx264", "-preset", "ultrafast", "-tune", "stillimage",
        "-r", str(FPS), "-c:a", "aac", "-b:a", "128k", "-shortest",
        "-movflags", "+faststart", str(OUT)
    ], check=True)
    print(f"Created {OUT} ({OUT.stat().st_size} bytes)")

if __name__ == "__main__":
    main()
