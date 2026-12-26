# Polynomial realization of the scalar matching budget

**Result.** Let $n\ge2$, $`D=(n-1)^2`$, and $`q=\lceil\log_2(D+1)\rceil`$. Use the [fixed forest word](nullity.md) $`W_0(G)`$, equal to the archived incidence word on every feasible graph and zero on every infeasible graph. Let $`Q(W,z)`$ be a positive Boolean circuit of size $s$ on that word and $k$ address bits, with a designated constant address for every coordinate projection on the range of $`W_0`$. It sees no other information about $G$. Every mask is legal. Then $`f(G,z)=Q(W_0(G),z)`$ has a polynomial-size common representation by monotone cuts of $2r+f$ with

```math
0\le r\le \left\lfloor\frac{D+k-1}{2}\right\rfloor .
```

In particular a circuit for this **single total bit** uses at most

```math
\left\lceil\log_2\left\lceil\frac{D+k}{2}\right\rceil\right\rceil
```

NOTs. It uses $`O((D+k)(n^2 C+s))`$ gates in total, where $`C=n^5+(n^2+k)^2`$. The construction is uniform in the given positive circuit. Size is polynomial in $`n,k,s`$ and requires no extra advice for finding the addresses. For a polynomial bound in the input length assume $s$ polynomial in $`n^2+k`$. As elsewhere, count every NOT including at inputs, binary AND and OR, unrestricted fan-out and depth, and free constants and wires. The case $n=1$ needs no NOTs since the total word is the single edge. The formula for ranks above assumes $n\ge2$.

**Decision.** For $n\ge2$ a polynomial-size positive query with $`k\le 2^q-D`$ always saves at least one NOT relative to the vector. The vector construction also gives the separate upper bound $q$ for all $k$ by positive postprocessing. No necessity of the displayed scalar gate count is claimed for a specific query.

## One rank fixes all comparisons

Let $P$ denote feasibility, $d$ graphic nullity, $`B=d+|z|`$ and $L=D+k$. First gate the answer by feasibility, $`H=P\land f`$. Put $`Z=Q(0,z)`$. Even queries allowing a positive answer on infeasible graphs satisfy $`f=H\lor Z`$, by positivity. Only $H$ needs the two endpoint constraints below.

1. When $B=0$, the mask is all zero and $H=0$. For a feasible graph take a projection to an unused edge of its permutation. The all-zero address lies below this projection address.
2. When $B=L$ and $P=1$, the all-one address dominates a projection to a used edge, so $H=1$.

Round $`\max(0,B+P-1)`$ down to parity $H$ to get $U=2r+H$. The bottom condition makes rounding possible even at zero. Explicitly

```math
r=\left\lfloor\frac{\max(0,B+P-1-H)}{2}\right\rfloor .
```

The upper endpoint precludes $B+P-1-H=L$, proving the claimed rank bound. The following construction proves that **all** the cuts are monotone, with this same $r$. Consequently $r$ cannot decrease on comparable inputs and rises at every output fall.

For $`1\le j\le 2\lceil L/2\rceil-1`$ let $`L_{a,b}`$ denote the positive feasibility circuit on $B$-levels from [the deletion proof](nullity.md). At $B=j$ obtain the two signs of the skipped edges and address bits by reversing comparators with the sorted negatives hardwired at $j$. Run the fixed forest construction. When $P=1$ and $B=j$ this gives both signs of the correct matching. Let $`Y_j,N_j`$ be positive wires equal there to $Q$ and its complement, using the original query and its dual with the complementary inputs. They may behave arbitrarily elsewhere.

Write $`U_j=[U\ge j]`$, $`U_0=1`$. Use

```math
U_j=
\begin{cases}
[B\ge j+1]\lor (L_{j,j}\land N_j) & j\text{ even},\\[0pt]
L_{j,\min(j+1,L)}\land ([B\ge j+1]\lor Y_j) & j\text{ odd}.
\end{cases}
```

To see the only delicate case, at $B=j+1$ the unrounded value is $j+P$. If $P=1$ the cut passes regardless of the word. If $P=0$ the answer $H=0$ rounds down to even, so precisely the even cut passes. The odd test must reject even when the signs frozen at $j$ give a spurious one on this upper graph. This is why the adjacent-level circuit is needed. At $B=j$ only feasible inputs with $H$ of parity $j$ pass. Below $j$ all fail and above $j+1$ all pass.

Restore the actual answer by keeping even cuts unchanged and using $`U_j\lor(Z\land U_{j-1})`$ at each odd cut. These are exactly the cuts of $2r+f$. Constructing each costs $`O(n^2 C+s)`$ by the adjacent-level lemma. The bypass $Z$ is shared.

Bisect the numerical range of $r$ using the even cuts. At each depth OR the tests gated by the current interval flags, invert that one bit and use both signs to split the flags. Pad to a power of two with false split tests outside the range. The NOT inputs are exactly the binary digits of $r$. At each leaf gate the corresponding odd cut by its flag and OR the results. This adds $O(L)$ gates, including the charged NOTs. See [Fathi v1, Proposition 11 and §23](https://zenodo.org/records/25582128) and the [earlier numerical bisection](../neg-chain/padding.md). A single chosen data-dependent rank suffices here. We never compute a maximal chain or assume that a prescribed chain rank has small cuts.

## Consequence for the address question

The [supervisor calculation at 501e9852f](https://github.com/amcnamara/research-complexity/blob/501e9852fc9d002d40715f7f9dcb00ef0e1e5648/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-selector-addresses.md) counts falls and constructs hard queries at unrestricted size. Its zero extension agrees with ours on all graphs. The circuit proof above resolves the stated smaller-budget efficiency test. In its notation $`t=2^q-1-D`$, so every positive query of polynomial size with $`k\le t+1`$ admits $q-1$ NOTs or fewer at polynomial size. The distinction is substantive because a small chain maximum alone does not generally imply an efficient realization.

For $`n=2^j+1`$ with $j\ge2$, $D$ is a power of two and the saving holds through $k=D$. Combined with the supervisor's hard construction at $D+1$, this also places the transition at $D+1$ for **polynomial-size** realizations of polynomial-size positive queries on these sides, conditional on that separately recorded chain construction. Its lower bound needs no efficiency assumption. At other lengths the gap in address counts from that report may remain. This proof does not address nonpositive binary decoding or the output chosen by an arbitrary matching algorithm.

## Checks and provenance

[Mask.lean](Mask.lean) checks the rank bound, both cut identities under their stated sign and interval hypotheses, and restoration of the bypass. Run `(cd lean && lean ../programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-nullity/Mask.lean)`. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for `Mask.bounded`, `Mask.cut` and `Mask.restore`. The last interval is clamped to $L$ in the circuit, which is identical on $`B\le L`$ to the unbounded last test in the formal statement. The graph realization and gate costs are hand arguments.

Run [mask.py](mask.py) from the repository root.

```sh
PYTHONPATH=experiments uv run --no-project --with networkx==3.7 python -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-nullity/mask.py
```

The example queries OR the coordinate bits gated by distinct equal-weight address codes. A bypass column, when present, is an extra address bit ORed into the answer. The reference uses the archived matching circuit on feasible graphs, and sets the incidence word to zero otherwise. The packed test compares every cut and the actual NOT inputs and answer. It covers all graph and mask pairs at sides two and three, and every mask for 41 distinct graphs at side four, including the frozen-sign failure in [the first test](nullity.md). The separate flat gate emitter counts binary gates and NOTs with constant simplification and checks its output and NOT inputs at 256 sampled positions per case.

| Side | Address bits | Bypass | Pairs | NOTs | Total gates |
|---:|---:|:---:|---:|---:|---:|
| 2 | 4 | No | 256 | 2 | 5,419 |
| 3 | 5 | No | 16,384 | 3 | 166,671 |
| 3 | 6 | Yes | 32,768 | 3 | 186,508 |
| 4 | 6 | No | 2,624 | 3 | 1,747,155 |
| 4 | 7 | Yes | 5,248 | 3 | 1,869,456 |
| 4 | 8 | Yes | 10,496 | 4 | 2,019,421 |

These counts exercise the rank construction even where the separate vector bound is better. They are not minima. [SHARE's row mask](../neg-share/forest.md) uses a different number of address bits and a different convention on infeasible graphs. The result here concerns the zero extension of one fixed word.

**Prior comparison.** The closest layers argument is [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) on Hamming weight. Fathi's numerical scores use layer and output information. Both are preprints, dated November 30 and December 23, 2026 respectively by posting, inspected in the [pinned collection](https://github.com/amcnamara/research-complexity/blob/bda3f83ca9c30216f2b64e944a9e7ac628b9d8b1/metrics/2026-12-25-circuits/documents.tsv). The new step in this argument is the substitution using cycles to make the graph-dependent comparisons inexpensive. The starting revision was `daeb8336af7271bc97015f6abf17c5646438f841`. Local searches covered graphic nullity, forest parity, and monotone matching circuits. The November 10 S2AG CS snapshot and arXiv metadata through December 23 were checked, including reference and citation links for [Cavalar et al.](https://arxiv.org/abs/2507.16105) under the preprint and [conference DOI](https://doi.org/10.1145/3798129.3800824). Semantic vectors were stale on some local collections. A web check and this partial citation coverage do not establish priority. Independent review is pending.
