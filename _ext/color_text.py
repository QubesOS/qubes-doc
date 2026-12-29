"""Qubes OS Text color changer for Sphinx. Copied and adjusted from https://github.com/atsphinx/color-text"""
from docutils import nodes
from docutils.writers import Writer
from sphinx.application import Sphinx
from sphinx.domains import Domain
from sphinx.util.docutils import SphinxRole

__version__ = "0.1.2"

COLORS = {
    "red-600": "var(--red-600)",
    "blue-500": "var(--blue-500)",
    "yellow-400": "var(--yellow-400)"
}

"""
`Qubes OS colors <https://doc.qubes-os.org/en/r4.3/developer/general/usability-ux.html#colors>`_.
"""


class ColorRole(SphinxRole): 
    def __init__(self, color_code: str): 
        self._color_code = color_code

    def run(self):  
        messages = []
        node = ColorText(self.rawtext, self.text)
        node["style"] = f"color: {self._color_code}"
        return [node], messages


class ColorDomain(Domain):
    name = "color"
    label = "Color text"
    roles = {k: ColorRole(v) for k, v in COLORS.items()}


class ColorText(nodes.Inline, nodes.TextElement):
    pass


def visit_color_text(self: Writer, node: ColorText):
    self.body.append(self.starttag(node, "span", "", style=node["style"]))


def depart_color_text(self: Writer, node: ColorText):
    self.body.append("</span>")


def setup(app: Sphinx):
    app.add_domain(ColorDomain)
    app.add_node(ColorText, html=(visit_color_text, depart_color_text))
    return {
        "version": __version__,
        "env_version": 1,
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }

