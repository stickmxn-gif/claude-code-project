node rw.cjs > rv2.log 2>&1; ls f/*.jpg | wc -l
for k in 0 1 2 3; do python3 comp.py $((k*625)) $(((k+1)*625)) part$k.mp4 & done; wait
for k in 0 1 2 3; do echo "file part$k.mp4"; done > parts.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i parts.txt -i mix6.wav -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest ep06.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv ep06.mp4; cat rv2.log
ffmpeg -hide_banner -nostats -i ep06.mp4 -vf "scale=180:-1,blackdetect=d=.3,freezedetect=n=.0005:d=1" -af ebur128=peak=true -f null - 2>&1 | grep -E "black_start|freeze_|^ +(I|Peak):"
ffmpeg -nostdin -v error -y -i ep06.mp4 -vf "fps=1/1.5,scale=150:-1,tile=14x4" -frames:v 1 final.jpg
