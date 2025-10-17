# read version from installed package
from importlib.metadata import version

__version__ = version('pystack')

from sys import modules

import sub_package.module_a as maa
import sub_package.module_b as mab


class Pystack:
    def __init__(self):
        self.module_a = maa
        self.module_b = mab

    def info(self):
        return {'module_a': self.module_a.ma, 'module_b': self.module_b.mb}

    def __repr__(self):
        return f'<Pystack module_a: {self.module_a.ma}, module_b: {self.module_b.mb}>'

    def __str__(self):
        return f'Pystack with module_a: {self.module_a.ma} and module_b: {self.module_b.mb}'
