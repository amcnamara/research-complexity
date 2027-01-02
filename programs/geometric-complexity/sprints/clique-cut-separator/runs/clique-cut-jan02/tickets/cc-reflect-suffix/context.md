# How much variation across contexts does one decrease require?

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** A common list of $u$ nonnegative products at **any positive shift** must allow $`\Omega(t/\log(u+3))`$ independent changes of the completed table across the $t$ switch positions of [the grid section](switch.md). Here $`t=\Omega(r^2)`$ and the bound holds for the packed scalar and for the original PARABOLA order. It survives arbitrary replacement of all products, even independent redesign on each tested rectangle. This tests a form of sharing across suffixes, without allocating individual products to blocks.

A construction on the **full Cartesian product of the section** realizes the same order at polynomial width. It pays once even if a chosen batch of switches agrees. The specific family therefore gives a restriction on how much a recursion can share. The full promise may need other arguments.

## A test on totals, with completions chosen in the designer's favor

Use just the contexts $`c=(i,1)`$ first, $`1\le i\le t`$. In either order let $`a(z)`$ be the integer location on words of [the switch section](switch.md#both-squared-distances), dividing raw fold differences by two. Set

```math
 T(z,v)=(a(z)-a(v))^2-\epsilon \quad (z,v\in\{0,1\}^t).
```

Here $`\epsilon\gt0`$ is the shift on the normalized table. For packed excess $`C\Delta^2-1`$ divide by $C$ to get $`\epsilon=1/C`$. For the shifted raw fold divide by four. Observe $T$ at context $i$ just where $`z_i=1,\ v_i=0`$. These are mandatory entries of the registered table. The virtual diagonal $`T(z,z)=-\epsilon`$ is never observed.

For each $i$ allow **any real completion** $`G_i`$ on the word square, of ordinary rank at most $u$, agreeing with the observed entries and nonnegative on the diagonal. Off the prescribed entries and the diagonal all signs are allowed. Define

```math
 E_i=G_i-T,\qquad g=\dim\mathrm{span}_{\mathbb R}\{E_i:1\le i\le t\}.
```

Every nonnegative payment of width $u$ gives such completions. For each product extend each of its two factors in that context to unobserved words by arbitrary nonnegative values, even zero. The proof permits **all** completions above and hence also the minimum attainable $g$. If the completed totals belong to one affine space of dimension $b$, then $`g\le b+1`$. The test concerns extensions of the specified readings to whole word squares. The original problem charges only product count and does not impose small $g$.

Our bound is

```math
 \frac{1}{u+3}\ \le\ \frac{8g}{t}\left(1-\frac{1}{8d_0}\right)^s
 \ \le\ \frac{8g}{t}\exp\!\left(-\frac{t}{8g}\right),             \qquad (2)
```

where $`s,d_0`$ are given below. In particular $`g\ge t/(8\ln(8(u+3)))`$. A bound $`g=o(t/\log n)`$ excludes every polynomial budget for this model of sharing. If $`g\le t^{1-\gamma}`$ with fixed $`\gamma\gt0`$, it excludes quasipolynomial budgets too. There is no sparsity, precision or active-product condition.

## Rank, zeros and a random set of eligible contexts

Each error has positive diagonal and rank at most $`u+3`$ since $T$ has ordinary rank at most three. A matrix of rank $h$ on a square of size $m$ with nonzero diagonal must have at least $`m^2/h`$ nonzeros. To see this, order the indices by one random permutation. Keep each row whose diagonal index comes first among columns of its support. The retained principal submatrix is triangular with nonzero diagonal. The expected retained count is the sum of reciprocal row support sizes, at least $`m^2`$ divided by the total support size. This proves the assertion by bounding every retained count by $h$.

Choose a nonempty subfamily $I$ of the error matrices maximizing size divided by span dimension. Put $`s=|I|`$, $`d_0=\dim\mathrm{span}(I)`$ and $`\rho=s/d_0\ge t/g`$. Members are indexed with multiplicity. Every subspace of dimension $j$ contains at most $`\rho j`$ members. In particular, at a sample of rank $j$ there are at least $`\rho(d_0-j)`$ members outside its span.

Take independent uniform $`z,v`$. Within $I$ the indices with $`z_i=1,\ v_i=0`$ form an independent sample of density $`1/4`$. All its errors vanish at $`(z,v)`$, so every member in the sample span also vanishes there. This remains true although the sampled space depends on the entry being tested. Therefore, writing $`q(p)`$ for the expected **fraction** outside the span of an independent sample of density $p$ on $I$,

```math
 1/(u+3)\ \le\ \mathbb E_{z,v}\frac{\#\{i\in I:E_i(z,v)\ne0\}}s
 \ \le\ q(1/4).
```

We bound the latter by sampling twice.

1. First use density $`1/8`$. Conditional on its size, this is a uniformly ordered sample without replacement with the order forgotten. When its rank is $j$, the conditional probability of an increase at the next draw is at least $`(d_0-j)/d_0`$, since every outside member is still available. Thus after $k$ draws the expected dimension deficit is at most $`d_0(1-1/d_0)^k`$. Averaging over the binomial size gives at most $`d_0(1-1/(8d_0))^s`$.

2. Independently use density $`1/8`$ again. Call a member of this second sample essential if it is outside the span of the first sample and the rest of the second. The essential members are independent modulo the first span, so their number is bounded by the first deficit. For any given member the chance of selection in the second sample is independent of the span test with that member omitted from the second sample. Including it in the test can only reduce the chance of lying outside. The union has density $`15/64`$, less than $`1/4`$. By monotonicity the expected number of essential members is at least $`s q(1/4)/8`$.

Combine these estimates using $`d_0/s\le g/t`$ to get (2). This proof uses no assumptions about how the $`G_i`$ were obtained. In particular a representation of the same table by different products and a change to a much smaller positive shift preserve the lower bound. With zero shift the diagonal step disappears and $`G_i=T`$ is possible throughout.

## One list on all crossed contexts of the section

Return to **both** contexts $`(i,b)`$ of each cycle. For this construction use any $`0\lt\epsilon\le1`$. The global normalized shifts of interest lie in this range by the [neighboring columns](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/packed.md#nonnegative-width-even-at-arbitrarily-small-shifts). Use the actual required names $`(c,z)`$ with $`z_i=b`$ and **all** forbidden names $`(c',v)`$ with $`v_{i'}\ne b'`$. Write $l$ for the fold length.

In raw fold bits the varying digits divide into tag bits, determined by $c$, and switch bits, each determined by one $`z_j`$. A different tag changes some digit since the chosen first edge is unique. The same division holds on the packed complemented Gray bits. The least significant bit of each variable edge toggles and any following leading bit of the next block is fixed before Gray conversion. The neighborhoods are disjoint. The other decoded entries depend only on context. In both cases

```math
 H=H_{\rm tag}(c,c') + \sum_{j=1}^t n_j[z_j\ne v_j]
```

is the fold-bit Hamming distance with $`n_j\ge1`$. In the original order it is exactly the raw Hamming distance. In the packed case it is the Hamming distance on the complemented Gray images.

Group switches in consecutive batches of at most $`b_0`$ switches with $`1\le b_0\le t`$. For a row context take the batch $B$ containing its switch. Write $`H_B`$ for that part of the switch sum and put $`d_B=[z_B\ne v_B]`$, $`e=[c\ne c']`$. Use

```math
 \begin{aligned}
 &(H_B-\epsilon d_B) + \sum_{j\notin B} n_j[z_j\ne v_j]\\[0pt]
 &\quad +(H_{\rm tag}-\epsilon e)+\epsilon e d_B
   =H-\epsilon+\epsilon(1-d_B)(1-e).                            \qquad (3)
 \end{aligned}
```

Each term on the left is nonnegative. If contexts agree, the selected switch differs on the two promised lists. If they differ, the tag supplies a guaranteed mismatch. Thus the last summand on the right always vanishes on the actual rectangle. The term $`\epsilon e d_B`$ restores any double payment.

The first term uses one product per batch and column batch word by using that word to evaluate the row function. The outside switches use two products each with the batch exclusion on the row. The third term uses one row indicator per context. The last term uses one product per row context and column batch word, placing the tag inequality on the column and testing the batch word on the row. Add at most $`4l`$ products for the normalized fold square minus $H$. For each directed mismatch the two radii $`p,q`$ before doubling are at least one, and $`pq-1=(p-1)q+(q-1)`$. The total cost is at most

```math
 4l+4t+\left(2t+\left\lceil t/b_0\right\rceil\right)2^{b_0}.
```

This is a **single** list including all cross-context pairs. For a common context, allow all words in the formulas, giving nonnegative rank-one extensions of the actual terms. The resulting error is exactly $`\epsilon[z_B=v_B]`$. Thus $`g\le\lceil t/b_0\rceil`$. Choosing $`b_0`$ of order $`\log n`$ gives polynomial width with $`g=O(t/\log n)`$, matching the lower bound at this scale.

Even the vectors of **individual product readings**, indexed by common context and evaluated at fixed words, can all lie in a space of dimension at most $`\lceil t/b_0\rceil+2`$. For (3) only the batch indicators are needed since the tag terms vanish at a common context. For the original fold, contributions outside the interval of [the order lemma](switch.md#order-lemma) vanish. Inside the interval the radii are affine in the common terminal tail location, so products need just its first two powers and a constant. For packed locations one may put context edges first, so all radii on differing bits depend only on the switches. For an arbitrary prescribed packing, apply the order lemma to that edge order for this last refinement. Take the interval from the first variable low bit through the leading digit immediately following the last variable low bit if that digit exists. The translated leading digits are constant before Gray conversion, hence the interior Gray word depends only on the switches. In the absence of that last leading digit the tail is empty.

The extra positions and radii have $`O(l)`$ bits. For rational shift the displayed terms take polynomial bit work per entry and listed product, including the shift length. The switch cycle lists can be fixed by the averaging and greedy choices of [the section](switch.md), or the explicit pairs in the packed case. No generation or precision bound is imposed on a rival real factorization. This construction uses legal corner pairs. It makes no claim to a full-grid lift or extension to the signs on other pairs.

## Sources and verification

[Golovnev, Regev and Weinstein, Lemma 3](https://arxiv.org/pdf/1607.04842#page=8) prove the nonzero-diagonal support estimate with a factor four. We use an elementary permutation proof. [Devriendt and Mulas, Section 2.1](https://arxiv.org/pdf/2306.15267#page=4) give the uniform-density terminology for the maximum-density restriction. The sampling argument here derives the needed estimate directly. The [prior suffix interpolation](https://github.com/amcnamara/research-complexity/blob/3ac2b7c461fa173cab9af3b5405c8818bac71e6a/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect/loads.md) needed the final block to disagree everywhere. Equation (3) permits freely varying disagreements on the enlarged section, with all terms charged.

I searched the program and historical indexes for common suffix payments and low-rank completions and used semantic search for the support and sampling estimates. The historical index warned of staleness. The offline academic search used S2AG CS v2 of 10 November 2026, Crossref links of July 2026 and arXiv metadata through 29 December 2026. Reference and citation probes included `1607.04842`, `10.4230/LIPIcs.APPROX-RANDOM.2017.46`, `2306.15267` and its arXiv DOI. The first had no indexed S2AG references, the second preprint no indexed citing items. I did not resolve a separate journal version of the latter. No priority or independent verdict.

[Context.lean](Context.lean) checks the independence of triangular rows, the iteration of a one-step deficit estimate, vanishing under a linear relation and the switch between the two payment sources. The four declarations report only `propext`, `Classical.choice` and `Quot.sound` at trust zero with Lean 4.19.0. [context.py](context.py) checks 3,072 subsets in the sampling tests, all 64 unit-diagonal binary matrices of order three, 6,912 prescribed readings and 4,608 completed readings across three batch sizes and both locations at shifts $1$ and $`2^{-141}`$. It uses the three-member clique instance with shortened fields. The probabilistic argument, width counts and general construction are hand proofs.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-suffix
python3 -B "$d/context.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Context.lean")
```
