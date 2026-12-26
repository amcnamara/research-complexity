# How much cancellation between groupings does the mask argument need?

**Candidate extension.** Take $`m=n^2`$, and keep [the mask recursion](recursion.md) with ordinary children and paid fallback. Now allow a single priced part of a residual to combine arbitrarily many terms from up to $K$ different lists of groups. Each list consists of at most $2b+1$ sets of rows for $b$ deleted holes. The extra set can encode the entire inactive prefix. The sets may be small, unbalanced and overlapping. A function of a list sees only whether each set has any hit in those $b$ holes.

Allow **all cancellations** within a priced part, requiring only that the sum for that part vanish on patterns with at most $b$ active rows. Charge its best expansion in collision refinements. The proof below actually lower bounds its ordinary literal norm. There can be arbitrarily many priced parts. Sum their costs as before.

For sufficiently large $n$, define
```math
\ell=\lceil\log_2 n\rceil,\qquad\space
D=\left\lfloor\frac1{128}\left(\frac n{\ell^3}\right)^{1/5}\right\rfloor .
```
If $`K\lt 2^D`$ at every node, then the log budget at the root is at least
```math
\Omega\left(n^{1/5}(\log n)^{2/5}\right).
```
In particular combining polynomially many different groupings per part cannot give a polynomial budget. There is no claim when an arbitrary joint expansion of the whole residual is allowed. A list here records the sets themselves, including any prefix, before reading the board. An average over many labellings can use many different lists.

## Coefficients on empty rows

At a step on $M$ rows, with $`n/4\le b\le n`$, let $G$ be one such combined part. Write $A$ for the set of active rows in the deleted holes. Expand uniquely
```math
G(A)=\sum_{S\subseteq[M]} c_S\mathbf1_{S\cap A=\emptyset}.
```
Then $`c_\emptyset=G([M])`$. Every nonzero coefficient is on a union of sets in **one** list. Indeed, an arbitrary function of that list has a multilinear expansion in its group inactivity bits. A monomial says the union of those groups is inactive. Addition cannot introduce other supports. This argument uses no bound on coefficients before cancellation.

The [empty-row projection](masks.md#what-it-costs-to-repair-a-discrepancy-on-a-few-groups) gives $`\|G\|_\square\ge\sum_S |c_S|`$. Also, for any polynomial $P$ of degree at most $b$ on the membership bits of $S$,
```math
\sum_S c_S P(\mathbf1_S)=0. \qquad (8)
```
This is the vanishing condition for $`|A|\le b`$, since products of at most $b$ complemented membership bits span the multilinear polynomials through that degree. It will suffice to approximate the indicator of $`S=\emptyset`$ on the possible unions. The polynomial may take large values elsewhere.

## Small unions lie in few known sets

Put $`L=8D\ell`$ and $`s=(32L)^2`$. Within each list take the union $U$ of just its groups of size at most $s$. Then $`|U|\le w=(2b+1)s`$. Every possible support $S$ of size at most $s$ lies inside at least one of the resulting $K$ sets. Testing whether $S$ is empty under this promise is easier than testing it on all subsets of the $M$ rows.

We first construct a polynomial $F$ on membership bits $x$ with the following bounds, where $`N=(M+1)^D`$.

* At zero it is one. On all Boolean inputs $`|F|\le N`$.
* If the support is nonempty and contained in one of the $K$ known sets, $`|F|\le N e^{-L}`$.
* The degree is at most $`D(2+\sqrt{18bsL})`$.

At a recursive call let $I$ be the remaining ordered coordinates and $J$ the nonempty family of candidate sets. Put into $H$ those coordinates in $I$ belonging to more than half the sets of $J$. By counting memberships $`|H|\le 2w\le6bs`$. For $`i\in I\setminus H`$ write $`J_i`$ for the candidates containing $i$ and $`I_i`$ for the coordinates of $`I\setminus H`$ earlier than $i$.

Let $`Z_H`$ be the exact indicator of no marks on $H$. Under the promise that the marks within $I$ lie in a member of $J$, the indicator of no marks in $I$ equals
```math
Z_H\left(1-\sum_{i\in I\setminus H:\ J_i\ne\emptyset} x_i F_{I_i,J_i}\right), \qquad (9)
```
where $`F_{I_i,J_i}`$ denotes the same exact test recursively. An empty coordinate set returns one. When $H$ has no marks, exactly the first marked coordinate contributes if a mark exists. Whenever a marked $i$ calls the smaller test, the set witnessing the promise survives in $`J_i`$. Each retained family is at most half as large, so along a path there are at most $D$ nonempty calls.

**Polynomial replacement.** On a set of $t$ coordinates replace its no-mark test by a univariate polynomial of the number of marks. Use degree $`d=\lceil\sqrt{3tL}\rceil`$. If $`d\ge t`$ use the exact product of the complements instead. Otherwise use the [discrete kernel from (1)–(2)](masks.md#a-discrete-lower-test) with $b$ there replaced by $d$,
```math
\frac1{K_d(t)}\sum_{j=0}^d Q_j(0)Q_j(x)/H_j .
```
At zero this is one. By orthogonality the sum of its squares on $1,\ldots,t$ is $`1/K_d(t)\le1/(e^{3L}-1)\le e^{-2L}`$. This is an exact estimate, independent of the Boolean boards.

Expand (9) by paths, stopping at any constant term in parentheses. There are at most $N$ paths including the position factors. Each product is bounded by one, is exact if all its no-mark tests pass, and has magnitude at most $`e^{-L}`$ otherwise. The degree per call including one position factor is at most $`2+\sqrt{18bsL}`$. This proves the three assertions.

## Suppressing larger unions

If $`s\lt M`$ multiply $F$ by
```math
\frac{T_a((M+s-2|S|)/(M-s))}{T_a((M+s)/(M-s))},\space
\qquad a=\lceil L\sqrt{M/s}\rceil
```
where $`T_a`$ is the Chebyshev polynomial and $`|S|=\sum_i x_i`$. This factor is one at zero, bounded by one for sizes below $s$, and at most $`e^{-L}`$ in magnitude from $s$ to $M$. Indeed the denominator is $`\cosh(2a\tanh^{-1}\sqrt{s/M})\ge e^{2L}/2`$. If $`s\ge M`$, omit this factor.

The product $P$ is one at zero. On every nonempty support of $c$ it has absolute value at most $`Ne^{-L}\le e^{-L/2}`$, since $`M\le n^2`$. Its degree is bounded by
```math
D(2+\sqrt{18bsL})+1+n/32\space
\le 2D+3100\sqrt n\, D^{5/2}\ell^{3/2}+1+n/32\space
\le n/4\le b
```
for sufficiently large $n$, using $`3100/128^{5/2}\lt1/32`$. Apply (8). Even after merging,
```math
\|G\|_\square\ge\sum_S |c_S|\ge(1+e^{L/2})|G([M])|. \qquad (10)
```
This step depends only on the support of the combined coefficients and the exact vanishing hypothesis. Approximation is used solely in proving a lower bound.

## Consequence for the recursion

At any block of size at least $n/4$, sum (10) over the priced parts. The residual at all-ones has absolute value at least $1-U$, with $U$ the fallback weight. Thus the step costs at least $`e^{L/2}`$ after the fallback adjustment. Follow [the branch from (6)](recursion.md#following-one-costly-branch), which still applies because the combined parts vanish on at most $b$ active rows. A terminal with at least half the holes left gives log cost linear in $n$. If the path removes at least half the holes without using a block as large as $n/4$, then up to that crossing it retains at least $n/4$ rows. In the notation of the path bound the sum of block sizes is $`H\ge n/2`$, and
```math
B\ge H\exp(-(n/4)\log(4n)/H)\ge\sqrt n/4 .
```
All cases give the claimed order since $`L=\Theta(n^{1/5}(\log n)^{2/5})`$. A change to the cost model, for example combining across the recursive branches in (3), needs a separate analysis.

## Controls

For a concrete saving on six rows and two holes, write $`G_1`$ for the event that each of the three groups $`\{1,2\},\{3,4\},\{5,6\}`$ is active and $`G_2`$ for the groups $`\{1,2\},\{3,5\},\{4,6\}`$. Both vanish on at most two active rows. The ordinary norm of $`2G_1-G_2`$ is 16 after merging versus 24 separately, by the empty-row projection. Thus measuring after merging can change the actual cost.

[Exact checks](merge.py) test this example, all 3,072 input and parameter combinations of the recursive test on four small families, three filter comparisons and five integer degree budgets through $`n=2^{512}`$. At $`n=2^{64}`$ the depth parameter is four and $L=2048$. These are arithmetic checks of the degree estimate, with no large boards enumerated. [Lean](Merge.lean) checks `Merge.frequent` for the membership count and `Merge.supportPrice` for the weighted conclusion from (8) and pointwise bounds. Both report only `propext`, `Classical.choice` and `Quot.sound`. The recursion, degree, approximation and application are hand proofs.

Run from the root with Lean 4.19 and [the pinned sibling Mathlib](pullback.md#checks-and-limits).

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-plain
python3 -B "$d/merge.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Merge.lean")
```
