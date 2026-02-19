"""
Move an object into the group directly beneath it in z-order.
"""
import inkex

from argparse import ArgumentParser


class DropIntoGroupExtension(inkex.EffectExtension):
    def add_arguments(self, pars: ArgumentParser):
        ...

    def effect(self):
        ...
