"""Chapter taxonomy for JEE Main, and the signatures that place a question in one.

Chapters follow the NTA syllabus.  `SIG` maps a chapter to (weight, regex)
pairs; a question scores the sum of the weights of every pattern that fires, and
the highest-scoring chapter wins.  Weight 3 patterns are near-decisive names of
the topic, weight 2 are strong, weight 1 are supporting terms that only matter
when several agree.

Two rules learned from getting this wrong:

* **A term shared with another chapter must not be weight 3.**  "frequency"
  belongs to Oscillations, Waves, AC, Modern Physics and EM Waves alike.
* **Organic chemistry questions are mostly structures.**  Their text is short
  and formula-heavy, so the reagent names carry the signal, not prose.
"""
import re

PHYSICS = [
 'Units, Dimensions, Errors and Experimental Skills', 'Kinematics', 'Laws of Motion',
 'Work, Energy and Power', 'Centre of Mass and Collisions', 'Rotational Motion',
 'Gravitation', 'Mechanical Properties of Solids', 'Mechanical Properties of Fluids',
 'Thermal Properties and Calorimetry', 'Kinetic Theory of Gases', 'Thermodynamics',
 'Oscillations', 'Waves and Sound', 'Electrostatics', 'Capacitance',
 'Current Electricity', 'Moving Charges and Magnetism', 'Magnetism and Matter',
 'Electromagnetic Induction', 'Alternating Current', 'Electromagnetic Waves',
 'Ray Optics', 'Wave Optics', 'Dual Nature of Matter and Radiation',
 'Atoms', 'Nuclei', 'Semiconductor Electronics', 'Communication Systems',
]

CHEMISTRY = [
 'Some Basic Concepts of Chemistry', 'Atomic Structure',
 'Chemical Bonding and Molecular Structure', 'States of Matter',
 'Chemical Thermodynamics', 'Equilibrium', 'Redox Reactions',
 'Solutions', 'Electrochemistry', 'Chemical Kinetics',
 'Solid State and Surface Chemistry',
 'Classification of Elements and Periodicity', 'Hydrogen and s-Block Elements',
 'p-Block Elements', 'd- and f-Block Elements', 'Coordination Compounds',
 'Isolation of Metals and Environmental Chemistry',
 'Basic Principles of Organic Chemistry', 'Hydrocarbons',
 'Haloalkanes and Haloarenes', 'Alcohols, Phenols and Ethers',
 'Aldehydes, Ketones and Carboxylic Acids', 'Organic Compounds containing Nitrogen',
 'Biomolecules, Polymers and Everyday Chemistry', 'Practical and Analytical Chemistry',
]

MATHS = [
 'Sets, Relations and Functions', 'Complex Numbers and Quadratic Equations',
 'Matrices and Determinants', 'Permutations and Combinations',
 'Binomial Theorem', 'Sequences and Series',
 'Limits, Continuity and Differentiability', 'Application of Derivatives',
 'Indefinite Integration', 'Definite Integration and Areas',
 'Differential Equations', 'Straight Lines', 'Circles', 'Conic Sections',
 'Three Dimensional Geometry', 'Vector Algebra', 'Statistics', 'Probability',
 'Trigonometry and Inverse Trigonometry', 'Mathematical Reasoning',
]

CHAPTERS = {'Physics': PHYSICS, 'Chemistry': CHEMISTRY, 'Mathematics': MATHS}

def _c(*pairs):
    return [(w, re.compile(p, re.I)) for w, p in pairs]
