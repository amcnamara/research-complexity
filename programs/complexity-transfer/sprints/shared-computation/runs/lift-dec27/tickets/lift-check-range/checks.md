# Independent checks for the Boolean Index range

These checks address only [the pinned bound, equation (1)](https://github.com/amcnamara/research-complexity/blob/48b9a1ba46f191c0d22847420851adaa68f4d7a7/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-localize/bound.md#L3-L8). The finite examples exercise specific proof steps. They need not meet the asymptotic address hypothesis.

## Column deletion on a common surviving domain

Here is a direct check of the column allowance used for rectangles. It uses the useful-rule encoding idea of [Lovett, Wu and Zhang, §2.2](https://arxiv.org/pdf/1909.10658v2#page=8), with a count under product weights and a separate induction on Boolean sections.

Order the marked cylinders arbitrarily. For each rule $i$ let $`F_i`$ be the set of tables where this cylinder is the first match. Append an always-true default. Let $`p_i`$ be the **ambient** uniform mass of $`F_i`$. Let $`q_i`$ be the probability that a random partial table has some completion in $`F_i`$. Each cell is independently left free with probability $`1/2`$ or fixed to either bit with probability $`1/4`$ each.

**First check.** For a region of ambient mass $p$, the probability $q$ of a completion there satisfies $`q^2\ge p`$. This is immediate on zero bits. For the induction, call the masses of the two sections $`a^2,b^2`$ with $`a\ge b\ge0`$. A fixed first cell leaves the corresponding section. A free first cell leaves their union, which contains the larger section. By induction,

```math
q\ge(3a+b)/4,\qquad
(3a+b)^2-16p=(a-b)(a+7b)\ge0 .
```

**Second check.** Given a partial table and a possible first match $i$, fill just the free positions of its term so as to force that term. Save their positions in the ordered term. The first forced term of the resulting partial table is exactly $i$, since an earlier forced term would also hold on the witnessing completion. This recovers the term and then the original partial table by restoring its marked stars. The argument also works for true terms, duplicates and the default.

Restoring $k$ stars multiplies the product weight by $`2^k`$. A fixed encoded partial table has at most $`\binom tk`$ choices of such a mask, since its first forced term uses at most $t$ positions. Summing weights over this injection gives

```math
\sum_i q_i\le\sum_{k=0}^t\binom tk 2^k=3^t.
```

For the common column domain $V$ the deletion is the disjoint union of $`V\cap F_i`$ over the marked indices, excluding the appended default. Each piece has mass at most $`\min(\eta,p_i)\le\sqrt\eta\,q_i`$. Thus its total cost is at most $`3^t\sqrt\eta\le8^t\eta^{1/3}=\delta`$ at the pinned parameters. This calculation uses no independence within $V$ and pays once for the union at a vertex.

## An adverse path through hard subcubes

Call a memory hard if its full subcube has no source proof of width strictly below $t$. If the root is hard, follow a hard memory. At an internal rectangle the pinned construction provides a lower-ranked child and a single support $I$ with $`|I|\lt t`$ for **all** extensions of the current memory on $J$. This order of quantifiers matters.

If every compatible new memory were easy, forget down to $`J\cap I`$ and query the remaining positions of $I$ in any order. For each outcome pick any completion satisfying the old memory, possible because it agrees on the intersection. Its new proof works on the whole resulting $I$-cube. Graft the proof at the intersection onto the original subcube by copying its answer or its two children. Every width is strictly below $t$. This contradicts hardness. Hence some hard memory survives at strictly smaller rank. Descent must terminate, but a terminal with one common answer is easy. This avoids charging any incoming history for the deletion at a shared child.

[Memory.lean](Memory.lean) checks this argument in the constructive direction. `Proof` represents finite binary subcube proofs with a strict bound at every node. `graft` eliminates a unary enlargement, `fill` splits missing bits and `changeMemory` proves the intersection step. `descend` uses induction on the physical rank, allowing many stored states at one rank. Its premise requires one smaller rank and support before quantifying over the current completions. Establishing that premise from the live sets, the spread theorem, the counting argument and the numerical choices remains a hand proof. The printed declarations use at most `propext`, `Classical.choice` and `Quot.sound`.

## Adverse instances and replay

[adverse.py](adverse.py) uses exact integer counts.

* **Multiple answers.** On the six edges of the complete graph on four vertices, charge only vertex zero and allow any parity defect. Each word has one or three answers and lies in one of 16 terminal subcubes of width three. Among all 233 cubes of width at most three, none of the other 217 can be covered by two terminal cubes. A last nonterminal in a hypothetical width-three derivation is impossible. Merely finding short certificates misses this obstruction.
* **Correlations.** With three letters and four addresses, require the column of three bits at each address $j$ to differ from the three-bit expansion of $j$, numbering from zero. This leaves $`2401/4096`$ of the tables. Each of the four diagonal rows misses one distinct word. Their union gives every word and their single-coordinate projections are full. Yet none works for all words. All 60 nondiagonal rows work. The diagonal row mass $`1/4`$ on a specified triple violates even the joint requirement at spread parameter two.
* **Columns.** Every one of the 65,536 regions on four cells passes the square bound. All 6,859 ordered triples of terms of width at most two on three cells pass the encoding and weight checks, including repeated and true terms.
* **Covers and reuse.** All 151 ordered binary rectangle covers of a three-by-three product retain both half thresholds in one child. A 12-node full Index DAG on three letters and two addresses returns the first decoded bit. Its two parents, each fixing the second address, have overlapping children and share an enlarged child fixing the third address. All four incoming cells admit either new bit on a single row per cell. The two reused cells contain completions inconsistent with the forgotten bit. Keeping both memories would use width two where the transition needs just one.
* **Endpoints.** Six exact integer comparisons use powers to avoid rounding the root $`2^{d/t}`$. They include $`n=t=d=1`$, $`d/t=128`$, $`d=1`$ with $`t=257`$, a nonintegral ratio, $`n=2^{1024}`$ and the diagonal $`d=t`$. The arithmetic test normalizes the external constant to one. The general verification keeps it symbolic.

Replay with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` from the repository root.

```sh
d=programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-range
python3 -B "$d/adverse.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Memory.lean")
```
