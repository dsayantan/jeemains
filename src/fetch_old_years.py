#!/usr/bin/env python3
"""Download the JEE Main papers for 2019, 2020 and 2021 from the eSaral archive.

    python3 src/fetch_old_years.py --dry-run     # parse and report, fetch nothing
    python3 src/fetch_old_years.py [2019 2020 2021]

The 2022-2026 papers were fetched by hand and by the Allen route; these three
years are only on eSaral, whose year pages are **tables**: each row has a date
cell reading like "24th Feb 2021- Shift 1" and a cell holding the three subject
links.  Parsing the row is far safer than parsing the filename, which changes
format every year -- `2402-Physics-...-Morning.pdf` in 2021,
`07 jan shift 01-Physics-v3-Image.pdf` in 2020 and
`09-01-19-Morning-Physics-With-Solution (NXPowerLite Copy).pdf` in 2019.

Three download traps, all recorded from the first pass over 2022-2026:

- **`curl` globs `[` and `]`**, which these filenames contain, so every fetch
  needs `-g`.
- **Spaces and brackets must be percent-encoded** or the server 404s.
- A file that comes back as HTML (an error page) or under ~20 kB is not a
  paper; it is written nowhere and reported instead.

Files land as `<year>/<Subject>/<YYYY-MM-DD>-Shift-<n>-<Subject>.pdf`, the same
shape `build_readme.py` and `verify_papers.py` expect.
"""
import html as _html
import os
import re
import subprocess
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = ('Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) '
      'Chrome/125.0 Safari/537.36')
YEARS = ('2019', '2020', '2021')
PAGE = 'https://www.esaral.com/jee/jee-main-{}-question-papers/'

MONTH = {'jan': 1, 'feb': 2, 'mar': 3, 'apr': 4, 'may': 5, 'jun': 6, 'jul': 7,
         'aug': 8, 'sep': 9, 'oct': 10, 'nov': 11, 'dec': 12}
SUBJ = {'maths': 'Mathematics', 'math': 'Mathematics',
        'mathematics': 'Mathematics', 'physics': 'Physics',
        'chemistry': 'Chemistry'}

ROW = re.compile(r'<tr\b.*?</tr>', re.S | re.I)
CELL = re.compile(r'<td\b.*?</td>', re.S | re.I)
# Two 2019 hrefs end in ".pdf." -- a stray full stop in eSaral's own markup.
# Requiring the quote immediately after ".pdf" silently drops them, which cost
# two papers on the first pass, so trailing punctuation is allowed and trimmed.
LINK = re.compile(r'<a[^>]+href="([^"]+?\.pdf)[.\s]*"[^>]*>(.*?)</a>',
                  re.S | re.I)


def text(s):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', _html.unescape(s))).strip()


def parse_label(label, year):
    """"24th Feb 2021- Shift 1" -> ('2021-02-24', 1), or None.

    The shift word is sometimes "Shift 1" and sometimes "Morning"/"Evening";
    both appear on these pages and both mean the same two sittings.
    """
    t = label.lower()
    m = re.search(r'(\d{1,2})\s*(?:st|nd|rd|th)?\s*([a-z]{3,9})\s*,?\s*(\d{4})?', t)
    if not m:
        return None
    day = int(m.group(1))
    mon = MONTH.get(m.group(2)[:3])
    if not mon:
        return None
    yr = m.group(3) or year
    sh = None
    if re.search(r'shift\s*-?\s*1|morning|first\s*shift', t):
        sh = 1
    elif re.search(r'shift\s*-?\s*2|evening|afternoon|second\s*shift', t):
        sh = 2
    if sh is None:
        return None
    return f"{yr}-{mon:02d}-{day:02d}", sh


def parse(page_html, year):
    """[(date, shift, {Subject: url})] from a year page's table."""
    out, label = [], None
    for row in ROW.findall(page_html):
        cells = CELL.findall(row)
        if not cells:
            continue
        # the date is not always the first cell: 2019's table opens with a
        # serial-number column, so try every cell until one parses
        for cell in cells:
            got = parse_label(text(cell), year)
            if got:
                label = got
                break
        links = {}
        for cell in cells:
            for href, anchor in LINK.findall(cell):
                sub = SUBJ.get(text(anchor).lower())
                if sub:
                    links[sub] = href
        if links:
            # a row whose own first cell has no date keeps the previous one,
            # which is how these tables carry a session heading
            if not label:
                continue
            out.append((label[0], label[1], links))
    return out


def fetch(url, dest):
    """True if a real PDF landed at dest."""
    # percent-encode the path but leave an already-encoded URL alone
    parts = urllib.parse.urlsplit(url)
    path = urllib.parse.quote(urllib.parse.unquote(parts.path), safe='/%')
    safe = urllib.parse.urlunsplit((parts.scheme, parts.netloc, path, '', ''))
    tmp = dest + '.part'
    r = subprocess.run(['curl', '-sLg', '--max-time', '180', '-A', UA,
                        '-o', tmp, safe],
                       stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    if r.returncode != 0 or not os.path.exists(tmp):
        if os.path.exists(tmp):
            os.remove(tmp)
        return False
    head = open(tmp, 'rb').read(5)
    if head[:4] != b'%PDF' or os.path.getsize(tmp) < 20000:
        os.remove(tmp)
        return False
    os.replace(tmp, dest)
    return True


def main():
    want = [a for a in sys.argv[1:] if a in YEARS] or list(YEARS)
    dry = '--dry-run' in sys.argv
    total = ok = skip = fail = 0
    for year in want:
        page = os.path.join('/var/tmp', f'es-{year}.html')
        if not os.path.exists(page):
            subprocess.run(['curl', '-sL', '-A', UA, '-o', page,
                            PAGE.format(year)], stderr=subprocess.DEVNULL)
        rows = parse(open(page, encoding='utf-8', errors='replace').read(), year)
        shifts = sorted({(d, s) for d, s, _ in rows})
        print(f"\n=== {year}: {len(rows)} rows, {len(shifts)} shifts, "
              f"{sum(len(v) for _, _, v in rows)} papers")
        for date, shift, links in rows:
            for sub, url in sorted(links.items()):
                total += 1
                out_dir = os.path.join(ROOT, year, sub)
                dest = os.path.join(out_dir,
                                    f"{date}-Shift-{shift}-{sub}.pdf")
                if os.path.exists(dest):
                    skip += 1
                    continue
                if dry:
                    continue
                os.makedirs(out_dir, exist_ok=True)
                if fetch(url, dest):
                    ok += 1
                else:
                    fail += 1
                    print(f"   FAILED {date} S{shift} {sub}: {url[-70:]}")
        for d, s in shifts:
            n = len([1 for dd, ss, v in rows if (dd, ss) == (d, s)
                     for _ in v])
            if n != 3:
                print(f"   note: {d} Shift {s} has {n} paper(s), not 3")
    print(f"\n{total} papers listed; {ok} downloaded, {skip} already here, "
          f"{fail} failed")
    return 1 if fail else 0


if __name__ == '__main__':
    sys.exit(main())
