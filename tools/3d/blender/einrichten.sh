#!/bin/sh
# Arbeitsordner in einer neuen Sitzung anlegen: sh einrichten.sh <Arbeitsordner>, danach dort sh schleifen.sh
set -e; Z=$(cd "$(dirname "$0")" && pwd); W=$1; mkdir -p $W; cp $Z/*.py $Z/*.sh $Z/*.c $W/; cp -r $Z/mh $W/; cp -r $Z/galerie $W/seite; mkdir -p $W/seite/b; cp $Z/entwuerfe/proben/* $W/seite/b/
cd $W; python3 -m venv bl; bl/bin/pip install -q bpy scikit-image scipy opencv-python-headless pillow
gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC sdf.c -o sdf.so -lm; gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC feuer.c -o libfeuer.so -lm; sh stand.sh; echo fertig
