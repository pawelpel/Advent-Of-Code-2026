from collections import Counter
from functools import reduce
from operator import mul

MOST_COMMON_TO_COUNT = 3

data = []

with open("input.txt") as f:
    for line in f:
        data.append(int(line.strip()))


# First task:

most_common_3 = Counter(data).most_common(MOST_COMMON_TO_COUNT)

mc_result = reduce(mul, (mc[0] for mc in most_common_3))

print(f"Most common {MOST_COMMON_TO_COUNT} multiplied: {mc_result}")  # 261880080


# Second task:

LEAST_COMMON_TO_COUNT = 3


class CounterUpdated(Counter):
    def least_common(self, n=None):
        """List the n least common elements and their counts from the least
        common to the most.  If n is None, then list all element counts.

        >>> Counter('abracadabra').least_common(3)
        [('d', 1), ('b', 2), ('r', 2)]

        """
        from operator import itemgetter as _itemgetter

        # Emulate Bag.sortedByCount from Smalltalk
        if n is None:
            return sorted(self.items(), key=_itemgetter(1), reverse=False)

        # Lazy import to speedup Python startup time
        import heapq

        return heapq.nsmallest(n, self.items(), key=_itemgetter(1))


least_common_3 = CounterUpdated(data).least_common(LEAST_COMMON_TO_COUNT)
lc_results = reduce(mul, (lc[0] for lc in least_common_3))

print(f"Least common {LEAST_COMMON_TO_COUNT} multiplied: {lc_results}")  # 80366627
