from collections import Counter
from functools import reduce
from operator import concat

WAYPOINTS_CYCLE = "roygbv"

with open("input.txt") as f:
    program = f.readline()


# Task 1:


def calculate_distance(program: str):
    distance = 0
    current_position = "r"
    for p in program:
        if p == current_position:
            distance += len(WAYPOINTS_CYCLE)
        else:
            cp_idx = WAYPOINTS_CYCLE.index(current_position)
            next_idx = WAYPOINTS_CYCLE.index(p)

            if next_idx < cp_idx:
                distance += next_idx - cp_idx + len(WAYPOINTS_CYCLE)
            else:
                distance += next_idx - cp_idx

        current_position = p

    return distance


print(calculate_distance(program))  # 3228


# Task 2:
sort_order = "oygbvr"[::-1]

rearranged_program = str(
    reduce(
        concat,
        (
            letter * counter
            for letter, counter in sorted(
                Counter(program).most_common(), key=lambda x: sort_order.index(x[0])
            )
        ),
    )
)

print(calculate_distance(rearranged_program))  # 5443
