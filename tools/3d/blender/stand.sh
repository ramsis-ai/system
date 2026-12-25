#!/bin/sh
# Schnappschuss der Quellen für die Warteschlange, damit Änderungen laufende Aufträge nicht stören
cd "$(dirname "$0")"; mkdir -p st; cp *.py st/; for x in sdf.so libfeuer.so mh bl; do ln -sfn ../$x st/$x; done
