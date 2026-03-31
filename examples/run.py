from just_table import *

# c = Cell(Text(["잘됩\n", "니당!!!!!!!!!\n", "우와앙"], ["", ansi.OKBLUE, ansi.UNDERLINE]))
# c.align = 0
# print(c)
# 
# 
# r = Row(["한국어", "입력도", c])
# print(r.splitter())
# print(r)
# print(r.splitter())


table = [
  ["C1", "C2", "C3"],
  ["한국어", "입력도", "잘됩\n니당!"],
  [3.14, 123, -123]
]
t = Table(table, title="타이틀")
print(t)
