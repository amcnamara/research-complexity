# Reproducible checks for the single-seed family

From the checkout root use Python 3.12 or later with assertions enabled, and the pinned Lean toolchain.

```sh
d=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/single-fibers
python3 -B "$d/family.py" 3 | python3 -c 'import json,sys
a=json.load(sys.stdin)
print(a["slope"],len(a["crossings"]),a["probes"])'
python3 -B "$d/verify.py"
python3 -B "$d/boundary.py"
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$d/Return.lean"
```

The [printer](family.py) is standalone. Its only argument is the nonnegative size. It writes one JSON object for a literal knot plat with consecutive caps, directions, slope, crossing cuts, signed crossing list and marked words. Each letter of a probe is a signed one-based index in `top_down_slots`. Indices of the visible bits are also one-based. At size three this prints slope $1/15$, $8173$ crossings and the six words $(4,-3),(5,-3),(6,-3),(4,-5),(4,-6),(5,-6)$.

The Python checks retrieve [the physical strand walk](../framed-period/replay.py) and [the linear replacement](../linear-diagram/linear.py) from Git at `99227fa4c09bfe7ecdf8caad4b58339b8cbc9523`. They use the checkout history and no network access. They are author tests. They do not independently review the earlier results.

## Closure and fibers

[verify.py](verify.py) fixes the first meridian at $(12)(34)$ and tries **every** top tuple of remaining double transpositions at three sizes. It propagates through every source plat crossing and checks the actual bottom caps before applying any restriction on the seed or the insertions. It walks each closed diagram for the preferred longitude. Exactly the constant tuple fails surgery at each size.

| $n$ | Tuples tried | Closed | Filled | Filled per vector at fixed meridian |
|---|---|---|---|---|
| $0$ | $225$ | $9$ | $8$ | $8$ |
| $1$ | $3375$ | $17$ | $16$ | $8$ |
| $2$ | $50625$ | $33$ | $32$ | $8$ |

For **each** survivor the tuple belongs to the $120$-element orbit of the representative of its recovered vector. Check the marks, their common normalization, products and full physical traversal through the hyperbolic replacement. At sizes zero through five also run one representative for every vector on both diagrams, including the vector of all zeros. At size three test all relabelings of each representative on all marked words. The replacement matches the pinned public implementation exactly at each tested size.

| $n$ | Vectors | Expanded crossings | Source writhe | Expanded writhe |
|---|---|---|---|---|
| $0$ | $1$ | $970$ | $10$ | $490$ |
| $1$ | $2$ | $3371$ | $11$ | $2651$ |
| $2$ | $4$ | $5772$ | $12$ | $4812$ |
| $3$ | $8$ | $8173$ | $13$ | $6973$ |
| $4$ | $16$ | $10574$ | $14$ | $9134$ |
| $5$ | $32$ | $12975$ | $15$ | $11295$ |

The full wiring, oriented tour, raw transport and preferred transport agree at corresponding endpoints. The raw multiplier on a nonconstant tuple is identity exactly for odd $n$. Using it uncorrected in the slope would reject every such tuple at those sizes.

## Local calculation and common-meridian controls

[Return.lean](Return.lean) proves the four finite representative tables and their indicated difference by kernel reduction. See [the formal scope](block.md#formal-check-of-the-finite-local-statement). Lean 4.19.0 reports no axioms for each of the five checked statements. No formal claim is made about the general topology, repeated construction or program implementation.

[boundary.py](boundary.py) tests [the obstruction and its limits](obstruction.md).

* The trefoil and the cinquefoil each have one constant restriction of stabilizer order eight. The former has four further labeled restrictions at the fixed meridian, all of stabilizer order two. The latter has eight further ones, all of stabilizer order one. The longitude is trivial throughout both tests.
* The two-copy selector and the normalized payload pass for all $30$ vectors for payload lengths zero through three using overlapping ordinary braid lanes and the full plat traversal.
* Among $225$ possible ordered pairs of inputs, $105$ have just one closing choice and $120$ have two, by trying all $3375$ triples directly through the local signed braid. The conditional chain ends with counts $(50,50,26)$. The signed physical circuit has the indicated longitude on every one of those $126$ completions and the constant control. The mixed total is $8192$.
* Both commutator identities and $5760$ numerical valuation checks pass. The latter use $u=1,5,\ldots,33$, $1\le b\le16$ and $1\le r\le40$. They test the arithmetic identities only.
