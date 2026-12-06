#!/usr/bin/env python3
"""The formula card: one formula, explained, with a figure and an example.

A card is the unit of the revision decks.  It carries

  name     what the formula is called
  formula  the formula itself, as it should be memorised
  explain  what it says, when it applies, and the condition that limits it
  fig      an optional figure name from figs_<subject>.py
  pyq      ids of past-paper questions that use it, as "date/shift/qno"
  ex       a short worked example of the author's own, used when no past-paper
           question in the bank turns on this formula alone

A past-paper question usually needs several formulae, so the same id may appear
on more than one card -- that is the point, and `verify_site.py` does not treat
reuse as an error.
"""


def F(name, formula, explain, fig=None, pyq=(), ex=None):
    return dict(name=name, formula=formula, explain=explain, fig=fig,
                pyq=list(pyq), ex=ex)


def index(pyq_module):
    """-> {id: entry} for the verified question bank of one subject."""
    out = {}
    for e in pyq_module.ALL:
        out[f"{e['date']}/{e['shift']}/{e['qno']}"] = e
    return out
