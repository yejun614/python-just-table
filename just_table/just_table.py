import re
import unicodedata
from abc import ABC, abstractmethod


RE_ANSI = re.compile(f"(\\033\[\d+m)")



class ansi:
    RESET = "\033[0m"
    HEADER = "\033[95m"
    BLUE = "\033[94m"
    CYAN = "\033[96m"
    GREEN = "\033[92m"
    WARNING = "\033[93m"
    FAIL = "\033[91m"
    ENDC = "\033[0m"
    BOLD = "\033[1m"
    UNDERLINE = "\033[4m"
    ITALIC = "\033[3m"


class Table:
  def __init__(self, row=[], title=None, header=False):
    self.title = title
    self.header = header
    self.set_data(row)

  def set_data(self, row):
    for r in row:
      for idx, c in enumerate(r):
        if type(c) in [int, float]:
          r[idx] = Text([str(c)], [ansi.ITALIC + ansi.BLUE])


    if self.header:
      for idx, c in enumerate(row[0]):
        row[0][idx] = Cell(Text([str(c)], [ansi.BOLD]))
        row[0][idx].align = 0
  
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

  def padding(self, w, h=0):
    for row in self.row:
      for cell in row.cell:
        cell.width_padding = w
        cell.height_padding = h
    return self

  def __str__(self):
    if (not self.row) or len(self.row) == 0:
      return ""
    text = ansi.RESET

    if self.title:
      text += "\n"
      title = Cell(Text(
        list(map(lambda x: x + "\n", self.title.split("\n"))),
        [ansi.UNDERLINE for i in range(self.title.count("\n") + 1)],
      ))
      title.text.text[-1] = title.text.text[-1][:-1]  # remove "\n" for last line

      if len(self.row) > 0:
        title.width = self.row[0].row_width
      title.height -= 1
      title.align = 0
      title.width_padding = 0

      for line in title:
        text += line + "\n"
        text += ansi.RESET

    for idx, row in enumerate(self.row):
      if self.header and idx < 2:
        text += row.splitter(corner="+", bar="=") + "\n"
      else:
        text += row.splitter() + "\n"
      text += str(row) + "\n"

    if self.header:
      text += self.row[0].splitter(corner="+", bar="=")
    else:
      text += self.row[0].splitter()

    return text

  def split(self, sp):
    return str(self).split(sp)

  def print(self):
    print(str(self))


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
    return sum(self.width) + len(self) + 1

  def __len__(self):
    return len(self.cell)

  def __getitem__(self, idx):
    return (ansi.RESET).join([self.sp + cell[idx] for cell in self.cell]) + (ansi.RESET) + self.sp

  def __iter__(self):
    return iter([self[line] for line in range(self.height)])

  def __str__(self):
    return "\n".join(self)

  def splitter(self, corner="+", bar="-"):
    # text = "".join([corner + (bar * self.width[idx]) for idx in range(len(self.width))]) + corner


    text = ""

    for cell in self.cell:
      if cell.text == None:
        text += "|" + (" " * cell.cell_width)
      else:
        text += "+" + ("-" * cell.cell_width)
    text += "+"
    
    return text


class Cell:
  def __init__(self, text, align=-1, width_padding=1, height_padding=0):
    self.set_text(text)
    self.align = align  # left(-1), center(0), righr(+1)
    self.width_padding = width_padding
    self.height_padding = height_padding

  def set_text(self, text):
    self.text = None
    self.content = []
    self.width = 0
    self.height = 0
  
    if text:
      self.text = text
      self.content = text.split("\n")
      self.width = max(map(len_unicode, text.split("\n")))
      self.height = len(text.split("\n"))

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
      if self.width % 2 == 0:
        white_space -= 1
      text = (" " * white_space) + text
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

