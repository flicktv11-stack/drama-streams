import subprocess

playlist_id = "PLs2CG9JU32b6PZLvuxABUgtUhsk29CIqA"
playlist_url = "https://" + "https://youtube.com" + playlist_id

cmd = [
    "yt-dlp",
    "-f", "best[ext=mp4]/best",
    "--get-title",
    "--get-id",
    "--get-url",
    "--ignore-errors",
    playlist_url
]

result = subprocess.run(cmd, capture_output=True, text=True)
lines = [line.strip() for line in result.stdout.strip().split("\n") if line.strip()]

with open("dramas.m3u", "w", encoding="utf-8") as f:
    f.write("#EXTM3U\n\n")
    for i in range(0, len(lines) - 2, 3):
        title = lines[i].replace(",", " ")
        vid_id = lines[i + 1]
        stream_url = lines[i + 2]
        thumb = f"https://ytimg.com{vid_id}/hqdefault.jpg"
        f.write(f'#EXTINF:-1 tvg-logo="{thumb}" group-title="Pakistani Dramas",{title}\n{stream_url}\n\n')
