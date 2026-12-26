# A simultaneous comparison with extra ordered signals

Fix $`t,r,d\ge1`$ and $`\sigma\gt0`$ independently of length. Work on the single [K3 seed word](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/result.md#the-claim-and-its-witnesses). Give observer $`j\in[t]`$ the following data.

* A vector $`G_j`$ of length at most $`m-\sigma k`$ as in [the group lemma](groups.md). Each position is an increasing function of at most $r$ bits, a pure conjunction or a pure disjunction of source bits.
* Any additional vector $`V_j`$ with this order property. Partition the $m$ coordinates into $`q_j=o(k/(\log m)^2)`$ blocks, giving each block any $d$ linear orders. For distinct positions $`x,y_1,\ldots,y_d`$ in a block with $`x\prec_\ell y_\ell`$ in order $`\ell`$, replacing a present $x$ by the absent $`y_1,\ldots,y_d`$ can only increase $`V_j`$ coordinatewise, on all words. A different partition and different orders are allowed for each observer.
* The same $b$ arbitrary positive control bits on the full source from a joint circuit of size $N$ satisfying [(13)](transfer.md#one-interval-for-all-outputs). Zero such bits are allowed.

Write $`F_j`$ for any Boolean function of these data, increasing in $`V_j`$ for each fixed setting of the other arguments. A vector may be empty. For example, $`V_j`$ can include arbitrarily many monotone functions of nonnegative weighted sums if, within each block, every weight vector is nondecreasing along at least one of its $d$ orders. The partner for that order compensates the removed weight. This includes a fixed number of arbitrary nonnegative weight vectors, all block counts and any thresholds of them. It also covers arbitrarily many different weight vectors with all weights in a given block between $v$ and $`dv`$ for some $`v\ge0`$ depending on the block and vector, since $d$ replacements suffice regardless of the order.

**Comparison.** For all sufficiently large lengths there are a winner $P$ and a loser $`N_0`$ agreeing on the control vector, with

```math
F_j(P)\le F_j(N_0)\qquad (1\le j\le t). \qquad (16)
```

If the ordered signals are absent, the observers agree exactly. Thus even a Boolean decoder on their joint answers and the controls fails in that case. With orders, any decoder increasing in the answers at each fixed control value fails. This is a statement about the same pair for every observer. In particular it allows observers incomparable with the seed.

## Reserving the partners outside the witnesses

Take the [partner lists](partners.md) for the masking tests of the $`G_j`$, with disjoint tuples, one upper partner per order. Use (5) in [the embedding](embedding.md) with the new tests. Use the finite Hales–Jewett length $a$ for $t$ letters and $`2^t`$ colors as in [the earlier line proof](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/line.md#a-line-of-losing-words). For $`t=1`$ use one row. All constants, including the number $L$ of original rows and the probability lower bound $`\kappa`$, are uniform for the small fixed density range in [the transfer estimate](transfer.md). We choose the density as there to keep the positive controls constant on $`[R',R'\cup U']`$ except with probability at most $`\kappa/4+o(1)`$.

As in (5), choose the minimizing set $X$ and one qualifying witness $`S_i`$ for each original row **before** applying the independent affine map. Prime denotes the relabelling. With probability $`1-o(1)`$, whenever any candidate $x$ belongs to $`U'`$, none of its predetermined partners belongs to $`U'`$ or to any $`S'_i`$. Indeed conditional on the samples and the witnesses, the inverse images of a fixed ordered pair of distinct points are uniform distinct points. Both $U$ and $`\bigcup_i S_i`$ have size at most $`Lk`$. A union bound over $`O(k)`$ predetermined pairs costs

```math
O(k)\frac{2(Lk)^2}{m(m-1)}=o(1).
```

One may take the $`S_i`$ empty on failure of the row construction. This estimate allows a partner to be in $`R'`$.

There is a second possible conflict. A tested position of a tuple with first point $`x\in U'`$ could be the partner of a different tuple with first point $`x'\in U'`$. For each $x$ there are at most $`O((\log m)^2)`$ such $`x'`$ by disjointness of tuples, since the union of the original argument sets of one tuple has that size. Simultaneous membership in $`U'`$ for the two first points costs at most $`(Lk/m)^2`$. Again the total error is $`o(1)`$. There are no internal reads within a passing tuple. These estimates are unconditional, without fixing the successful map first.

## Deleting partners from the bottom of the interval

Let $`D_*`$ contain all partners of tuples with first coordinate in $`U'`$. This uses only $`U'`$ and the deterministic lists. It is independent of $`R'`$. The expectation of $`|D_*|`$ is $`O(k)Lk/m=O(1)`$, so choose a fixed $C$ with $`\Pr[|D_*|\gt C]\lt\kappa/8`$. We show that except for this event and $`o(1)`$ more probability, every positive control has the same value at $`R'\setminus D_*`$ and $`R'`$.

Let $J$ be the set of all possible partners, of size $`O(k)`$. For one increasing Boolean control $f$ let $`I_y(f)`$ be the product probability that forcing coordinate $y$ to zero or one gives different outcomes. Then

```math
u(1-u)\sum_{y\in J} I_y(f)=
\mathop{\mathrm{Cov}}\nolimits\left(f(R'),|J\cap R'|\right)
\le \sqrt{|J|u(1-u)}/2 . \qquad (17)
```

The equality follows by conditioning on each bit and monotonicity, the bound by Cauchy–Schwarz. Here $u$ is bounded away from zero and one. Conditional on $`D_*`$ with size at most $C$, delete its elements in a fixed order. After forcing previous deletions the probability of pivotality of the next bit is at most $`(1-u)^{-C}I_y(f)`$ by conditioning. Each partner has probability at most $`Lk/m`$ of being in $`D_*`$ by its unique first point. Averaging, the cost of a change with $`|D_*|\le C`$ is at most

```math
(1-u)^{-C}(Lk/m)\sum_{y\in J} I_y(f)=O(k^{-1/2}).
```

Under (13) we have $`b=O(\sqrt{c/\lceil\log m\rceil})=o(\sqrt k)`$. The sum of these errors is $`o(1)`$. Thus all the controls can be required constant throughout

```math
[R'\setminus D_*,R'\cup U'] . \qquad (18)
```

We also require that all the long original groups in [the masking proof](groups.md#from-detection-tests-to-a-whole-interval) are constant on (18). The top is unchanged. At the bottom it suffices that more than $C$ of the first $`D'=\lceil C_1\ln m\rceil`$ positions of each long disjunction are already present in $`R'`$. Failure costs at most $`(C+1)(D')^C(1-u_0)^{D'-C}`$ per group. Choosing $`C_1`$ so that $`(1-u_0)^{D'}\le m^{-4}`$ and retaining the analogous bound at the top suffices for any later fixed $C$. Hence all the exceptional events so far cost less than $`\kappa`$. Fix a successful outcome.

## The line with replacements

Use $a$ retained rows, with their chosen private points $`x_{ij}`$ and partner sets $`Y_{ij}`$ of size $d$. First disable every unretained row by removing its private set from $`X'`$. Remove all chosen partners from this word as well. Call the result $W$. Each retained witness survives, by the first pair estimate. The chosen partners all belonged to $`R'`$ by their tests.

A full row makes no further change to $W$. A row with letter $j$ deletes $`x_{ij}`$ and adds $`Y_{ij}`$. Because all tuples are disjoint, these rules are simultaneous. Any word with **no full row** is contained in the corresponding original word with one private deletion per retained row, which loses by the restriction in (5). Any word with **a full row** contains its retained witness, since no other private set meets that witness. Every constructed word lies in (18).

Color words in $`[t]^a`$ by the vector of all observer answers on these losing inputs. Take a monochromatic combinatorial line. Make the variable rows full and keep fixed letters unchanged, giving the winner $P$. For each $j$, pass from $P$ to the losing endpoint with variable letter $j$. At every replacement the complete local vector $`G_j`$ is unchanged. In detail, all original local tests of the tuple's entries use their original background values. Their argument sets avoid $`U'`$ by (5), avoid that tuple by construction and avoid other removed partners by the second pair estimate. The long groups are constant on (18). Thus each bit of the tuple can be changed in turn without affecting $`G_j`$. At the end of each row replacement the order property gives a coordinatewise increase or equality for $`V_j`$. The shared controls are constant throughout.

This proves the inequality for $`F_j`$ at that endpoint. The whole vector has the same color on every endpoint, so any one of them gives (16). If $`V_j`$ is empty each comparison for that observer is equality. No independence between the alternatives in the decoding rule has been used.
