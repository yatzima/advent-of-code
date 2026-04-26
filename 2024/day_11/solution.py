import collections


def load_data(filename: str ='input.txt'):
    with open(filename, 'r') as f:
        data = f.read().splitlines()[0].split(' ')
        data = [int(stone) for stone in data]
    return data
    

def write_data(solution1, solution2):
    with open('output.txt', 'w') as f:
        f.write(str(solution1))
        f.write('\n')
        f.write(str(solution2))


def apply_rules(stones: list) -> list:
    """ The naive way."""
    result = []
    for stone in stones:
        if stone == 0:
            result.append(1)
        elif len(str(stone)) % 2 == 0:
            stone = str(stone)
            half = int(len(stone)/2)
            split_1 = stone[:half]
            split_2 = stone[half:]
            result.append(int(split_1))
            result.append(int(split_2))
        else:
            result.append(stone*2024)
    return result


def blink_for_stones(stone: int, lookup: dict) -> dict:
    if stone in lookup:
        return lookup[stone]
    if stone == 0:
        lookup[stone] = [1]
    elif len(str(stone)) % 2 == 0:
        # Split in half
        num = str(stone)
        half = int(len(num) / 2)
        stone1, stone2 = num[:half], num[half:]
        lookup[int(num)] = [int(stone1), int(stone2)]
    else:
        lookup[stone] = [stone*2024]
    return lookup[stone]


def solution1(stones: list) -> int:
    for _ in range(25):
        stones = apply_rules(stones)
    return len(stones)


def solution2(stones: list, n: int = 75) -> int:
    """ Iteratively calculates the total number of end nodes after 'n' iterations.
    """
    # Initialize the count for iteration 0
    current_counts = collections.defaultdict(int)
    for num in stones:
        current_counts[num] += 1
    
    lookup = {}
    
    #print(current_counts)
    for _ in range(n):
        next_counts = collections.defaultdict(int)
        for num, count in current_counts.items():
            children = blink_for_stones(num, lookup)
            for child in children:
                next_counts[child] += count
        current_counts = next_counts  # Move to the next iteration
        print(current_counts)
    
    # Sum all counts in the final iteration
    total = sum(current_counts.values())
    return total 


def main():
    stones = load_data('sample_input.txt')
    #stones = load_data()
    #s1 = solution1(stones, lookup)
    #print(s1)
    #print(blink_for_stones(stones[0], lookup))

    s2 = solution2(stones, 5)
    print(s2)
    #write_data(s1, s2)


if __name__ == '__main__':
    main()
