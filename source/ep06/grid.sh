# all shots at u=$@ in parallel
for u in $@; do timeout 110 node r.cjs $u $(seq 0 22) & done; wait
for u in $@; do ffmpeg -nostdin -v error -y -start_number 0 -i t%d_$u.png -vf "scale=300:-1,tile=8x3" -frames:v 1 g_$u.jpg; done
