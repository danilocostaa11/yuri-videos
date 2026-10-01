import subprocess
import os

input_video = "/docker/hermes/.hermes/profiles/criacao/cache/videos/video_54faf6adb70f.mp4"
output_916 = "/docker/hermes/projetos/yuri/yuri-videos/_work/2026-09-17-cali/corte-400m-transmissao/yuri-cali-400m-recorde-americas-916.mp4"
output_orig = "/docker/hermes/projetos/yuri/yuri-videos/_work/2026-09-17-cali/corte-400m-transmissao/yuri-cali-400m-recorde-americas-horizontal.mp4"

# Window: 6.0s to 25.5s (duration 19.5s)
# 1. First make the clean trimmed horizontal video with audio normalized
cmd_horiz = [
    "ffmpeg", "-y",
    "-ss", "6.0",
    "-to", "25.5",
    "-i", input_video,
    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
    "-c:v", "libx264", "-preset", "fast", "-crf", "20",
    "-c:a", "aac", "-b:a", "192k",
    output_orig
]
subprocess.run(cmd_horiz, check=True)
print("Horizontal cut complete:", output_orig)

# 2. Build 9:16 vertical reel version:
# Background: blurred scaled to 1080x1920
# Foreground: 1080 width centered, preserving aspect ratio, with subtle clean border
# Header overlay: CALI 2026 · 400M T72
# Bottom overlay: RECORDE DAS AMÉRICAS · 1:02.51
filter_complex = (
    "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=25:5[bg];"
    "[0:v]scale=1080:-1[fg];"
    "[bg][fg]overlay=(W-w)/2:(H-h)/2[base];"
    # Header card (box)
    "[base]drawbox=y=160:color=black@0.65:width=1080:height=130:t=fill,"
    # Header text
    "drawtext=fontfile=/docker/hermes/.fonts/Inter.ttf:text='CALI 2026 · 400M T72':fontcolor=white:fontsize=46:x=(w-text_w)/2:y=180,"
    "drawtext=fontfile=/docker/hermes/.fonts/Inter.ttf:text='GRAN PRIX INTERNACIONAL':fontcolor=#F59E0B:fontsize=28:x=(w-text_w)/2:y=236,"
    # Climax banner at bottom (above 350px safe zone)
    "drawbox=y=1380:color=black@0.75:width=1080:height=180:t=fill,"
    "drawtext=fontfile=/docker/hermes/.fonts/Inter.ttf:text='1\\:02.51':fontcolor=#10B981:fontsize=72:x=(w-text_w)/2:y=1400,"
    "drawtext=fontfile=/docker/hermes/.fonts/Inter.ttf:text='RECORDE DAS AMÉRICAS':fontcolor=white:fontsize=32:x=(w-text_w)/2:y=1485[v]"
)

cmd_916 = [
    "ffmpeg", "-y",
    "-ss", "6.0",
    "-to", "25.5",
    "-i", input_video,
    "-filter_complex", filter_complex,
    "-map", "[v]",
    "-map", "0:a",
    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
    "-c:v", "libx264", "-preset", "fast", "-crf", "21",
    "-c:a", "aac", "-b:a", "192k",
    output_916
]
subprocess.run(cmd_916, check=True)
print("Vertical 9:16 Reel complete:", output_916)
