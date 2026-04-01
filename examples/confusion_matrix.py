from just_table import *

print("(C) https://www.geeksforgeeks.org/machine-learning/confusion-matrix-machine-learning/\n")

Table([
  ['Index', 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
  ['Actual', 'Dog', 'Dog', 'Dog', 'Not\nDog', 'Dog', 'Not\nDog', 'Dog', 'Dog', 'Not\nDog', 'Not\nDog'],
  ['Predicted', 'Dog', 'Not\nDog', 'Dog', 'Not\nDog', 'Dog', 'Dog', 'Dog', 'Dog', 'Not\nDog', 'Not\nDog'],
  ['Result', 'TP', 'FN', 'TP', 'TN', 'TP', 'FP', 'TP', 'TP', 'TN', 'TN'],
], title="Dog Image Recognition Results", header=True).padding(2).print()

Table([
  ['\\', 'Dog', 'Not Dog'],
  ['Dog', Cell('True Positive\n(TP=5)', align=0), Cell('False Negative\n(FP=1)', align=0)],
  ['Not Dog', Cell('False Positive\n(FN=1)', align=0), Cell('True Negative\n(TN=3)', align=0)],
], title="Confusion Matrix").padding(3, 1).print()

Table([
  [' ', ' ', "Predicted"],
  [None, None, Table([ ["Dog", "Not Dog"] ])],
  # ['', ''],
]).print()
