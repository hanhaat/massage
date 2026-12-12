#!/bin/bash
# usage: encode.sh <src.mp4> <outdir> ; crops Kling's 2px border, grades (darker tiles, no purple), encodes for scroll scrub
set -e
S="$1"; O="$2"
read W H < <(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0:s=x "$S" | tr x ' ')
CW=$(( W - W % 16 )); CH=$(( CW * 9 / 16 )); X=$(( (W-CW)/2 )); Y=$(( (H-CH)/2 ))
G="crop=$CW:$CH:$X:$Y"
# GRADE=0 skips the colour grade (already-dark sources, e.g. the 2026-12-12 video)
[ "${GRADE:-1}" = 1 ] && G="$G,colorbalance=rs=-0.03:bs=-0.07:bm=-0.03,curves=all='0/0 0.2/0.13 0.5/0.46 1/1',hue=h=6:s=0.9"
D="$G,scale=1920:1080:flags=lanczos,unsharp=5:5:0.45"
M="$G,scale=960:540:flags=lanczos"
ffmpeg -y -loglevel error -i "$S" -an -vf "$D" -c:v libx264 -preset slow -crf 19 -g 4 -pix_fmt yuv420p -movflags +faststart "$O/hero.mp4"
ffmpeg -y -loglevel error -i "$S" -an -vf "$D" -c:v libvpx-vp9 -crf 34 -b:v 0 -g 4 -row-mt 1 -deadline good -cpu-used 2 "$O/hero.webm"
ffmpeg -y -loglevel error -i "$S" -an -vf "$M" -c:v libx264 -preset slow -crf 21 -g 4 -pix_fmt yuv420p -movflags +faststart "$O/hero-m.mp4"
ffmpeg -y -loglevel error -i "$S" -an -vf "$M" -c:v libvpx-vp9 -crf 36 -b:v 0 -g 4 -row-mt 1 -deadline good -cpu-used 2 "$O/hero-m.webm"
ffmpeg -y -loglevel error -i "$S" -vf "$D" -frames:v 1 -quality 80 "$O/hero-poster.webp"
