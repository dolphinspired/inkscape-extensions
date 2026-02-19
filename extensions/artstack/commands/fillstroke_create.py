"""
Duplicate the selected object(s), but with no stroke and the fill matching the original stroke's color.
"""
import inkex

from argparse import ArgumentParser


class FillstrokeCreateExtension(inkex.EffectExtension):
    def add_arguments(self, pars: ArgumentParser):
        ...

    def effect(self):
        ...
