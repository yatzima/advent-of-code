import re


def load_data(filename: str = "input.txt") -> list:
    with open(filename, "r") as f:
        data = f.read().split("\n\n")
        data = [re.split(r'[\n, " "]', d) for d in data]
    return data


def write_data(solution1: int, solution2: int) -> None:
    with open("output.txt", "w") as f:
        f.write(str(solution1))
        f.write("\n")
        f.write(str(solution2))


def has_required_fields(passport: str):
    expected_fields_1 = {"byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid", "cid"}
    expected_fields_2 = {"byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid"}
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
        return True
    elif set_of_fields == expected_fields_2:
        # print("Only cid missing!\n")
        return True
    else:
        # diff_set = expected_fields_1.difference(temp_dict)
        # if len(diff_set) == 1:
        #     print(temp_dict)
        #     print("These fields are missing!")
        #     print(diff_set)
        #     print("\n")
        return False


def is_valid_value(key: str, value: str) -> bool:
    match key:
        case "byr":
            if len(value) != 4 or int(value) > 2002 or int(value) < 1920:
                # print("Wrong byr")
                return False
        case "iyr":
            if len(value) != 4 or int(value) > 2020 or int(value) < 2010:
                # print("Wrong iyr")
                return False
        case "eyr":
            if len(value) != 4 or int(value) > 2030 or int(value) < 2020:
                # print("Wrong eyr")
                return False
        case "hgt":
            if not value.endswith(("in", "cm")):
                # print("Wrong hgt")
                return False
            height = int(value[:-2])
            if value.endswith("cm"):
                if height < 150 or height > 193:
                    # print("Wrong hgt")
                    return False
            elif value.endswith("in"):
                if height < 59 or height > 76:
                    # print("Wrong hgt")
                    return False
            else:
                return False
        case "hcl":
            pattern = r"^#[0-9,a-f]{6}"
            result = re.fullmatch(pattern, value)
            if not result:
                # print("Wrong hcl")
                return False
        case "ecl":
            valid_eye_color = ["amb", "blu", "brn", "gry", "grn", "hzl", "oth"]
            if not value in valid_eye_color:
                # print("Wrong ecl")
                return False
        case "pid":
            pattern = r"\d{9}"
            result = re.fullmatch(pattern, value)
            if not result:
                # print("Wrong pid")
                return False
        case "cid":
            return True
    return True


def has_valid_values(passport: str) -> bool:
    for field in passport:
        if field == "":
            continue
        field_parsed = field.split(":")
        key = field_parsed[0]
        value = field_parsed[1]
        if not is_valid_value(key, value):
            return False
    return True


def main():
    passports = load_data()
    s1 = 0
    s2 = 0
    for passport in passports:
        if has_required_fields(passport):
            s1 += 1
            if has_valid_values(passport):
                s2 += 1
    write_data(s1, s2)


if __name__ == "__main__":
    main()
