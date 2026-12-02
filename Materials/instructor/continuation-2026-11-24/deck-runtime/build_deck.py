#!/usr/bin/env python3
"""Assemble a deck from the shell, a slides file and optional theme CSS.

Usage:
  python build_deck.py --slides slides.html --title "Deck title" --out deck.html \
      [--theme theme.css] [--lang en] [--shell path/to/deck-shell.html]

slides.html holds only <section class="s">…</section> blocks.
theme.css holds token overrides (a :root{...} block, a dark @media block, fonts) and
any deck-specific CSS. It is inserted after the base styles.
"""
import argparse, os, sys

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument('--slides', required=True)
    ap.add_argument('--title', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--theme')
    ap.add_argument('--lang', default='en')
    ap.add_argument('--shell', default=os.path.join(here, '..', 'assets', 'deck-shell.html'))
    a = ap.parse_args()
    shell = open(a.shell, encoding='utf-8').read()
    slides = open(a.slides, encoding='utf-8').read()
    theme = open(a.theme, encoding='utf-8').read() if a.theme else ''
    n = slides.count('<section class="s"')
    if n == 0:
        sys.exit('No <section class="s"> blocks found in the slides file.')
    out = (shell.replace('{{TITLE}}', a.title).replace('{{LANG}}', a.lang)
                .replace('{{THEME_CSS}}', theme).replace('{{SLIDES}}', slides))
    if '{{' in out:
        print('warning: unreplaced placeholder left in output', file=sys.stderr)
    open(a.out, 'w', encoding='utf-8').write(out)
    print(f'built {a.out}: {n} slides, {len(out)//1024} KB')

if __name__ == '__main__':
    main()
