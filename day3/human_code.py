MAP = []

with open("input.txt") as f:
    for line in f.readlines():
        row = [x == "#" for x in line.strip()]
        MAP.append(row)


def map_to_dict(map_: list[list[int]]) -> dict[tuple[int, int], int]:
    map_dict = {}

    for row_idx in range(len(map_)):
        for col_idx in range(len(row)):
            map_dict[(row_idx, col_idx)] = map_[row_idx][col_idx]

    return map_dict


def calculate_no_of_squares(map_: list[list[int]]) -> int:
    map_dict = map_to_dict(map_)

    counter = 0

    for k in map_dict:
        x1, y1 = k

        left_top_corner = (x1, y1)

        if map_dict[left_top_corner]:
            for y2 in range(y1 + 1, len(map_)):
                right_top_corner = (x1, y2)

                if not map_dict[right_top_corner]:
                    continue

                square_side_size = y2 - y1

                x2 = x1 + square_side_size

                right_bottom_corner = (x2, y1)
                left_bottom_corner = (x2, y2)

                try:
                    if map_dict[right_bottom_corner] and map_dict[left_bottom_corner]:
                        counter += 1
                except KeyError:
                    pass

    return counter


def calculate_no_of_rotated_squares(map_: list[list[int]]) -> int:
    map_dict = map_to_dict(map_)

    counter = 0

    for k in map_dict:
        x1, y1 = k

        left_top_corner = (x1, y1)

        if map_dict[left_top_corner]:
            for x2 in range(x1 + 1, len(map_)):
                for y2 in range(y1 + 1, len(map_)):
                    right_top_corner = (x2, y2)

                    if right_top_corner not in map_dict or not map_dict[right_top_corner]:
                        continue

                    square_side_vector = (x2 - x1, y2 - y1)

                    right_bottom_corner = (
                        x1 + square_side_vector[1],
                        y1 - square_side_vector[0],
                    )

                    left_bottom_corner = (
                        right_bottom_corner[0] + square_side_vector[0],
                        right_bottom_corner[1] + square_side_vector[1],
                    )

                    try:
                        if map_dict[right_bottom_corner] and map_dict[left_bottom_corner]:
                            counter += 1
                    except KeyError:
                        continue

    return counter


if __name__ == "__main__":
    # Task 1
    print(calculate_no_of_squares(MAP))

    # Task 2
    print(calculate_no_of_squares(MAP) + calculate_no_of_rotated_squares(MAP))
