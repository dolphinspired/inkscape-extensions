"""
Update the path of a fill object to match the stroke object it was created from.
"""
import inkex

from argparse import ArgumentParser


class FillstrokeUpdateExtension(inkex.EffectExtension):
    def add_arguments(self, pars: ArgumentParser):
        ...

    def effect(self):
        ...
