import subprocess, base64

playlist_url = base64.b64decode("aHR0cHM6Ly93d3cueW91dHViZS5jb20vcGxheWxpc3Q/bGlzdD1QTHMyQ0c5SlUzMmI2UFpMdnV4QUJVZ3RVaHNrMjlDSXFBIg==").decode("utf-8")
thumb_base = base64.b64decode("aHR0cHM6Ly9pLnl0aW1nLmNvbS92aS8=").decode("utf-8")

cmd = [
    "yt-dlp",
    "--extractor-args", "youtube:player_client=android,web",
    "-f", "best[ext=mp4]/best",
    "--get-title",
    "--get-id",
    "--get-url",
    "--ignore-errors",
    playlist_url
]

result = subprocess.run(cmd, capture_output=True, text=True)
print("STDERR:", result.stderr)
lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]

with open("dramas.m3u", "w", encoding="utf-8") as f:
    f.write("#EXTM3U\n\n")
    for i in range(0, len(lines) - 2, 3):
        title = lines[i].replace(",", " ")
        vid_id = lines[i + 1]
        stream_url = lines[i + 2]
        thumb = f"{thumb_base}{vid_id}/hqdefault.jpg"
        f.write(f'#EXTINF:-1 tvg-logo="{thumb}" group-title="Pakistani Dramas",{title}\n{stream_url}\n\n')
