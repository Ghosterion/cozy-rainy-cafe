import subprocess
import os
import math
import random
import wave
import struct

OUTPUT = "cozy_rainy_cafe.mp4"
AUDIO = "rain.wav"

# Membuat suara hujan sintetis
duration = 300
sample_rate = 22050

with wave.open(AUDIO, "w") as wav:
    wav.setnchannels(1)
    wav.setsampwidth(2)
    wav.setframerate(sample_rate)

    for i in range(duration * sample_rate):
        noise = random.gauss(0, 0.12)
        value = int(max(-1, min(1, noise)) * 32767)
        wav.writeframesraw(struct.pack("<h", value))

# Membuat video ambience hujan 5 menit
subprocess.run([
    "ffmpeg", "-y",
    "-f", "lavfi",
    "-i", "color=c=0x171b29:s=1280x720:r=24:d=300",
    "-i", AUDIO,
    "-vf",
    "drawbox=x=0:y=0:w=1280:h=720:color=0x30251f@0.5:t=fill",
    "-c:v", "libx264",
    "-preset", "ultrafast",
    "-pix_fmt", "yuv420p",
    "-c:a", "aac",
    "-b:a", "128k",
    "-shortest",
    OUTPUT
], check=True)

print("Video berhasil dibuat:", OUTPUT)
