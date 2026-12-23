import pytest
from solution import get_gear_ratios, load_data, get_part_numbers, create_lookup


@pytest.fixture
def engine_schematic():
    return load_data(filename="sample_input.txt")


class TestSolution1:
    def test_sum_of_part_numbers(self, engine_schematic):
        lookup, symbols, _ = create_lookup(engine_schematic)
        part_numbers = get_part_numbers(lookup, symbols)
        assert sum(part_numbers) == 4361


class TestSolution2:
    def test_prod_of_gear_ratios(self, engine_schematic):
        lookup, _, gears = create_lookup(engine_schematic)
        gear_ratios = get_gear_ratios(lookup, gears)
        assert sum(gear_ratios) == 467835
