f=$1; o=$2
ffmpeg -v error -y -i "$f" -vf "fps=1/8,scale=216:-1,tile=8x2" -frames:v 1 "$o"
ffmpeg -v error -i "$f" -af loudnorm=print_format=summary -f null - 2>&1 | grep "Input Integrated"
