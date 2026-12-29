# Uniformity and finite controls

## A smaller upper bound from a more recent sorter

Using [Tal, ECCC TR26-331, revision 2, Theorem 1.3, p. 6 and the circuit generation argument on p. 24](https://eccc.weizmann.ac.il/report/2026/331/revision/2/download/#page=6), one can improve the example in [the construction](upper.md). This is an external preprint input. I checked the statement, including polynomial-time construction. I have not independently checked the sorting proof.

For all sufficiently large $m$, let $g(m)$ be the fourth iterated binary logarithm of $m$. In each sort there are $3m$ records of $`O(\log m)`$ bits. In the first pass put the address and the data-before-request flag at the front of each record. In the second use the request-before-data flag and serial number. Both keys are contiguous after a **fixed** reordering. The scan between sorts passes the last data bit along a chain of multiplexers. Its gate count is $O(m)$, irrespective of the input. For any fixed $`0\lt\epsilon\lt1/2`$ this gives

```math
 T(m),M=O_\epsilon\left(\frac{m\log^2 m}{g(m)^{1/2-\epsilon}}\right),\qquad
 \text{printed bits}=O_\epsilon\left(\frac{m\log^3 m}{g(m)^{1/2-\epsilon}}\right).
```

In particular the vertex width is $`o(m\log^2 m)`$. Use the finite fixed networks for small values. The width proof allows polynomial depth, so the depth of the scan is harmless here. The one forward occurrence, zero backward occurrences and three total physical reads are unchanged. This bound still exceeds $`O(m\log m)`$ in the estimate. The [projection obstruction](destinations.md) is independent of which sort is used.

## Reproducible controls

Run `python3 -B controls.py` from this directory with assertions enabled. The networks in the test are small fixed adjacent-comparator networks. No asymptotic estimate relies on the test implementation.

* All 5,898 arrays and query lists for widths one through three gave the prescribed bits in order, including lists of identical requests. Both old proposals on two bits are separately decoded from their addresses and table entries. The checks of the two compositions use the original zero test through both stages.
* In the mixed example **all eight** argument positions across both proposals name the first old bit. The edges are $`0\to1`$ and $`3\to2`$ on big-endian labels. The other two examples have $`0\to2`$ with a loop at $1$ and isolate $3$, and $`0\to1`$ with a cycle between $2$ and $3$. For each such abstract port graph the check constructs the outer subdivision, keeps an idle loop, and compares oriented labels and first bits.
* At tree depth $H=2$ and outer depth $d=4$ the test groups the links by active slot and zero predicate. For each of 18 realized pairs of types and each printed bit, it enumerates all $`2^{14}`$ states of one program tree and its markers, on **each** side. It verifies the planned extensions and both composition tests, including the idle loop. In $1,179,648$ directional trials only the planned extension on the side being varied passed. It also checks that at $`T_0(0)`$ a gate that read an unfilled leaf with enable one would see zero in place of a programmed one.
* For seven tree nodes, four used leaves and disjoint marker terminals the added charge is $6+14+28+4=52$ physical arguments. No coordinate is charged more than three times for the tree. The full count including old uses of each terminal is in [the proof](upper.md).

The test starts with the abstract reciprocal links after the core checks. It does not exhaust the invalid inner words or the old activity rows. It does not build a complete printer or establish an asymptotic bound. The depth and leaf count in the small test are for the added rows alone.
