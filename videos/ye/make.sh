rm -f fr/f*; (python3 audio.py) & node shoot.js; wait
ffmpeg -v error -y -framerate 30 -i fr/f%04d.jpg -i a.wav -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -vf scale=out_range=tv -color_range tv -c:a aac -b:a 192k -shortest -movflags +faststart $1
ffprobe -v error -show_entries format=duration,size -of csv=p=0 $1; ffmpeg -i $1 -af ebur128 -f null - 2>&1 | grep "I:" | tail -1
