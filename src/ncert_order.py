# -*- coding: utf-8 -*-
"""The NCERT chapter order, and the rule for a question that spans two chapters.

The brief: *"if a problem uses concepts of more than one chapter, include it in
the chapter which is part of a later chapter in the NCERT index."*  So the
ordering below is not alphabetical and not by weightage -- it is the order the
NCERT Class 11 and Class 12 textbooks run in, Class 11 first, and a tie is
broken by taking the **larger** index.

The reasoning behind the rule is sound: a question that needs both Kinematics
and Rotational Motion is a rotational-motion question that happens to use
kinematics, because the later chapter is the one that assumes the earlier.  So
filing it under the later chapter puts it where a student who has reached that
point in the book will look for it.

The chapter names are this project's own (`chapters.py`), which merge a few
NCERT chapters that JEE treats together -- "Matrices and Determinants" is two
NCERT chapters, and "Limits, Continuity and Differentiability" spans Class 11
Limits and Class 12 Continuity.  Each is placed at the position of its **last**
constituent NCERT chapter, for the same reason.
"""

# (chapter, NCERT book and chapter it ends at) -- the integer is what orders
# the page and what breaks a tie.
PHYSICS = [
    ('Units, Dimensions, Errors and Experimental Skills', 'XI-1 Units and Measurement'),
    ('Kinematics',                      'XI-3 Motion in a Straight Line / Plane'),
    ('Laws of Motion',                  'XI-5 Laws of Motion'),
    ('Work, Energy and Power',          'XI-6 Work, Energy and Power'),
    ('Centre of Mass and Collisions',   'XI-7 System of Particles'),
    ('Rotational Motion',               'XI-7 Rotational Motion'),
    ('Gravitation',                     'XI-8 Gravitation'),
    ('Mechanical Properties of Solids', 'XI-9 Mechanical Properties of Solids'),
    ('Mechanical Properties of Fluids', 'XI-10 Mechanical Properties of Fluids'),
    ('Thermal Properties and Calorimetry', 'XI-11 Thermal Properties of Matter'),
    ('Thermodynamics',                  'XI-12 Thermodynamics'),
    ('Kinetic Theory of Gases',         'XI-13 Kinetic Theory'),
    ('Oscillations',                    'XI-14 Oscillations'),
    ('Waves and Sound',                 'XI-15 Waves'),
    ('Electrostatics',                  'XII-2 Electrostatic Potential'),
    ('Capacitance',                     'XII-2 Capacitance'),
    ('Current Electricity',             'XII-3 Current Electricity'),
    ('Moving Charges and Magnetism',    'XII-4 Moving Charges and Magnetism'),
    ('Magnetism and Matter',            'XII-5 Magnetism and Matter'),
    ('Electromagnetic Induction',       'XII-6 Electromagnetic Induction'),
    ('Alternating Current',             'XII-7 Alternating Current'),
    ('Electromagnetic Waves',           'XII-8 Electromagnetic Waves'),
    ('Ray Optics',                      'XII-9 Ray Optics'),
    ('Wave Optics',                     'XII-10 Wave Optics'),
    ('Dual Nature of Matter and Radiation', 'XII-11 Dual Nature'),
    ('Atoms',                           'XII-12 Atoms'),
    ('Nuclei',                          'XII-13 Nuclei'),
    ('Semiconductor Electronics',       'XII-14 Semiconductor Electronics'),
    ('Communication Systems',           'XII-15 Communication Systems (dropped 2024)'),
]

CHEMISTRY = [
    ('Some Basic Concepts of Chemistry', 'XI-1 Some Basic Concepts'),
    ('Atomic Structure',                 'XI-2 Structure of Atom'),
    ('Classification of Elements and Periodicity', 'XI-3 Periodicity'),
    ('Chemical Bonding and Molecular Structure', 'XI-4 Chemical Bonding'),
    ('States of Matter',                 'XI-5 States of Matter (dropped 2024)'),
    ('Chemical Thermodynamics',          'XI-6 Thermodynamics'),
    ('Equilibrium',                      'XI-7 Equilibrium'),
    ('Redox Reactions',                  'XI-8 Redox Reactions'),
    ('Hydrogen and s-Block Elements',    'XI-10 s-Block Elements'),
    ('p-Block Elements',                 'XI-11 / XII-7 p-Block Elements'),
    ('Basic Principles of Organic Chemistry', 'XI-12 Organic Chemistry: Basic Principles'),
    ('Hydrocarbons',                     'XI-13 Hydrocarbons'),
    ('Solid State and Surface Chemistry', 'XII-1 / XII-5 (dropped 2024)'),
    ('Solutions',                        'XII-2 Solutions'),
    ('Electrochemistry',                 'XII-3 Electrochemistry'),
    ('Chemical Kinetics',                'XII-4 Chemical Kinetics'),
    ('Isolation of Metals and Environmental Chemistry', 'XII-6 (dropped 2024)'),
    ('d- and f-Block Elements',          'XII-8 d- and f-Block Elements'),
    ('Coordination Compounds',           'XII-9 Coordination Compounds'),
    ('Haloalkanes and Haloarenes',       'XII-10 Haloalkanes and Haloarenes'),
    ('Alcohols, Phenols and Ethers',     'XII-11 Alcohols, Phenols and Ethers'),
    ('Aldehydes, Ketones and Carboxylic Acids', 'XII-12 Aldehydes and Ketones'),
    ('Organic Compounds containing Nitrogen', 'XII-13 Amines'),
    ('Biomolecules, Polymers and Everyday Chemistry', 'XII-14 Biomolecules'),
    ('Practical and Analytical Chemistry', 'XII Practical Chemistry'),
]

MATHEMATICS = [
    ('Sets, Relations and Functions',    'XI-2 / XII-1 Relations and Functions'),
    ('Trigonometry and Inverse Trigonometry', 'XI-3 / XII-2 Inverse Trigonometric Functions'),
    ('Complex Numbers and Quadratic Equations', 'XI-5 Complex Numbers'),
    ('Permutations and Combinations',    'XI-7 Permutations and Combinations'),
    ('Binomial Theorem',                 'XI-8 Binomial Theorem'),
    ('Sequences and Series',             'XI-9 Sequences and Series'),
    ('Straight Lines',                   'XI-10 Straight Lines'),
    ('Circles',                          'XI-11 Conic Sections: Circle'),
    ('Conic Sections',                   'XI-11 Conic Sections'),
    ('Statistics',                       'XI-15 Statistics'),
    ('Mathematical Reasoning',           'XI-14 Mathematical Reasoning (dropped 2024)'),
    ('Matrices and Determinants',        'XII-4 Determinants'),
    ('Limits, Continuity and Differentiability', 'XII-5 Continuity and Differentiability'),
    ('Application of Derivatives',       'XII-6 Application of Derivatives'),
    ('Indefinite Integration',           'XII-7 Integrals'),
    ('Definite Integration and Areas',   'XII-8 Application of Integrals'),
    ('Differential Equations',           'XII-9 Differential Equations'),
    ('Vector Algebra',                   'XII-10 Vector Algebra'),
    ('Three Dimensional Geometry',       'XII-11 Three Dimensional Geometry'),
    ('Probability',                      'XII-13 Probability'),
]

BOOKS = {'Physics': PHYSICS, 'Chemistry': CHEMISTRY, 'Mathematics': MATHEMATICS}

ORDER = {sub: {ch: i for i, (ch, _) in enumerate(lst)}
         for sub, lst in BOOKS.items()}
NCERT = {sub: dict(lst) for sub, lst in BOOKS.items()}


def rank(subject, chapter):
    """Where a chapter sits in the NCERT run.  Unknown chapters sort last."""
    return ORDER[subject].get(chapter, 999)


def later(subject, chapters):
    """Of several candidate chapters, the one that comes later in NCERT.

    This is the brief's rule, and it is the right one: the later chapter is the
    one that assumes the earlier, so a question needing both belongs to it.
    """
    chapters = [c for c in chapters if c]
    if not chapters:
        return None
    return max(chapters, key=lambda c: (rank(subject, c), c))


def check():
    from chapters import CHAPTERS
    bad = []
    for sub, lst in BOOKS.items():
        mine = {c for c, _ in lst}
        theirs = set(CHAPTERS[sub])
        bad += [f"{sub}: in the NCERT order but not in chapters.py: {c}"
                for c in sorted(mine - theirs)]
        bad += [f"{sub}: in chapters.py but not placed in the NCERT order: {c}"
                for c in sorted(theirs - mine)]
    return bad


if __name__ == '__main__':
    problems = check()
    for p in problems:
        print(p)
    print(f"{sum(len(v) for v in BOOKS.values())} chapters placed, "
          f"{len(problems)} problems")
