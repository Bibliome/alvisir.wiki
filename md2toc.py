#!/usr/bin/python

from sys import argv, stdin
import re

HEADER = re.compile('^(?P<level>[#]+)\s+(?P<title>.*)$')

print '## Table of Contents'
print
for line in stdin:
    line = line.strip()
    m = HEADER.match(line)
    if m is None:
        continue
    level = len(m.group('level')) - 2
    title = m.group('title')
    label = title
    ref = title.replace('`', '').replace('(', '').replace(')', '').replace(' ', '-')
    print '> %s* [%s](#%s)' % (('  ' * level), label, ref)
    #print '<div class="toc toc-level-%d"><a href="#%s">%s</a></div>' % (level, title.lower().replace(' ', '-'), title)
print '</toc>'
print
