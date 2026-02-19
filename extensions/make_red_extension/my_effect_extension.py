#!/usr/bin/env python
"""
Description of this extension
"""

import inkex


class MakeRedExtension(inkex.EffectExtension):
    """Please rename this class, don't keep it unnamed"""
    def add_arguments(self, pars):
        pars.add_argument("--my_option", type=bool,\
            help="An example option, put your options here")

    def effect(self):
        for elem in self.svg.selection:
            elem.style['fill'] = 'red'
            elem.style['fill-opacity'] = 1
            elem.style['opacity'] = 1

if __name__ == '__main__':
    MakeRedExtension().run()
