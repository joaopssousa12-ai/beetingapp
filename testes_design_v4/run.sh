set -e
M=/tmp/claude-0/-home-user-beetingapp/70e893ff-3144-5897-a3c6-07e8b23226b1/scratchpad/esr; P=/home/user/beetingapp/tools/pipeline; cd $P
run(){ id=$1; src=$2; t=$3; xs=$4; y0=$5; ps=$6; name=$7; title=$8
  st='{"name":"PermanentMarker.ttf","tf":"Anton.ttf","ts":190,"z":0.5,"y0":'$y0',"v":2,"ac":"lum"}'
  T=$(python3 -I tools/cover2.py $src $t $xs $M/${id}_orig.jpg "$name" "$title" "$st" | awk '/^frame/{print $2}')
  ffmpeg -v error -y -ss $T -i $src -frames:v 1 $M/${id}_full.png
  python3 $M/esr.py $M/${id}_full.png $M/${id}_up.png $ps
  ffmpeg -v error -y -loop 1 -i $M/${id}_up.png -t 5 -r 25 -vf format=yuv420p -c:v libx264 -crf 10 $M/${id}_up.mp4
  python3 -I tools/cover2.py $M/${id}_up.mp4 2.5 $xs $M/${id}_esr.jpg "$name" "$title" "$st" >/dev/null
  st2='{"name":"PermanentMarker.ttf","tf":"Anton.ttf","ts":190,"z":0.62,"y0":'$((y0-40))',"v":2,"ac":"lum"}'
  python3 -I tools/cover2.py $M/${id}_up.mp4 2.5 $xs $M/${id}_esrclose.jpg "$name" "$title" "$st2" >/dev/null
  echo done $id $T; }
run clooney engine/src/r21_clooney.mp4 140 0.0 260 0.5 "George Clooney" "MY PRANKS|ON BRAD PITT"
run costner engine/src/r27_costner.mp4 35 0.0 240 0.75 "Kevin Costner" "SEAN CONNERY'S|AUTOGRAPH"
run caine engine/src/r22_caineC.mp4 470 0.0 260 0.5 "Michael Caine" "HE PUNCHED ME|FOR A COFFEE"
