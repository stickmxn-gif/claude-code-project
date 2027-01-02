N=$(python3 -c "import json;print(round(json.load(open('plan.json'))['T'][-1]*30)+72)")
for i in 0 1 2 3; do node ren.cjs $((N*i/4)) $((N*(i+1)/4)) s$i.mp4 > s$i.log 2>&1 & done; wait
for i in 0 1 2 3; do echo "file 's$i.mp4'"; done > parts.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i parts.txt -c copy vid.mp4; ffprobe -v error -show_entries stream=nb_frames -of csv=p=0 vid.mp4; echo want $N; grep -h ERR s?.log | head
