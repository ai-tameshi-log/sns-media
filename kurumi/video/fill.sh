# くるみの森 IG リール：12/15 分析の改善版（絵を1.25倍で画面いっぱいに近づける／題を0秒から全部出す／最後を6秒のばし66秒に）
# 使い方: bash fill.sh 入力.mp4 出力.mp4
in="$1"; out="$2"
ffmpeg -loglevel error -y -ss 3 -i "$in" -frames:v 1 -vf "crop=1080:470:0:0" top.png
ffmpeg -loglevel error -y -i "$in" -i top.png -filter_complex "[0:v][1:v]overlay=0:0:enable='lt(t,2.5)',tpad=stop_mode=clone:stop_duration=6,scale=1350:2400,crop=1080:1920:135:60,setsar=1[v];[0:a]apad=pad_dur=6[a]" -map "[v]" -map "[a]" -t 66 -c:v libx264 -preset veryfast -crf 27 -c:a aac -b:a 128k -movflags +faststart "$out"
