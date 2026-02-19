"""
Split the selected object(s) into two objects, one with only the fill and the other with only the stroke.
"""
import inkex

from argparse import ArgumentParser


class FillstrokeSplitExtension(inkex.EffectExtension):
    def add_arguments(self, pars: ArgumentParser):
        ...

    def effect(self):
        ...
