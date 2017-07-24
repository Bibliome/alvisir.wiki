#!/usr/bin/python

from sys import argv, stdin
import re

if len(argv) == 2:
    if argv[1] == 'strip':
        STRIP = True
    else:
        raise Error('unknown command "%s"' % argv[1])
elif len(argv) != 1:
    raise Error('Usage: %s [strip]' % argv[0])
else:
    STRIP = False
        
TOC_HEADER = '## Table of Contents'
TOC_END = '</toc>'
HEADER = re.compile('^(?P<level>[#]+)\s+(?P<title>.*)$')
HREF = re.compile('^<a name=".*" />$')

class Header:
    def __init__(self, n, level, title):
        self.level = level
        self.title = title
        self.toc_title = title.split('(')[0].strip()
        self.href = '%d-%s' % (n, self.toc_title.replace(' ', '-').replace('`', ''))

        
LINES = []
HEADERS = []
in_toc = False
in_href = False

for n, line in enumerate(stdin):
    line = line.rstrip()
    if in_toc:
        if line == TOC_END:
            in_toc = False
        continue
    if line == TOC_HEADER:
        in_toc = True
        continue
    if in_href:
        if line == '':
            in_href = False
        continue
    m = HREF.match(line)
    if m is not None:
        in_href = True
        continue
    if not STRIP:
        m = HEADER.match(line)
        if m is not None:
            level = len(m.group('level')) - 2
            title = m.group('title')
            header = Header(n, level, title)
            HEADERS.append(header)
            LINES.append('<a name="%s" />' % header.href)
            LINES.append('')
    LINES.append(line)

if not STRIP:
    print TOC_HEADER
    print
    for header in HEADERS:
        print '> %s* [%s](#%s)' % (('  ' * header.level), header.toc_title, header.href)
    print TOC_END
    if LINES[0] != '':
        print
for line in LINES:
    print line
