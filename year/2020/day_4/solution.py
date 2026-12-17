import re

# def load_data(filename: str = 'sample_input.txt') -> list:
def load_data(filename: str = 'input.txt') -> list:
    with open(filename, 'r') as f:
        data = f.read().split("\n\n")
        data = [re.split(r'[\n, " "]', d) for d in data]
    return data
    

def write_data(solution1: int, solution2: int) -> None:
    with open('output.txt', 'w') as f:
        f.write(str(solution1))
        f.write('\n')
        f.write(str(solution2))


def main():
    expected_fields_1 = {"byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid", "cid"}
    expected_fields_2 = {"byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid"}
    passports = load_data()

    valid_passports = list()
    for passport in passports:
        temp_dict = dict()

        for field in passport:
            if field == "":
                continue
            field_parsed = field.split(":")
            key = field_parsed[0]
            value = field_parsed[1]
            temp_dict[key] = value

        set_of_fields = temp_dict.keys()

        if set_of_fields == expected_fields_1:
            # print("All eight fields are present!\n")
            valid_passports.append(temp_dict)
        elif set_of_fields == expected_fields_2:
            # print("Only cid missing!\n")
            valid_passports.append(temp_dict)
        else:
            diff_set = expected_fields_1.difference(temp_dict)
            if len(diff_set) == 1:
                print(temp_dict)
                print("These fields are missing!")
                print(diff_set)
                print("\n")


    print(len(valid_passports))
    #write_data(s1, s2)


if __name__ == '__main__':
    main()
