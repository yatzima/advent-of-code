def load_data(filename: str = 'input.txt') -> str:
    with open(filename, 'r') as f:
        data = f.read()
    return data
    

def write_data(solution1: int, solution2: int) -> None:
    with open('output.txt', 'w') as f:
        f.write(str(solution1))
        f.write('\n')
        f.write(str(solution2))

def find_floor_number(instructions: str) -> int:
    current_floor = 0
    for instruction in instructions:
        match instruction:
            case "(":
                current_floor += 1
            case ")":
                current_floor -= 1
    return current_floor

def find_position_basement(instructions: str) -> int:
    current_floor = 0
    position = 0
    for instruction in instructions:
        match instruction:
            case "(":
                current_floor += 1
            case ")":
                current_floor -= 1
        position += 1
        if current_floor == -1: break
    return position

def main():
    instructions = load_data()
    s1 = find_floor_number(instructions)
    s2 = find_position_basement(instructions)
    write_data(s1, s2)


if __name__ == '__main__':
    main()
