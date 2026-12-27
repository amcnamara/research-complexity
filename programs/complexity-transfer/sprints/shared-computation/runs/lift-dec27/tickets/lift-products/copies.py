"""Finite local checks for transporting a product defect through the copies."""
from itertools import product

# In the order in WIDTH. A positive index means a positive literal.
clauses = [(-1, 2, -3), (3, 4, -5), (4, 5, -6), (5, 6, -7),
           (5, 6, 7), (3, -4, -7), (3, -4, 7)]
port_counts = [1 << sum(i > 0 for i in clause) for clause in clauses]
assert sum(port_counts) == 28
for a in product((0, 1), repeat=7):
    passed = [any(a[abs(i)-1] == (i > 0) for i in clause) for clause in clauses]
    assert not all(passed) or (a[0] <= a[1] and a[2])
    if min(a[2:]) == 1 and a[0] == a[1]:
        assert all(passed)
print('arc assignments', 2**7, 'ports', port_counts, 'local bound', 14+12*28)

# Copy 0 is the representative. Only the chosen differing copy is needed.
mismatches = 0
for word in product((0, 1), repeat=4):
    for j in range(1, 4):
        if word[j] == word[0]:
            continue
        mismatches += 1
        left, right = (0, j) if word[0] else (j, 4)
        assert 1 <= right-left <= 3
        assert word[left] == 1 and word[right % 4] == 0
        assert any(word[p] > word[(p+1) % 4] for p in range(left, right))
print('directed copy differences', mismatches)
assert mismatches == 24
