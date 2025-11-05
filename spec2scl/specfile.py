try:
    from functools import reduce
except ImportError:
    pass  # we're on Python 2 => ok
import re

from spec2scl import settings


class Specfile(object):

    def __init__(self, specfile):
        if not isinstance(specfile, str):
            self.specfile = ''.join(specfile)
        else:
            self.specfile = specfile

        self.sections = self.split_sections()

    def __contains__(self, what):
        return reduce(lambda x, y: x or (what in y[1]), self.sections, False)

    def __str__(self):
        # in tests (maybe in reality, too), we may have an empty header, which will result in
        # putting unnecessary newlines on top => leave out empty sections from joining
        return '\n\n'.join([section for section in list(zip(*self.sections))[1] if section])
