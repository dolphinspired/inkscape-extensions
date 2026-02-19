"""
Update the label of the selected text object(s) to match their content.
"""
import inkex

from argparse import ArgumentParser


class TextLabelFromContentExtension(inkex.EffectExtension):
    def add_arguments(self, pars: ArgumentParser):
        ...

    def effect(self):
        ...
