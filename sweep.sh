#!/bin/bash
K=$1
NMIN=$2
NMAX=$3
SMAX=$4
ZF="$(dirname "$0")/zf"
for n in $(seq $NMIN $NMAX); do
  for s in $(seq 1 $SMAX); do
    out=$("$ZF" $n $K $s 1 2>/dev/null | tail -1)
    found=$(echo "$out" | sed -n 's/.*found=\([0-9]*\).*/\1/p')
    if [ "$found" != "0" ] && [ -n "$found" ]; then
      echo "n=$n k=$K -> Z=$s"
      break
    fi
  done
done
