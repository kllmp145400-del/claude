#!/bin/bash
# 아이폰 원본 조각 2개(HDR)를 일반 색으로 바꿔 한 영상으로 잇기: join.sh <조각1> <조각1 시작초> <조각2> <조각2 시작초> <이을 시각> <from> <to> <작업폴더> <out.mp4>
# 시작초 = 원래 영상에서 몇 초부터인지(소리를 맞춰 보고 찾음). 색은 hable이 휴대폰에서 보이는 모습과 제일 비슷했음(평균 밝기 차이 3~5%)
set -e; P1=$1 S1=$2 P2=$3 S2=$4 J=$5 A=$6 B=$7 D=$8 O=$9; mkdir -p $D
TM='zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p'
c() { python3 -I -c "print(round($1,4))"; }
E="-an -c:v libx264 -crf 12 -preset veryfast -threads 2 -colorspace bt709 -color_primaries bt709 -color_trc bt709"
ffmpeg -v error -y -i $P1 -vf "fps=30,trim=$(c $A-$S1):$(c $J-$S1),setpts=PTS-STARTPTS,$TM" $E $D/p1.mp4 & ffmpeg -v error -y -i $P2 -vf "fps=30,trim=$(c $J-$S2):$(c $B-$S2),setpts=PTS-STARTPTS,$TM" $E $D/p2.mp4 & wait
printf "file '%s'\nfile '%s'\n" $D/p1.mp4 $D/p2.mp4 > $D/l.txt
ffmpeg -v error -y -f concat -safe 0 -i $D/l.txt -i $P1 -i $P2 -filter_complex "[1:a]aresample=48000,atrim=$(c $A-$S1):$(c $J-$S1+0.01),asetpts=PTS-STARTPTS[a];[2:a]aresample=48000,atrim=$(c $J-$S2):$(c $B-$S2),asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d=0.01[x]" -map 0:v -map "[x]" -c:v copy -c:a pcm_s16le -f mov $O
