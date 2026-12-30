#!/bin/bash
# usage: sheet.sh epN.py out.png t1 t2 ...  (contact sheet of stills, 5 in a row, for checking)
P=$1;O=$2;shift 2;rm -f n_*.png;python3 $P still "$@" && ffmpeg -y -loglevel error -pattern_type glob -i 'n_*.png' -vf "scale=400:-1,tile=5x$((($#+4)/5))" -frames:v 1 $O
