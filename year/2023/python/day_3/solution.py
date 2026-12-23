import re


def load_data(filename: str = "input.txt") -> list:
    with open(filename, "r") as f:
        data = f.read().splitlines()
    return data


def write_data(solution1: int, solution2: int) -> None:
    with open("output.txt", "w") as f:
        f.write(str(solution1))
        f.write("\n")
        f.write(str(solution2))


def create_lookup(engine_schematic: list[str]) -> tuple[list, list, list]:
    lookup = []
    symbols = []
    gears = []
    # pattern = r"[\d]+|[\.]|[\W]"
    for row, line in enumerate(engine_schematic):
        temp_row = []
        # splitted_line = re.findall(pattern, line)
        for col, elm in enumerate(line):
            if elm == ".":
                temp_row.append(None)
            elif elm.isdigit():
                temp_row.append(int(elm))
            else:
                temp_row.append(str(elm))
                symbols.append([row, col])
                if elm == "*":
                    gears.append([row, col])
        lookup.append(temp_row)
    return lookup, symbols, gears


def get_whole_number(
    lookup: list, seen_values: set, curr_row: int, curr_col: int
) -> tuple[int, set]:
    width = len(lookup[0])
    whole_number = []
    for i in range(0, curr_col + 1):
        if not isinstance(lookup[curr_row][curr_col - i], int):
            break
        if not (curr_row, curr_col - i) in seen_values:
            whole_number.append(str(lookup[curr_row][curr_col - i]))
            seen_values.add((curr_row, curr_col - i))

    # Reverse the list
    whole_number.reverse()

    for i in range(0, width - curr_col):
        if not isinstance(lookup[curr_row][curr_col + i], int):
            break
        if not (curr_row, curr_col + i) in seen_values:
            whole_number.append(str(lookup[curr_row][curr_col + i]))
            seen_values.add((curr_row, curr_col + i))
    if not whole_number:
        return 0, seen_values
    whole_number = "".join(whole_number)
    whole_number = int(whole_number)
    return whole_number, seen_values


def get_adjacent_numbers(
    symbol: list, lookup: list, seen_values: set
) -> tuple[list[int], set]:
    symbol_row = symbol[0]
    symbol_col = symbol[1]
    adjacent_numbers = []
    for i in range(-1, 2):
        curr_row = symbol_row + i
        for j in range(-1, 2):
            curr_col = symbol_col + j
            if i == 0 and j == 0:
                continue
            if (
                curr_row >= 0
                and curr_row < len(lookup)
                and curr_col >= 0
                and curr_col < len(lookup[0])
            ):
                value = lookup[curr_row][curr_col]
                if value is not None:
                    if isinstance(value, int):
                        whole_number, seen_values = get_whole_number(
                            lookup, seen_values, curr_row, curr_col
                        )
                        if whole_number != 0:
                            adjacent_numbers.append(whole_number)

    return adjacent_numbers, seen_values


def get_part_numbers(lookup, symbols) -> list[int]:
    adjacent_numbers = []
    seen_values = set()
    for symbol in symbols:
        new_numbers, seen_values = get_adjacent_numbers(symbol, lookup, seen_values)
        adjacent_numbers.extend(new_numbers)
    return adjacent_numbers


def get_gear_ratios(lookup, gears) -> list[int]:
    seen_values = set()
    gear_ratios = []
    for gear in gears:
        new_numbers, seen_values = get_adjacent_numbers(gear, lookup, seen_values)
        if len(new_numbers) == 2:
            new_gear_ratio = new_numbers[0] * new_numbers[1]
            gear_ratios.extend([new_gear_ratio])
    return gear_ratios


def main():
    engine_schematic = load_data("input.txt")
    lookup, symbols, gears = create_lookup(engine_schematic)
    part_numbers = get_part_numbers(lookup, symbols)
    gear_ratios = get_gear_ratios(lookup, gears)
    s1 = sum(part_numbers)
    s2 = sum(gear_ratios)
    write_data(s1, s2)


if __name__ == "__main__":
    main()
