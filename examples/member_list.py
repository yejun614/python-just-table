from just_table import *

table = [
  ["번호", "이름",  "나이", "성별"],
  [1, "한강", 55, "F"],
  [2, "허준이", 42, "M"],
  [4, "Alan Mathison Turing", 41,"M"],
  [5, "Sir Tim Berners-Lee", 70, "M"],
  [6, "東野 圭吾(ひがしの けいご)", 68, "M"],
]

t = Table(table, title="회원 목록", header=True)
print(t)

