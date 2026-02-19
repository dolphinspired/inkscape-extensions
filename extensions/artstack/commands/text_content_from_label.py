"""
Update the text content of the selected text object(s) to match their label.
"""
import inkex

from argparse import ArgumentParser


class TextContentFromLabelExtension(inkex.EffectExtension):
    def add_arguments(self, pars: ArgumentParser):
        ...

    def effect(self):
        ...
