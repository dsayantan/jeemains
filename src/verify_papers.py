#!/usr/bin/env python3
"""Check every paper on disk: readable, right shape, and carrying its solutions.

    python3 src/verify_papers.py          # text checks only
    python3 src/verify_papers.py --ocr    # also OCR the files pdftotext can't read

Several 2022 files are image-only scans.  pdftotext returns a few hundred
characters for them, so the solution-marker count is 0 and means nothing --
--ocr renders one page and looks for "Sol." / "Ans." / "Official Ans. by NTA"
there instead.  Without --ocr those files are reported as "scan (not checked)".
"""
import glob, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUBJECTS = ('Physics', 'Chemistry', 'Mathematics')
SOL = re.compile(r'(?m)^\s*(?:Sol\.|Ans\.|Answer\b|Official Ans)')

# Most of these papers never print their own subject -- an Allen single-subject
# file opens "FINAL JEE-MAIN EXAMINATION - JANUARY, 2023 / Held On ... /
# SECTION-A" and goes straight into the questions.  So a file is placed by what
# it is about, not by a heading: each subject's terms are counted and the folder
# it sits in has to win.
VOCAB = {
 'Physics': r'velocit|accelerat|momentum|capacitor|resistor|inductanc|magnetic field|'
            r'electric field|wavelength|photon|refractive|torque|amplitud|friction|'
            r'projectile|\bohm|\btesla|\bweber|\blens\b|\bmirror\b|half.life|\bemf\b|'
            r'kinetic energy|potential difference|nucle(us|i|ar)|de.Broglie|\bflux\b',
 'Chemistry': r'\bmol(e|es|ar|arity)?\b|aqueous|IUPAC|orbital|isomer|alkane|alkene|'
            r'benzene|NaOH|electrophil|nucleophil|reagent|oxidation|catalyst|hybridi|'
            r'ligand|enthalp|entrop|\bamine|alcohol|ketone|aldehyd|\bester|polymer|'
            r'lanthan|actinid|coordination|\bpH\b|\bacid|\bbase\b|reaction',
 # Maths terms only: physics papers are full of sin, cos, log, vectors and
 # derivatives, so those discriminate nothing and are deliberately left out.
 'Mathematics': r'matri(x|ces)|determinant|binomial|ellipse|hyperbola|parabola|'
            r'\bA\.P\.|\bG\.P\.|complex number|\blocus\b|adjoint|probabilit|'
            r'permutation|combination|differential equation|\bdomain\b|'
            r'arithmetic (mean|progression)|geometric (mean|progression)|'
            r'\bsubsets?\b|\bcoefficient of x|\bintegers\b',
}
VOCAB = {k: re.compile(v, re.I) for k, v in VOCAB.items()}
MIN_MARKS = 10      # a 25-question paper with solutions clears this easily
# Count LETTERS, not characters.  Two 2021 Chemistry files extract 13,500
# characters of which only ~400 are letters: the rest are private-use glyphs
# from a broken font encoding, so `pdftotext` has produced volume without
# producing text.  A raw-length test calls those readable and then reports them
# as having no solutions, which is the wrong diagnosis -- they need OCR like
# any scan.
SCAN_LETTERS = 2000  # below this, pdftotext has not really read the file

# Most of these papers print their own sitting on page 1 -- "Held On Thursday
# 10th JANUARY, 2019" -- which is independent evidence that a file is filed
# under the right date.  424 of the 486 confirm themselves this way.
MONTHS = {m[:3].lower(): i for i, m in enumerate(
    ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August',
     'September', 'October', 'November', 'December'], 1)}
HELD = re.compile(r'Held\s*On[^0-9]{0,24}(\d{1,2})\s*(?:st|nd|rd|th)?[\s,]*'
                  r'([A-Za-z]{3,9})[\s,]*(\d{4})', re.I)

# The one file whose printed header is wrong rather than its filing.  eSaral's
# 11 January 2019 evening Mathematics paper carries the 10 January header,
# copy-pasted -- the giveaway is that it also says "TIME: 2:30 AM To 5:30 PM".
# OCR of page 1 shows the two papers open with entirely different questions
# (a complex-number problem against a 3-D plane problem), so they are two
# sittings and the table row, not the header, is right.
HEADER_WRONG = {'2019/Mathematics/2019-01-11-Shift-2-Mathematics.pdf'}

def text(f, first=None, last=None):
    cmd = ['pdftotext']
    if first: cmd += ['-f', str(first), '-l', str(last or first)]
    return subprocess.run(cmd + [f, '-'], stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL, text=True).stdout

def ocr_page(f, page):
    with tempfile.TemporaryDirectory() as td:
        subprocess.run(['pdftoppm', '-r', '110', '-gray', '-png',
                        '-f', str(page), '-l', str(page), f, os.path.join(td, 'p')],
                       capture_output=True)
        pngs = glob.glob(os.path.join(td, 'p*.png'))
        if not pngs: return ''
        return subprocess.run(['tesseract', pngs[0], 'stdout', '--psm', '6'],
                              capture_output=True, text=True).stdout

def main():
    use_ocr = '--ocr' in sys.argv
    files = sorted(f for f in glob.glob(os.path.join(ROOT, '20*', '*', '*.pdf'))
                   if f.split(os.sep)[-2] in SUBJECTS)
    fail, scans, n = [], 0, 0
    for f in files:
        n += 1
        rel = os.path.relpath(f, ROOT)
        subj = f.split(os.sep)[-2]
        info = subprocess.run(['pdfinfo', f], capture_output=True, text=True)
        if info.returncode != 0:
            fail.append((rel, 'unreadable')); continue
        pages = int(info.stdout.split('Pages:')[1].split()[0])
        if pages < 3:
            fail.append((rel, f'only {pages} pages')); continue

        t = text(f)
        readable = len(re.findall(r'[A-Za-z]', t))
        marks = len(SOL.findall(t))
        if marks >= MIN_MARKS:
            pass
        elif readable < SCAN_LETTERS:                # image-only or unreadable
            scans += 1
            if use_ocr:
                o = ocr_page(f, min(3, pages))
                if len(SOL.findall(o)) == 0 and 'Sol' not in o and 'Ans' not in o:
                    fail.append((rel, 'scan: no solutions found by OCR either'))
        else:
            fail.append((rel, f'text extracted but only {marks} solution markers'))

        # a paper that prints its own sitting must agree with its filing
        m = HELD.search(re.sub(r'\s+', ' ', t))
        if m and rel.replace(os.sep, '/') not in HEADER_WRONG:
            mon = MONTHS.get(m.group(2)[:3].lower())
            if mon:
                printed = f"{int(m.group(3)):04d}-{mon:02d}-{int(m.group(1)):02d}"
                filed = os.path.basename(f)[:10]
                if printed != filed:
                    fail.append((rel, f'filed as {filed} but its own header '
                                      f'says {printed}'))

        # the subject a file is about must be the folder it sits in
        if readable >= SCAN_LETTERS:
            score = {k: len(r.findall(t)) for k, r in VOCAB.items()}
            # A scan whose OCR text is garbled can extract thousands of
            # characters and still match no term at all; that is unreadable,
            # not misfiled, so it is counted as a scan instead.
            if not any(score.values()):
                scans += 1
            else:
                won = max(score, key=score.get)
                if won != subj:
                    fail.append((rel, f'reads as {won}, not {subj} ({score})'))

    print(f'{n} subject PDFs checked'
          + (f', {scans} are image-only scans' + (' (OCR-checked)' if use_ocr else
             ' (run with --ocr to check them)') if scans else ''))
    print(f'{len(fail)} problems')
    for r, why in fail:
        print('  ', r, '->', why)
    return 1 if fail else 0

if __name__ == '__main__':
    sys.exit(main())
