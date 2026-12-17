import pytest
# from solution import function

cases = [
  ['sample input 0', '', 0],
]

class TestSolution:
  @pytest.mark.parametrize("description, input, expected", cases_1)
  def test_solution(self, description, input, expected):
      # answer = function(input)
      assert answer == expected

