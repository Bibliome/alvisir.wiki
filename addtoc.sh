#!/bin/bash

MDSRC="Search-configuration.md Query-Syntax.md Web-UI-configuration.md Expander-specification-file.md Indexing-documents.md"

for f in $MDSRC;
do
    cp -f "$f" ".$f.save"
    ./md2toc.py < ".$f.save" > "$f"
done
