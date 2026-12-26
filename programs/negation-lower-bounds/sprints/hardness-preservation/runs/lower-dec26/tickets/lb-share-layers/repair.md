# Preserving every weight while changing a majority

**Local result.** For every increasing Boolean function $`\phi`$ on three bits, adjoin $`N-3`$ unused bits. For all sufficiently large even $N$ there are increasing replacements $`F_\phi`$ on those $N$ bits with the following simultaneous properties.

* Each replacement has exactly the original number of ones at **every** weight. The words may change.
* Pointwise $`\phi\le\psi`$ implies $`F_\phi\le F_\psi`$. One positive binary circuit can provide all the replacements in $`O(N^2)`$ gates.
* For $`\mu=\mathrm{Maj}_3`$, fixing $`2b`$ coordinates with exactly $b$ ones leaves the function
```math
F_\mu\big|_{\mathrm{fix}}(X,Y)
=[\,|X|+|Y|\ge d\,]-[\,Y=\bar X\,],
\qquad b=1+\lceil 2\log_2 N\rceil,\quad d=N/2-b . \qquad (1)
```
Here $`X,Y`$ each have length $d$. In particular, among pairs with combined weight $d$, precisely the complementary pairs are rejected. Bars in (1) describe the truth table. The circuit uses no NOT.

## A positive realization of any feasible profile

Use increasing binary code $`c(x)=\sum_{i=0}^{t-1}2^i x_i`$ on each weight of the $t$-cube. This is colex order on the sets of one positions. For any increasing $f$, replace the zeros at each weight by the initial segment of the same cardinality. Denote the resulting function by $`C(f)`$. Thus the ones occupy final segments. This operation preserves order between functions since it orders each layer by its count.

To see that $`C(f)`$ is increasing, take the zero family of weight $`k+1`$. Its lower shadow, all sets obtained by deleting one member, is contained in the zero family of weight $k$. By Kruskal–Katona, the shadow after compression has at most this size and is itself initial. It therefore fits in the compressed zeros of weight $k$. This proves downward closure across each pair of adjacent weights. See [Serra and Vena, Theorem 1 and the discussion of initial segments, pp. 2–3](https://arxiv.org/pdf/2305.10152#page=2) and [mathlib's shadow and extremal lemmas](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/Mathlib/Combinatorics/SetFamily/KruskalKatona.lean#L108). The use of this idea to realize prescribed layer sizes has a precedent in [D'Andrea and De Sanctis, Section 5](https://doi.org/10.1239/jap/1437658612), including the [construction on p. 6](https://iris.uniroma1.it/bitstream/11573/817387/6/DAndrea_preprint_Kruskal-Katona_2015.pdf#page=6).

For each nonempty accepting layer let $`a_k`$ be its first accepted code after compression. Hardwire these constants. We claim
```math
C(f)(x)=\bigvee_k \left([\,|x|\ge k\,]\land[\,c(x)\ge a_k\,]\right). \qquad (2)
```
A positive input passes its own layer test. Conversely, for a successful test retain only the $k$ highest ones of $x$. The code stays at least $`a_k`$. Indeed the word of code $`a_k`$ has weight $k$. If the codes differ, consider the highest differing bit, where $x$ wins. If the common higher part already contains $k$ ones then truncation gives $`a_k`$ exactly. Otherwise the winning bit survives. Equality and $`k=0`$ are immediate. The retained subword is accepted, so monotonicity gives the claim.

Compute all the weight tests by prefix recurrence. To reach $k$ after one new bit, either the old prefix reached $k$ or the new bit is one and the old prefix reached $`k-1`$. This costs at most $`t(t+1)`$ binary gates with reuse. For a nonzero comparator constant start with the input bit at its least significant one. Going up, AND the current value with the next input if the corresponding constant bit is one, OR if zero. This takes at most $`t-1`$ gates. Zero and impossible thresholds are constants. Allow two more gates per layer to conjoin and accumulate. This proves a nonuniform $`O(t^2)`$ bound even when computing the counts from the original description is hard.

## Two complementary prefixes

Start with $`C(\phi)`$ on $`N=2h`$ bits, taking $`\phi`$ to ignore the extra bits. Change only $`C(\mu)`$, and only at weight $h$. Set
```math
J=2^{N-1},\quad W=2^{N-b},\quad I=[J-W,J+W).
```
The halves of $I$ have respective prefixes of length $b$ given by $`01\ldots1`$ and $`10\ldots0`$. On the central layer $`C(\mu)`$ equals the most significant bit. Both majority and that bit accept half the layer by complementation.

At weight $`h-1`$ the most significant bit accepts more words than majority by exactly
```math
\Delta=\binom{2h-3}{h-2}-\binom{2h-3}{h-3}
=\frac{2}{h}\binom{2h-3}{h-2}. \qquad (3)
```
For this count compare a dictator on the first majority input with majority itself. The only differences are the patterns $100$ and $011$. At $`h+1`$ the difference reverses by complementation. The central binomial coefficient in (3) is at least the average of its row. Hence
```math
\Delta\ge\frac{2^{N-1}}{N(N-2)}\ge W .
```
It suffices more generally that each half of $I$ contain at most $\Delta$ words on each of the three layers. Thus the compressed majority rejects **every** word of code below $`J+W`$ at $`h-1`$ and accepts **every** word of code at least $`J-W`$ at $`h+1`$.

Moreover, if $`\phi\lt\mu`$ pointwise with strict inequality somewhere, it loses at least
```math
\min_{0\le i\le3}\binom{2h-3}{h-i}=\binom{2h-3}{h-3}\ge\Delta
```
central words, from one differing pattern alone, for $`h\ge4`$. Strictly larger functions gain at least as many. Their compressed values throughout $I$ at weight $h$ are consequently fixed to zero below majority in the order and one above it.

On $I$ at weight $h$ put any self-dual positive predicate $H$ on the bits following the prefix. That is, complementing all input bits complements the output. Complementation pairs the affected words, conserving the number of ones. Every edge entering this region starts at a rejected word by the lower margin, since code increases. Every edge leaving it reaches an accepted word by the upper margin. All other edges are unchanged. The comparison with strictly smaller and larger functions just proved gives simultaneous pointwise order, including through the change.

This edit also admits positive gates. In (2) replace just the comparator at weight $h$ for majority by
```math
[\,c(x)\ge J+W\,]\lor\big([\,c(x)\ge J-W\,]\land H(x)\big). \qquad (4)
```
At $h$ this gives exactly the edit. A higher word passing (4) can keep its first $b$ bits and delete ones from the suffix until weight $`h+1`$, since $`b\le h+1`$. Its subword still has code at least $`J-W`$ and is accepted by the upper margin. Every unchanged test in (2) still has a positive subword in its own unchanged layer. Thus the disjunction produces exactly the edited function, including above the middle.

## Exposing the two arrays

The $`N-b`$ remaining coordinates comprise $`b-2`$ fillers, two switches $`s,t`$ and the two arrays of (1). Use
```math
G=\bigvee_{i=1}^d(X_i\land Y_i),\quad
G^\ast=\bigwedge_{i=1}^d(X_i\lor Y_i),\quad
H=(s\land(t\lor G))\lor(t\land G^\ast).
```
The values at switch settings $`00,10,01,11`$ are $`0,G,G^\ast,1`$. Since $`G^\ast`$ is the dual of $G$, this is self-dual and costs at most $`4d+4`$ positive gates. Two more comparators and two gates suffice for (4). There are only 20 increasing three-bit functions, so all outputs together meet the claimed bound.

Fix the high prefix $`10\ldots0`$, all fillers to one and the switches to $10$. These fixes total weight $b$. At combined array weight $d$ the value is $G$. Disjointness there forces exactly one one per pair, equivalent to $`Y=\bar X`$. For smaller weights extend the arrays to total word weight $`h-1`$ while retaining the prefix. The lower margin forces zero. For larger weights reduce to weight $`h+1`$ with the same prefix. The upper margin forces one. This proves (1).

## Falsification and replay

An interval that is too wide can actually break monotonicity. At $`N=14,b=4`$, keep the array bits least significant, followed by $s$, then $t$, then the fillers. Word $8747$ is positive at weight six in the original compression. Turning on the bit of value four gives $8751$, rejected at weight seven by the proposed edit. This is a failure of the direct edit. A monotone upward extension of the lower layers could not realize that table.

[The Python test](layers.py) uses full truth tables at $`(N,b)=(14,5),(16,6),(18,6),(20,6)`$, where the sharper per-layer occupancy check suffices. The largest half-window occupancies versus (3) are $`126/132,210/429,792/1430,3003/4862`$ respectively, written as pairs of counts. It checks every edge, each layer count by binomial convolution, all 168 ordered comparable pairs including equality, the 27 settings of three constant-or-identity inputs to majority, (1) on all suffixes, and the complementary encoding used for the price test. The binary costs for the 20 tables together with common weight tests are $`3894,5077,6412,7913`$. These exclude the outer circuit. The asymptotic choice of $b$ also passed the occupancy inequality at each even length from 32 through 1000.

[Layers.lean](Layers.lean) checks the compressed shadow inclusion (`shadow_step`), preservation across each cover (`cover`), preservation of order with adjacent unchanged functions (`sandwich`), and conservation of whole-layer counts under the specified pairing (`counts`). In the last lemma use complementation on the affected region and the identity elsewhere. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` across the four printed theorems. Connecting codes to colex, the margins, circuit realization, choice of involution and (1) remain hand proofs.

Run from the research checkout with its sibling math checkout.

```sh
set -e
ev="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share-layers"
python3 -B "$ev/layers.py"
node graph/github_math.cjs "$ev/"*.md
(
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean --version
  for file in "$ev/"*.lean
  do
    lean -t0 -DwarningAsError=true -j 2 --root="$ev" "$file"
  done
)
```
