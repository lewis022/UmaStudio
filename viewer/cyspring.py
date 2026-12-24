"""Safe fallback for the Japanese Steam build's unavailable CySpring plugin.

The original module (kept as ``_cyspring_jp_orig`` in the packaged archive)
tries to load the game's Unity plugin from the install folder. In the
protected Japanese Steam build that DLL needs the running game's native
runtime and raises WinError 1114 when loaded into this viewer.

The viewer already treats a character without spring bones as valid. Models
are still drawn, with hair and cloth left in their skinned/animated pose.
This wrapper keeps the same describe/step interface but returns an empty
simulation. Only optional hair and cloth spring physics are skipped.
"""


class Simulation:
    """No-op simulation with the same describe/step surface as the original."""

    def __init__(self, physics, nodes, body_fit=None):
        self.disabled = True
        self.physics = physics

    def describe(self):
        return {'parents': [], 'roots': [], 'bones': [], 'hip': None}

    def step(self, raw):
        return b''
