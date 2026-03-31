import re
import unicodedata
from abc import ABC, abstractmethod


RE_ANSI = re.compile(f"(\\033\[\d+m)")


class ansi:
    RESET = "\033[0m"
    HEADER = "\033[95m"
    OKBLUE = "\033[94m"
    OKCYAN = "\033[96m"
    OKGREEN = "\033[92m"
    WARNING = "\033[93m"
    FAIL = "\033[91m"
    ENDC = "\033[0m"
    BOLD = "\033[1m"
    UNDERLINE = "\033[4m"
    ITALIC = "\033[3m"


class Table:
  def __init__(self, row=[], title=None):
    self.set_data(row)
    self.title = title

  def set_data(self, row):
    for r in row:
      for idx, c in enumerate(r):
        if type(c) in [int, float]:
          r[idx] = Text([str(c)], [ansi.ITALIC])
  
    self.row = [Row(r) if type(r) is list else r for r in row]

    for x in range(self.columns):
      for r in self.row:
        r.cell[x].width = self.width[x]

  @property
  def columns(self):
    return len(self.row[0]) if len(self.row) != 0 else 0

  @property
  def width(self):
    return [max(r.cell[x].width for r in self.row) for x in range(self.columns)]

  def __str__(self):
    text = ansi.RESET

    if self.title:
      title = Cell(Text(
        list(map(lambda x: x + "\n", self.title.split("\n"))),
        [ansi.UNDERLINE for i in range(self.title.count("\n") + 1)],
      ))
      title.text.text[-1] = title.text.text[-1][:-1]  # remove "\n" for last line

      if len(self.row) > 0:
        title.width = self.row[0].row_width
      title.height -= 1
      title.align = 0

      for line in title:
        text += line + "\n"
        text += ansi.RESET

    for row in self.row:
      text += row.splitter() + "\n"
      text += str(row) + "\n"

    text += self.row[0].splitter() + "\n"

    return text


class Row:
  def __init__(self, cell=[]):
    self.cell = [Cell(c) if type(c) is not Cell else c for c in cell]
    self.sp = '|'

  @property
  def width(self):
    return [c.cell_width for c in self.cell]

  @property
  def height(self):
    return max([c.cell_height for c in self.cell])

  @property
  def row_width(self):
    return sum(self.width) + 2

  def __len__(self):
    return len(self.cell)

  def __getitem__(self, idx):
    return (ansi.RESET).join([self.sp + cell[idx] for cell in self.cell]) + (ansi.RESET) + self.sp

  def __iter__(self):
    return iter([self[line] for line in range(self.height)])

  def __str__(self):
    return "\n".join(self)

  def splitter(self, corner="+", bar="-"):
    text = "".join([corner + (bar * self.width[idx]) for idx in range(len(self.width))]) + corner
    return text


class Cell:
  def __init__(self, text):
    self.text = text
    self.content = text.split("\n")
    self.width = max(map(len_unicode, text.split("\n")))
    self.height = len(text.split("\n"))
    self.align = -1  # left(-1), center(0), righr(+1)
    self.width_padding = 1
    self.height_padding = 0

  @property
  def cell_width(self):
    return self.width + (self.width_padding * 2)

  @property
  def cell_height(self):
    return self.height + (self.height_padding * 2)

  def __getitem__(self, idx):
    if (idx < self.height_padding) or (idx >= self.height_padding + self.height):
      return " " * self.cell_width
    idx -= self.height_padding
    text = str(self.content[idx]) + ansi.RESET
    if self.align < 0:
      text += " " * (self.width - len_unicode(text))
    elif self.align == 0:
      white_space = (self.width // 2) - (len_unicode(text) // 2)
      text = (" " * white_space) + text + (" " * white_space)
      text += " " * (self.width - len_unicode(text))
    else:
      text = " " * (self.width - len_unicode(text)) + text
    padding = " " * self.width_padding
    return padding + text + padding

  def __len__(self):
    return len(self.content)

  def __iter__(self):
    return iter([self[line] for line in range(self.cell_height)])

  def __str__(self):
    text = ""
    text += "+" + ("-" * self.cell_width) + "+\n"
    for line in self:
      text += "|" + line + (ansi.RESET) + "|\n"
    text += "+" + ("-" * self.cell_width) + "+"
    return text


class Text:
  def __init__(self, text=[], fmt=[]):
    self.text = text
    self.fmt = fmt + ["" for i in range(len(self.text) - len(fmt))]

  def __str__(self):
    return (ansi.RESET).join(map(lambda x: "".join(map(str, x)), zip(self.fmt, self.text))) + (ansi.RESET)

  def __len__(self):
    return len_unicode(str(self))

  def split(self, sp=" "):
    return str(self).split(sp)


def len_unicode(buf):
    buf = RE_ANSI.sub("", str(buf))
    return sum([1 + (unicodedata.east_asian_width(ch) in "WF") for ch in buf])

