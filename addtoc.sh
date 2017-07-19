#!/bin/bash

MDSRC="Search-configuration.md Query-Syntax.md"

function addthetoc() {
    cp -f "$1" ".$1.save"
    sed -e '/^## Table of Contents/,/<\/toc>/d' "$1" > ".$1.raw"
    ./md2toc.py < "$1" > ".$1.toc"
    cat ".$1.toc" ".$1.raw" >"$1"
}

for f in $MDSRC;
do
    addthetoc "$f"
done
