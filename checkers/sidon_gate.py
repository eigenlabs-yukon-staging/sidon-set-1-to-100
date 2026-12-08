"""Organizer-owned gate for Sidon Set 100.

Reads {"elements": [...]} from stdin and prints one JSON object. It passes only
when the elements are distinct integers in strictly increasing order, each from
1 to 100, and all pairwise sums a + b (a <= b, a equal to b allowed) are
different. On a pass it reports set_size, the number of elements. Pure arithmetic.
"""
import json
import sys

LOW, HIGH = 1, 100


def judge(elements):
    if not isinstance(elements, list) or not elements:
        return False, "need a non-empty list of elements"
    if any(type(x) is not int for x in elements):
        return False, "every element must be an integer"
    if any(b <= a for a, b in zip(elements, elements[1:])):
        return False, "elements must be strictly increasing"
    if elements[0] < LOW or elements[-1] > HIGH:
        return False, "elements must be between 1 and 100"
    seen = {}
    n = len(elements)
    for i in range(n):
        for j in range(i, n):
            s = elements[i] + elements[j]
            if s in seen:
                a, b = seen[s]
                return False, "sum %d repeats: %d+%d and %d+%d" % (
                    s, elements[a], elements[b], elements[i], elements[j])
            seen[s] = (i, j)
    return True, "all pairwise sums are distinct"


inputs = json.load(sys.stdin)
elements = inputs.get("elements")
passed, message = judge(elements)
print(json.dumps({
    "passed": passed,
    "set_size": len(elements) if passed else 0,
    "message": message[:128],
}, ensure_ascii=True))
