import pytest
from solution import has_required_fields, has_valid_values, load_data

passports = load_data(filename="sample_input.txt")
expected = [True, False, True, False]

invalid_passports_2 = load_data(filename="sample_input_2_invalid.txt")
valid_passports_2 = load_data(filename="sample_input_2_valid.txt")


class TestSolution1:
    @pytest.mark.parametrize("passport, expected", list(zip(passports, expected)))
    def test_has_required_fiels(self, passport, expected):
        assert has_required_fields(passport) == expected


class TestSolution2:
    @pytest.mark.parametrize("passport", invalid_passports_2)
    def test_is_invalid_passports(self, passport):
        assert has_valid_values(passport) == False

    @pytest.mark.parametrize("passport", valid_passports_2)
    def test_is_valid_passports(self, passport):
        assert has_valid_values(passport) == True
