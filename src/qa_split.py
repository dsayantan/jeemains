# -*- coding: utf-8 -*-
"""Split a corpus entry into its stem, options, printed answer and solution.

A corpus row holds one question as a single blob of text, because that is how
the papers print it: the stem, then the options, then "Official Ans. by NTA
(3)", then "Sol." and the worked solution.  These pages need the four parts
separately, so this takes the blob apart.

**Everything here is the paper's own text.**  Nothing is authored; where a part
cannot be found it is returned empty and the page says so rather than inventing
one.

Four things the splitter has to survive, all of them recorded earlier in this
project's notes:

- the papers are **two-column**, so a neighbour's text can land in the middle of
  a stem;
- about a third of the collection is **OCR of a scan**, where `Sol.` may read as
  `Sol,` or `So1.`;
- a **numerical-value** question has no options at all;
- the answer marker takes at least four forms, and a paper sometimes prints two
  (NTA's and the publisher's) which must agree.
"""
import html as _html
import re

# the publisher's furniture, which appears in the middle of extracted text
JUNK = re.compile(
    r'(?:JEE\s*\|\s*NEET\s*\|\s*Class[^|]{0,40}|Download\s+eSaral\s+APP?|'
    r'JEE\s+Exam\s+Solution|www\.esaral\.c(?:om)?|Final\s+JEE-?Main\s+Exam[^|]{0,60}|'
    r'JEE\s*\(Main\)-?\d{4}[^|]{0,40}|Allen\s+Ans\.|LL\s*E|A\s*L\s*L\s*E\s*N)',
    re.I)

ANS = re.compile(
    r'(?:Official\s+Ans\.?\s*(?:by\s*NTA)?|Allen\s+Ans\.?|NTA\s+Ans\.?|'
    r'Ans(?:wer)?\.?)\s*[:\-]?\s*\(?\s*([1-4A-Da-d]|\d{1,6}(?:\.\d{1,2})?)\s*\)?')
SOL = re.compile(r'\b(?:Sol\s*[.,:]|Solution\s*[:\-]|So1\s*[.,:])', re.I)
OPT4 = re.compile(r'\((1|A)\)(.{1,260}?)\((2|B)\)(.{1,260}?)\((3|C)\)(.{1,260}?)'
                  r'\((4|D)\)(.{1,260}?)(?=(?:Official|Allen|NTA|Ans|Answer|Sol|$))',
                  re.S)
QNO = re.compile(r'^\s*(\d{1,4})\s*[.)]\s*')


# A column fragment often lands in front of the stem: "fR 7R 2 2 The light
# rays from an object ...".  It is short, carries few letters and no sentence,
# and the real stem starts at the first capitalised word that heads a run of
# ordinary words.
LEAD = re.compile(r'^(.{0,48}?)\b([A-Z][a-z]+(?:\s+[a-z]{2,}){3,})')


def strip_lead(stem):
    m = LEAD.match(stem)
    if not m:
        return stem
    pre = m.group(1)
    if not pre.strip():
        return stem
    # only drop it if the prefix really is debris rather than part of a sentence
    words = re.findall(r'[A-Za-z]{3,}', pre)
    if len(words) <= 1:
        return stem[m.start(2):]
    return stem


def tidy(s):
    # The extracted text sometimes carries HTML entities of its own -- an
    # apostrophe comes out of some papers as "&apos;".  Those have to be turned
    # back into characters here, or escaping them for the page yields
    # "&amp;apos;" and the reader sees the entity rather than the apostrophe.
    s = _html.unescape(s)
    s = JUNK.sub(' ', s)
    s = re.sub(r'\s+', ' ', s)
    return s.strip(' .,:;-')


# A second question's text landing inside this one is the single commonest
# damage in this corpus, because the papers are two-column and `pdftotext`
# interleaves them.  It is invisible to any check of structure -- a merged
# entry still has a stem, four options, an answer and a solution, and still
# reads as prose; it just happens to be two questions' prose.  These are the
# marks it leaves.
MERGE_SOL = SOL                      # a second "Sol." means a second question
MERGE_QNO = re.compile(r'(?<![\w.])\d{1,3}\.\s+[A-Z(]')


def merge_signals(text):
    """How much evidence there is that two questions have been run together."""
    t = re.sub(r'\s+', ' ', text)
    return (max(0, len(MERGE_SOL.findall(t)) - 1)
            + max(0, len(MERGE_QNO.findall(t)) - 1)
            + max(0, len(ANS.findall(t)) - 2))


def split(text):
    """-> dict(stem, opts, answer, solution, kind).

    `kind` is 'mcq' when four options survived, 'num' when the question has a
    blank to fill, and 'unknown' when neither could be made out.
    """
    t = re.sub(r'\s+', ' ', text).strip()
    t = QNO.sub('', t)

    # where the answer and the solution begin; the stem ends at the earlier
    a = ANS.search(t)
    s = SOL.search(t)
    cut = min([m.start() for m in (a, s) if m] or [len(t)])
    head, tail = t[:cut], t[cut:]

    answer = a.group(1) if a else ''
    # a paper sometimes prints NTA's answer and the publisher's; if both are
    # there and they disagree, neither is trusted
    others = [m.group(1) for m in ANS.finditer(t)]
    if len({o.upper() for o in others}) > 1:
        answer = ''

    solution = ''
    if s:
        solution = tidy(t[s.end():])
        # the solution often runs into the next question's number; stop there
        solution = re.split(r'(?<=[.\)])\s+\d{1,3}\.\s+[A-Z]', solution)[0]

    m = OPT4.search(head)
    if m:
        opts = [tidy(m.group(i)) for i in (2, 4, 6, 8)]
        stem = strip_lead(tidy(head[:m.start()]))
        kind = 'mcq' if all(o for o in opts) else 'unknown'
    else:
        opts, stem = [], strip_lead(tidy(head))
        kind = 'num' if re.search(r'_{3,}|nearest integer', head, re.I) else 'unknown'

    return dict(stem=stem, opts=opts, answer=answer, solution=solution,
                kind=kind, merged=merge_signals(text))


def quality(part):
    """0-100: how much of this entry is usable.

    It counts what is actually present rather than guessing.  Two penalties
    that look obvious are deliberately NOT applied per character:

    - **Stray single letters are not debris in these subjects.**  "x", "n",
      "A", "B" are variables.  Penalising them per occurrence scored a clean
      algebra question at zero.
    - **Lost symbols are counted as a proportion, not a count.**  A maths
      solution drops its Greek letters and operators into private-use glyphs,
      so a long correct solution accumulates more of them than a short one; a
      per-character penalty punishes length rather than damage.
    """
    stem, sol = part['stem'], part['solution']
    if not stem:
        return 0
    merged = part.get('merged', 0)
    letters = len(re.findall(r'[A-Za-z]', stem))
    opts = part['opts']
    body = stem + ' ' + sol + ' ' + ' '.join(opts)
    weird = len(re.findall(r'[\ue000-\uf8ff\ufffd]', body))
    lost = weird / max(len(body), 1)          # how much of it did not survive

    # Options carry the answer, so damage there costs more than damage in the
    # stem: an option list reading "tan? (=", "cos \"| 7" is unusable however
    # well the question reads.
    bad_opts = 0
    if opts:
        for o in opts:
            if len(re.findall(r'[A-Za-z0-9]', o)) < 2:
                bad_opts += 1
            elif re.search(r'[\ue000-\uf8ff\ufffd]', o):
                bad_opts += 1

    score = 0
    score += 34 if letters >= 40 else letters * 34 // 40
    score += 22 if part['kind'] in ('mcq', 'num') else 0
    score += 18 if part['answer'] else 0
    score += 26 if len(sol) >= 40 else len(sol) * 26 // 40
    score = int(score * (1 - min(lost * 3, 0.95)))
    # a merged entry is worth far less than a damaged one: a reader can see
    # past lost symbols, but not past a sentence from another question
    return max(0, min(100, score - merged * 22 - bad_opts * 14))
