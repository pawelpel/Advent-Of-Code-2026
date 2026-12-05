import re


def has_collision(candidate_pattern: str, remaining_pattern: str) -> bool:
    candidate_pattern = list(candidate_pattern)
    pattern_length = len(candidate_pattern)

    for chunk_start in range(0, len(remaining_pattern), pattern_length):
        remaining_chunk = remaining_pattern[chunk_start : chunk_start + pattern_length]

        for pattern_index, (pattern_char, chunk_char) in enumerate(
            zip(candidate_pattern, remaining_chunk, strict=False)
        ):
            if pattern_char != chunk_char and chunk_char != "." and pattern_char != ".":
                return True

            if pattern_char == "." and chunk_char != ".":
                candidate_pattern[pattern_index] = chunk_char

    return False


def fewest_no_of_instructions(barcode: str) -> int:
    stripped_barcode = barcode.strip("?")
    if not stripped_barcode:
        return 1

    candidate_pattern = r""
    for barcode_char in stripped_barcode:
        candidate_pattern += barcode_char if barcode_char != "?" else "."

        remaining_barcode = re.sub(f"^({candidate_pattern})", "", stripped_barcode, count=1)
        remaining_pattern = remaining_barcode.replace("?", ".")

        collision_found = has_collision(candidate_pattern, remaining_pattern)

        if collision_found is False:
            return len(candidate_pattern)

    return 0


TEST_CASES = [
    ("rgbrgbrgbr", 3),
    ("rrgrr", 3),
    ("?rv", 2),
    ("o??v???y", 5),
    ("??bg?v??", 4),
    ("??b?????", 1),
    ("???", 1),
]

for test_barcode, expected_instructions in TEST_CASES:
    assert fewest_no_of_instructions(test_barcode) == expected_instructions


total_instructions = 0

with open("input.txt") as input_file:
    for barcode_line in input_file:
        total_instructions += fewest_no_of_instructions(barcode_line.strip())

    # TASK 1
    print(total_instructions)

with open("input.txt") as input_file:
    # TASK 2
    combined_barcode = input_file.read().replace("\n", "")
    print(fewest_no_of_instructions(combined_barcode))
