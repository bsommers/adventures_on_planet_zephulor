"""Safe pickle helpers for Adventures on Planet Zephulor.

The game's data files (maps, characters, scenes, config, saved games) were
written by Python 2 using pickle protocol 0.  Python 3 can still read them,
but plain pickle.load() will execute arbitrary code from a malicious file, so
loading goes through an Unpickler that only permits plain data types and
pygame.Rect.
"""

import pickle

_ALLOWED = {
    ("builtins", "set"),
    ("builtins", "frozenset"),
    ("builtins", "complex"),
    ("builtins", "bytearray"),
    ("copyreg", "_reconstructor"),
    ("builtins", "object"),
    ("pygame.rect", "Rect"),
    ("pygame", "Rect"),
    ("pygame", "rect"),
}


class _SafeUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        # Python 2 module names that map onto Python 3 builtins
        if module == "__builtin__":
            module = "builtins"
        if (module, name) in _ALLOWED:
            return super().find_class(module, name)
        raise pickle.UnpicklingError("forbidden global in data file: %s.%s" % (module, name))


def load(f):
    """Load one pickled object from a binary file object."""
    return _SafeUnpickler(f, encoding="latin1").load()


def dump(obj, f):
    """Dump one object (protocol 0, matching the original file format)."""
    pickle.dump(obj, f, 0)
