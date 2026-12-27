# Two independent checks for split link trees

I worked out these bounds from the assignment before opening the linked proof. The first uses [the previously checked rank recursion](https://github.com/amcnamara/research-complexity/blob/bc46dd502386253e31b5fd769f95f5da3387b2df/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-cap/review.md#from-boundary-incidences-to-paid-gates), which I knew before the freeze. The second uses the two-address interpretation of a Bob table and a local circuit that costs at most $434$ gates per vertex.

## Count whole runs of core cycles

Use the problem's $`q=2^{32784}`$, $`\Delta\ge3`$, $`L=\Delta+1`$, $`J=1000\Delta`$ and $`A=(4L+2)q^3`$. Write $`n=\lfloor v/(10A)\rfloor`$, $m$ for the number of original links, $r$ for total deficit after fillers, $`k_0=\lfloor r/(J+1)\rfloor`$ for the number of core cycles and $`P=16v`$. The common budget reference is $`H=\lceil\log_2 P\rceil`$.

Partition the core cycles in order into runs of 32, allowing a final shorter run. Keep each run intact, regardless of chord locations. Start one group per owner. A link's two rooted trees have one joining edge per value, so the only guest crossings cost $`mq`$ edges. Merge into each owner group every run matched entirely to that owner. Give all other runs their own groups. Put each filler vertex with the run serving its first unit.

These groups have bounded size depending only on the fixed constants. Each owner has a bounded number of trees and tuples. It absorbs at most one core vertex per request. Each remaining run has at most $`32(J+3)`$ vertices and can receive at most that many fillers. Connectivity of a group plays no part in enumerating consistent internal choices or summing the equations.

Let $D$ be twice the number of crossing edges.

* An owner's requests are consecutive and can meet at most two partially covered runs. Count both in full even if they coincide. Thus the owner contribution, including the guest links, is at most $`a=2mq+128n(J+3)`$. This satisfies $`100000a\le v`$ by $`2m\le\Delta n`$ and $`100000(\Delta q+128(J+3))\le10(4L+2)q^3`$.
* Core links cost at most $`c=\Delta k_0`$ incidences. Since each noncore vertex makes at most four requests, $`r\le4(v-r)`$. Thus $`r\le4v/5`$, $`1000c\le r`$ and $`3000k_0\le r`$.
* Each isolated filler uses four consecutive positions and loses at most three requests if it straddles a run boundary. Each boundary splits at most one isolate. There are at most $`\lfloor k_0/32\rfloor`$ boundaries. For the at most four filler edges, count five crossing edges per pair including the filler edge itself.

Consequently, for $`v\ge10^6`$,

```math
D\le a+c+6\lfloor k_0/32\rfloor+40\space
\le (0.00001+0.0008+0.00005)v+40\le 0.0009v.
```

This numerical threshold applies to the incidence estimate. Existence of a valid host and absorption of the circuit constants use the sufficiently large orders in the question.

For each group, a list entry records that a boundary address string admits internal edge addresses with every tuple enabled. The group size is bounded, so fixed ORs of ANDs compute all entries at linear total cost. On nonempty lists, ask for common boundary bits in the binary affine hulls. Any Alice witness supplies them. For a Bob cover, every listed string satisfies the sum of the local equations because internal contributions cancel. So does its affine hull since every two-entry table is affine over the binary field. Crossing contributions cancel between groups, contradicting odd total charge. An empty list forces rejection.

The score is the sum of the affine dimensions, at most $D$. An empty list contributes zero to this score. The rank method uses $`B_w=\lceil(D+1)/w\rceil`$ intervals of width $w$, selected once by a binary tree with one NOT per depth. The endpoint $D$ is included. The selected start is shared throughout recursive hyperplane restrictions. The proof of the circuit cost, including the threshold tables and all signs, is in the linked earlier review. Here two different widths give the required budgets.

| Saving | Width | Count of intervals | Paid size bound |
|---|---:|---|---|
| $14$ | $1$ | $`D+1\le v/1024`$ | $`O(P^3)`$ |
| $16$ | $4$ | $`\lfloor(D+4)/4\rfloor\le v/4096`$ | $`O(P^6)`$ |

Both counts hold at $`v\ge10^6`$ by the bound above. Multiplication by $`2^{14}`$ or $`2^{16}`$ gives at most $P$. Taking ceiling logarithms therefore works even at powers of two. Each size bound is eventually at most $`P^8`$ with the given fixed constants. No change to any graph, matching or charge is needed.

## A local map into the promise

Now take any connected simple four-regular graph, with odd total charge. At each vertex independently let $Z$ be the input set of enabled binary four-tuples. For each nonzero four-bit mask $m$ and bit $b$ compute

```math
T_{m,b}=\bigvee_{x:\ m\cdot x=b} [x\in Z],\qquad\space
[y\in Z^+]=\bigwedge_{m\ne0}T_{m,m\cdot y}.
```

The mask products here are constants in the wiring. Each of the 30 first-stage disjunctions uses seven binary ORs. Each of the 16 output conjunctions costs fourteen binary ANDs. Reusing the first results gives $`30\cdot7+16\cdot14=434`$ physical gates with no NOT. An empty row stays empty.

**A Bob cover remains a cover.** The local equation in the address bits is affine. If its linear part is nonzero, the corresponding test guarantees that a new point has the same value as an old point. A constant equation on a nonempty row holds on the whole space. Empty rows impose no condition.

**Without a Bob cover the new word contains a coherent assignment.** Index coordinates by all enabled pairs $`i=(v,x)`$, one variable length block per vertex. The shared Bob tables yield a subspace $U$ of attainable left-hand sides on these coordinates. Let $h$ be the charge vector repeated by block. No cover means $`h\notin U`$. Extend a basis of $U$ by $h$ and take a linear functional $f$ vanishing on $U$ with $`f(h)=1`$.

Let $`b_v`$ be the indicator vector of block $v$. Changing both entries of an edge table by one puts $`b_v+b_w`$ in $U$ for adjacent vertices. Thus all $`f(b_v)`$ agree by connectivity. They cannot all vanish since $h$ is a linear combination of the indicators. They are all one. This rules out empty rows in the no-cover case.

Let $`z_{v,j}`$ be the vector of addresses at port $j$ supported on block $v$. Toggling just entry one of an edge table gives the sum of the corresponding address vectors at its two ends. Thus $`f(z_{v,j})`$ defines one common bit per edge. Write $y$ for the resulting tuple at $v$. If mask $m$ missed the value $`m\cdot y`$ on every enabled tuple at $v$, the binary field would give

```math
\sum_j m_j z_{v,j}+(m\cdot y)b_v=b_v .
```

Applying $f$ gives zero on the left and one on the right. So the coherent tuple belongs to $`Z^+`$ everywhere.

The original promises are disjoint by summing the vertex equations on a coherent assignment. Hence the function $F$ rejecting exactly the downward Bob closure is a separator. Conversely, feeding the local outputs to **any** separator computes $F$ everywhere. This argument never specifies its answers in the gap, and never assumes it monotone. For every nonnegative integer $k$, including zero,

```math
C_k\le S_k(F)\le C_k+434v\le C_k+1185v .
```

The stronger count is a sufficient construction, with no optimality assertion. Connectivity has a precise role. In a disjoint union of two copies of the complete graph on five vertices, charge one vertex of the first, enable only the all-zero tuple throughout that component and leave one row of the second empty. There is no Bob cover, but the local completion cannot create an Alice witness in the empty row.

## Replay and limitations

Run with Python 3.10 or later and the repository's Lean 4.19.0 with the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split
python3 -B "$d/verify.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Split.lean")
```

[The finite control](verify.py) compares the 434-gate row map with odd subset sums on every one of 65,536 masks. Output sizes zero, one, two, four, eight and sixteen occur respectively 1, 16, 120, 700, 4,470 and 60,229 times. The four units and their sum generate the origin by an odd sum of five, with no triple doing so. Pinning all other vertices to zero makes this a gap input. Over 7,680 tests on the complete graph on five vertices across all odd charges, exact consistency checks and exhaustive common assignments agreed after the map. Of the 3,401 original inconsistent systems, 2,168 had no original Alice witness. The arithmetic controls include 280 cases with the actual alphabet near powers of two and 109,850 toy boundary layouts.

[Split.lean](Split.lean) verifies `cut` and `rounds` from the counting inequalities, `common` for block flags, `hit` and `project` for the functional construction including its existence, `preserve` for an affine equation and `transfer` for an arbitrary separator. The axiom reports at trust zero use `propext` and `Quot.sound` for `cut`, none for `transfer` and additionally `Classical.choice` for the others. The instantiated graph, the subspace of table responses and its generators, the interval circuit and the physical gate counts are hand arguments. No finite check establishes an asymptotic size cap.
