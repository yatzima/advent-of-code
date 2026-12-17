import pytest
from solution import find_floor_number, find_position_basement

cases_1 = [
  ['(())', 0],
  ['()()', 0],
  ['(((', 3],
  ['(()(()(', 3],
  ['))(((((', 3],
  ['())', -1],
  ['))(', -1],
  [')))', -3],
  [')())())', -3]
]

cases_2 = [
  [')', 1],
  ['()())', 5]
]

class TestSolution1:
  @pytest.mark.parametrize("input, expected", cases_1)
  def test_find_floor_number(self, input, expected):
      answer = find_floor_number(input)
      assert answer == expected

class TestSolution2:
  @pytest.mark.parametrize("input, expected", cases_2)
  def test_find_position_basement(self, input, expected):
      answer = find_position_basement(input)
      assert answer == expected

