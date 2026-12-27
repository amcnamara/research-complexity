# Recovering the same letter in two traversals

**SYNTH for SYMMETRY · candidate lemma.** Take a finite automaton over events $`F(c),R(c)`$ with $c$ in a fixed finite alphabet. Use individual transitions as letters, retaining source, side, symbol and target. Index repeated transitions separately if needed. Write $q$ for the number of letters and put

```math
b=\min\{j\ge1:2^j\ge q\},\qquad K=7+3b.
```

For each positive carrier with a prescribed first order and its genuine successor there is **one** satisfying second order per accepting transition sequence beginning on side $F$ with identical front and rear symbol projections and with exactly $`N/K`$ events, where $N$ is the carrier size. Nonmultiples admit none. The same ordinary two-variable sentence works for every size. Its only nonlogical symbols are the strict comparisons $`\lt_1,\lt_2`$ and their directed immediate successors $`S_1,S_2`$. Orders and successors are semantic promises. The two orders need not be distinct. For $q=0$ use a contradiction.

The matching idea is [Manuel's thesis, Theorem 5.4.6(a), clause (3a)](https://devmanuel.github.io/papers/thesis.pdf#page=79). The [earlier three-name stream construction](https://github.com/amcnamara/research-complexity/blob/9aca64aad798f00c6979001f80c2654646ea3a82/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-text/streams.md) used a bounded gap between consecutive appearances of one side. Here each side is sorted by comparisons, so there is no such bound. The main issue is making the transition visible in both traversals and excluding a second assembly of its auxiliary points.

## One unary test at one physical point

Use $`X_i^j P`$ at a point to test $P$ after $j$ successive steps on path $i$, false on a missing step. Negative exponents use the converse. For one forward step with free name $x$ write $`\exists y\,(S_i(x,y)\land P(y))`$. The next step rebinds $x$ inside the second conjunct only. Zero steps keep the point. All walks below end in **unary** tests. There is no binary power with two free endpoints. For instance $`X_i^j\neg P`$ requires a destination while $`\neg X_i^j P`$ need not.

In the first order use blocks of $K$ points with offsets from zero. Define

```math
D(x)=\exists y\,(S_1(x,y)\land S_2(y,x)),\qquad
A(x)=(X_1^2 D)(x)\land (X_1^4 D)(x).
```

For letter index $`0\le a\lt q`$ prescribe the exact set of marked offsets

```math
B_a=\{2,4\}\cup
 \{7+3j:0\le j\lt b,\ \text{bit }j\text{ of }a\text{ is one}\}.
```

The test $`C_a`$ requires $A$ and, for **every** $`0\le j\lt K`$, requires $`X_1^j D`$ if $`j\in B_a`$, otherwise $`X_1^j\neg D`$. These disjoint codes include the last point. For side $s$ let

```math
U_s=\bigvee_{0\le j\lt K}X_1^{-j}
      \left(\bigvee_{a\text{ on side }s} C_a\right).
```

These are all macros. When a pair test uses $`U_s(x)\land U_s(y)`$, the first copy may shadow $y$ and the second may shadow $x$. Neither rebinds the other copy's argument. In particular a step in order two to a start can read that very point's entire code in the first order.

## The sentence

Impose the following universal conditions by finite conjunctions. Firstness means lack of a predecessor. Existence of a point $K$ steps later means $`X_i^K\top`$.

1. The first point of order one is first in order two and has a code for an initial transition on side $F$.
2. Every $A$ has a code. From it require $`X_i^j\neg A`$ for both $i$ and every $`1\le j\lt K`$. In order one, $K$ steps later require a code whose source is the current target, or else require no such point and a final current target.
3. At each start of side $s$, require $`X_2^j U_s`$ for $`0\le j\lt K`$. From a front start require $K$ steps later in order two a rear code with the **same symbol**. From a rear start require a front code there or no such point. There is no test of symbol equality from rear to next front.
4. For all $x,y$ on the same side, as determined by the unary tests $`U_s`$, impose

```math
x\lt_1 y\quad\Longrightarrow\quad
  \big(y\lt_2 x\ \longleftrightarrow\ S_1(x,y)\land D(x)\big).
```

## Decoding and uniqueness

Starting at rank zero in order one, clauses 1 and 2 force a full block and then either the end or another start. There are no interior starts. Thus the blocks partition the whole carrier, the side tests partition it too, and the transition sequence accepts. In order two the same induction using clauses 1–3 gives all and only the very same starts, full blocks, and alternating sides beginning with front and ending with rear. Its side sequence on **all points** is therefore fixed by its size.

Within each side, clause 4 prescribes the order of **every pair of points**. Start with that side's list in order one. Swap the two offsets $`j,j+1`$ at each marked $j$ in every block. They are disjoint adjacent pairs internal to that block. Precisely the prescribed comparisons change. Thus the restriction of order two to this side must be this list. In particular every block of the side is still together within that list. Interleaving the two lists in runs of $K$ is unique. The first front block must pair with the first rear block, and so on to exhaustion. Clause 3 gives equality of projections, even with repeated letters or arbitrarily long one-sided stretches.

Conversely take a qualifying sequence. Fill the first order in transition order. In order two interleave whole blocks as above, performing the prescribed internal swaps. Within each block the only reversed first-order adjacencies are marked pairs. Across a boundary the old last and new first cannot be a reversed adjacency, since each is still respectively last and first in its own nonsingleton block. Hence $D$ reads back exactly the marks. The only marked offsets at distance two are 2 and 4. The final possible mark is $`K-3`$, too far from the next marker. This recovers exactly the starts and all codes. All four clauses follow. Both orders begin with the same two points in the same order. Swapping just these points in order two with its successor recomputed violates clause 1.

## Falsification and replay

Run from the checkout root.

```sh
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders
python3 -B "$p/blocks.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$p/Ranks.lean")
```

[blocks.py](blocks.py) emits a directed acyclic graph of ordinary formula nodes that can be expanded by copying. Its interpreter computes the whole two-name truth table at each node, including shadowing. The four-letter case uses 608 nodes. The tests cover 3,570 consecutive block contexts and 32 choices of symbols and rear permutations. Four of the latter pass. Dropping clause 4 allows two unequal projections to pass, including front $ab$, rear $ba$ paired in reverse. Of 24 block permutations of $`F(a)F(b)R(a)R(b)`$, just the intended one passes. On a single accepting four-transition trace, all 52 one-point deletions and 51 adjacent exchanges fail. Swapping the silent last points of the two front blocks leaves all starts, letters and side runs unchanged. Even a comparison **only on starts** misses this extra realization. Clause 4 rejects it.

[Ranks.lean](Ranks.lean) proves `header` for a mark stream with the two required markers and allowed payload positions. Extend a finite code stream by more whole blocks for that lemma. A missing forward step at a finite end can only remove a candidate and no true start needs such a step. The theorem `uniqueRead` proves that a fixed side pattern and the within-side pair rule determine the entire traversal among permutations. Lean 4.19.0 reports `propext` and `Quot.sound`. The unbounded syntax expansion, extraction of the hypotheses from the clauses and the existence construction are hand arguments.
