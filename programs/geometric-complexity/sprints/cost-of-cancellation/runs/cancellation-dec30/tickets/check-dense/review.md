# Dense sign queries with shared nonnegative factors

This CHECK covers only (20) of [contrast.md](../dense-mixtures/contrast.md)
and (25) of [mean.md](../dense-mixtures/mean.md) in `dense-mixtures`. The
complete local parent is pinned at `663628d156324a360a8616f0441af114a80999f9`.
I use the [assigned price](../../results/check-dense.json) on binary singles
and unordered pair products $c$. For every tuple $A$, sign matrix
$`\sigma`$, word and $`z\in Q`$, the common factorization is

```math
 f(A,\sigma)^\top g(c+z)=P-w\cdot c+h_Q(w)-w\cdot z .
```

## Separate verdicts

1. **Confirmed.** For any choices of the stipulated maximizing points,
   put $`K_1=\ln(4096rp/\delta)`$. The binary support count satisfies

```math
 \sum_{\ell=1}^r(1+\ln M_\ell)\ \ge\ 2^{-28}\frac{\delta^2tpq}{K_1^3}.
```

2. **Confirmed.** With the simultaneous offset condition at each pair,
   the stated sampling law and $`d\le p/64`$, put
   $`K_2=\ln(4096rp(tq+2)/\delta)`$. The count of weak orders with ties satisfies

```math
 \sum_{\ell=1}^r(1+\ln N_\ell)+\frac{trK_2^3d}{p\delta^3}
 \ \ge\ 2^{-56}\frac{\delta^2tpq}{K_2^3}.
```

The first verdict uses only the large sign families and exact zeros at the
chosen translations. The second uses a different family of signs selected
by the average residual and permits a signed shift. It needs no optimizer.
Both use the same nonnegative row functions across every selector, subset
and right label at a fixed tuple, with a single nonnegative column vector
per sum across all rows. Real precision is unrestricted. The random choices
in the proof only count observations of this fixed representation.

I had prior exposure to the program and earlier slack and selector checks,
including common-optimizer tests. My pre-proof test attacked the loss of
all one-bit queries, concentration of sign restrictions, exceptional tuples
and adaptive thresholds. Before reading the proof I obtained the subset
readout and support avoidance argument. After reading it I used a second
conditioning on the **queries** and an orthogonal projection in place of
the parent's rounding and reverse decoding. The proof below also uses a
separate exponential moment for the adaptive threshold.

## 1. The two observation models

Use the given positive integers, $`p\ge4`$, $`pq\ge100`$,
$`0\lt\delta\lt1`$, $`X_{aj}=1+\delta\sigma_{aj}`$,
$`P\gt pq(1+\delta)`$ and nonempty polytope $Q$. The square-free penalty
is $`P(\sum_i y_i-2\sum_{i\lt k}y_i y_k)`$. Outside a single active
selector it is nonpositive and even the whole payload weighs less than
$P$. With selector $i$ alone the loss is nonnegative edge by edge.
On the specified word $`c(e_i,\mathbf1_S,\mathbf1-e_j)`$ it equals

```math
 P-w\cdot c =
 \sum_{a\in S\setminus A_i}X_{aj}
 +\sum_{a\in A_i\setminus S}\ \sum_{h\ne j}X_{ah}.
```

An edge assigned to the left pays only when its left end is present
and its right end absent. An edge assigned to the right reverses this
rule. Thus $`S=A_i`$ is a tie even for $`q=1`$, and for
$`A_i=\varnothing`$ we read a column subset sum. Write
$`\Delta(z)=h_Q(w)-w\cdot z`$, suppressing its row dependence.

**Part 1.** At each tuple $A$ fix the given $`z_A`$ and a uniform cell
$E$ of at least $`2^{0.99pq}`$ maximizing sign matrices. Here a cell is a
set of signs with the uniform distribution. Use $`b_\ell(i,S,j)`$ locally
for the original column entry at $`z_A`$. Call $i$ an empty selector when $`A_i=\varnothing`$.
The weighted sum at an empty selector equals the subset sum for every query on $E$. At all selectors
the weighted sum at $`S=A_i`$ vanishes throughout $E$.

**Part 2.** Use $`b_\ell(i,S,j)=\max(0,g_\ell(i,S,j,z_{Aij})-a_{\ell,Aij})`$.
At each pair all offsets and the point are fixed before choosing signs or
querying a subset. The offsets are simultaneously lower bounds on a
family of at least three quarters of the subsets for that pair. Define

```math
 R_{ij}=\sum_\ell f_\ell b_\ell(i,A_i,j),\qquad
 D_{ij}=\Delta(z_{Aij})-\sum_\ell f_\ell a_{\ell,Aij}.
```

Here $`d=\mathbb E_{A,\sigma}\sum_{i,j}R_{ij}/(tq)`$ with the tuple law below and
independent uniform signs.
The tie gives $`D_{ij}\le R_{ij}`$, since replacing a difference by its
positive part only increases it. Even a negative shift is allowed. At
an empty selector, on at least three quarters of all subsets, simultaneously
for every sign matrix,

```math
 \sum_\ell f_\ell b_\ell(i,S,j)=
 \sum_{a\in S}(1+\delta\sigma_{aj})+D_{ij}.
```

Here $`D_{ij}`$ is independent of $S$. The good subsets can vary with the
pair because the argument will count queries separately for each pair.

Keep a tuple if $`\mathbb E_\sigma\sum_{i,j}R_{ij}/(tq)\le p/2`$.
The discarded probability is at most $`2d/p`$. On a kept tuple condition
on the **same** cell for all pairs,

```math
 E=\{\sigma:\ \sum_{i,j}R_{ij}\le tqp\}.
```

Its probability is at least one half, sufficient for $`|E|\ge2^{0.99pq}`$
by $`pq\ge100`$. Each residual on it is at most $`tqp`$. For the query
estimate in part 2 require also $`\mathbb E_E R_{ij}\le p`$.
The expected number of exclusions due to this extra condition on kept
tuples is at most $`2tqd/p`$, since conditioning at most doubles each
nonnegative expectation.

For either part use $`K=K_1`$ or $`K=K_2`$ respectively. At a fixed
tuple under consideration let $`m_\ell=\mathbb E_E f_\ell`$ and
$`F_\ell=\max_E f_\ell`$. Retain active factors with $`F_\ell\gt0`$.
For each allowed pair and good subset write

```math
 \beta_\ell(S)=m_\ell b_\ell(i,S,j)/p,\qquad
 \sum_\ell\beta_\ell(S)\le3,\qquad
 F_\ell b_\ell(i,S,j)/p\le B_0.
```

Take $`B_0=2`$ in part 1 and $`B_0=tq+2`$ in part 2. These estimates
follow by averaging the identity and by evaluating it at a maximizing
sign for that one factor. All terms on the left are nonnegative.
The signed shift in part 2 is bounded above by the residual in both uses.

## 2. Two elementary facts about conditioned signs

Let $x$ be uniform on a nonempty subset of a sign cube with probability
$`\alpha`$ in the full cube. Expose coordinates in any fixed order. Write
$`\mu_a=\mathbb E[x_a\mid x_{\lt a}]`$ and $`\xi_a=x_a-\mu_a`$.
The innovations are centered and pairwise orthogonal in mean square.
Two bounds used below are

```math
 \sum_a\mathbb E\mu_a^2\le2\ln(1/\alpha),\qquad
 \mathbb E\exp(u^\top\xi)\le\exp(\|u\|^2/2).
```

For the first, define the predictors arbitrarily on missing prefixes and
run them on fresh fair signs. The exponential of
$`\sum_a(\mu_a x_a-\mu_a^2/2)`$ has fair expectation at most one by
successive conditioning. On the subset its conditional expectation is at
most $`1/\alpha`$. Jensen and $`\mathbb E\mu_a x_a=\mathbb E\mu_a^2`$
give the bound. For the second, condition from the last coordinate
backwards. Each centered conditional variable lies in an interval of
length two. Its log moment generating function and first derivative
vanish at zero, and its second derivative is a tilted variance at most
one by the squared distance to the midpoint. This also proves the fair
one-coordinate estimate just used.

For a block of $p$ positions form the matrix
$`C_{ab}=\mathbb E[\xi_a x_b]`$ on that block. The diagonal is
$`1-\mathbb E\mu_a^2`$. Each column has squared norm at most one.
Indeed for any scalar $z$ put $`c_a=\mathbb E\xi_a z`$. Expanding
$`\mathbb E(z-\sum_a c_a\xi_a)^2\ge0`$ and using orthogonality and
$`\mathbb E\xi_a^2\le1`$ gives $`\sum_a c_a^2\le\mathbb E z^2`$.
Thus, with the Frobenius norm,

```math
 \|C\|_F^2\le p,\qquad
 \|C-I\|_F^2\le2(p-\mathop{\mathrm{tr}}\nolimits C).
```

Apply this to the whole sign cell $E$, taking one block $`C_j`$ per
right label. The total trace deficit is at most $`0.02(\ln2)pq`$.
The total squared deviation from identity is at most twice that.
Consequently at least half the columns have
$`\|C_j-I\|_F^2\le p/16`$, since $`0.04\ln2\lt1/32`$.

## 3. A query lower bound without rounding real coefficients

For each active factor take the full vector
$`v_\ell=\mathbb E_E[f_\ell\xi]/m_\ell`$. Jensen under the density
$`f_\ell/m_\ell`$ and the exponential estimate give

```math
 u^\top v_\ell\le\ln(F_\ell/m_\ell)+\|u\|^2/2 .
```

Set $`u=v_\ell`$. Call a factor heavy if
$`m_\ell/F_\ell\ge e^{-K}`$, so its full norm is at most
$`T=\sqrt{2K}`$. Write $`v_\ell^j`$ for its block on column $j$.
Use the parameters

```math
 \tau=\frac{\delta}{128\sqrt K},\qquad
 H=\frac{2K}{\tau^2}=\frac{2^{15}K^2}{\delta^2},\qquad
 k=\left\lfloor\frac p{256K}\right\rfloor .
```

Call a heavy factor informative at $j$ if $`\|v_\ell^j\|\ge\tau`$.
Each factor is informative at most $H$ times. For part 1 use all columns
passing Section 2. For part 2 also require at most $`L=4rH/q`$
informative factors at the column, leaving at least $`q/4`$ columns.
Here we will count only informative terms with

```math
 \beta_\ell(S)\ge\gamma=\frac{\delta}{64KL}
                  =\frac{q\delta^3}{2^{23}rK^3}.
```

In part 1 count every informative term with positive coefficient.
Write $`\mathcal L(S)`$ for the resulting list of indices, ignoring bad
queries. At an eligible pair the list on good queries has expected size
at least $`p/(1024K)`$ under a uniform subset, counting bad queries as zero.

**Proof of the list bound.** Correlate the identity from Section 1
with $`\xi^j/p`$. Put $`s=2\mathbf1_S-\mathbf1`$. For a vector $h$
independent of $S$ this gives

```math
 h+\frac{\delta}{2p}C_j s=\sum_\ell\beta_\ell(S)v_\ell^j .
```

The vector $h$ includes the all-ones part from converting the indicator
to signs, and in part 2 also the correlation of the signed shift.
No restriction on its magnitude is needed.

Suppose at least half of all subsets are good with list size at most $k$.
Sorted index lists padded by zeros use at most $`(r+1)^k`$ possibilities.
One fixed list then occurs on a family of probability at least
$`1/(2(r+1)^k)`$. On this family take uniform query signs $s$ and form
their own innovations $`\eta`$ as in Section 2. Write
$`B=\mathbb E[\eta s^\top]`$. Since $`\ln(r+1)\le K`$, we have

```math
 \|B\|_F^2\le p,\qquad
 \mathop{\mathrm{tr}}\nolimits B\ge p-2(\ln2+p/256)\ge3p/5
```

using $`p\ge4`$. Let $`P_0`$ be orthogonal projection onto the span of the
listed vectors $`v_\ell^j`$ and set $`R=I-P_0`$. This costs rank at most
$k$ regardless of coefficient precision or singularity. With
$`\langle\cdot,\cdot\rangle_F`$ denoting entrywise pairing,

```math
 \begin{aligned}
 \mathbb E[\eta^\top R C_j s]
 &=\langle B,I-P_0+R(C_j-I)\rangle_F\\[0pt]
 &\ge 3p/5-\sqrt p\big(\sqrt{k}+\sqrt{p/16}\big)\ge p/4 .
 \end{aligned}
```

Indeed $`\|P_0\|_F^2\le k\le p/256`$ and projection cannot increase column
norms. Thus after applying $`\eta^\top R`$ and averaging, the left side of
the query identity is at least $`\delta/8`$. The term with $h$ has zero
expectation. Every listed term on the right vanishes pointwise.

For the other heavy directions let $Z$ be the maximum of
$`|\eta^\top R v_\ell^j|/\|v_\ell^j\|`$, with zero for a zero block
or absent factor. These are fixed directions on the family. Taking both
signs, their exponential moments at $T$ are each at most $`e^K`$. Hence
$`\exp(T\mathbb E Z)\le2r e^K\le e^{2K}`$ and $`\mathbb E Z\le T`$.
The following three estimates allow all weights to depend on the query.

* For factors below the heavy cutoff, the total weight is at most
  $`rB_0e^{-K}`$. Both $`\|\eta\|`$ and $`\|v_\ell^j\|`$ are at most
  $`2\sqrt p`$ even without the moment estimate. Their total absolute
  contribution is at most $`4prB_0e^{-K}\le\delta/512`$.
* Heavy factors below the norm threshold cost at most $`3\tau Z`$,
  with mean at most $`3\delta/64`$.
* In part 2 the unlisted informative terms have total weight at most
  $`L\gamma`$, so their cost is at most $`L\gamma TZ`$ with mean
  at most $`\delta/32`$. In part 1 this contribution is zero.

Their sum is strictly less than $`\delta/8`$, a contradiction. Thus more
than a quarter of all subsets are good with list size greater than $k$,
which proves the asserted expectation even for $`k=0`$.

## 4. Share one factor across the right labels

Sample each $`A_i`$ independently, half the time empty and half the time
a uniform subset. In part 1 this is just a counting device. In part 2
it is the stated law. At each active factor use the set of pairs $`(i,S)`$
specified below. Use the empty set for inactive factors and discarded tuples.

* For part 1 include the pair if some $`g_\ell(i,S,j,z_A)`$ is positive.
* For part 2 include it if
  $`m_\ell\max_j b_{\ell,A}(i,S,j)\ge p\gamma`$.

Call the set $`B_{\ell,A}`$. Its mass $`U_\ell`$ is the sum over $i$ of
the uniform subset probabilities of membership. Its hit count $`J_\ell`$
is the number of $i$ with $`(i,A_i)\in B_{\ell,A}`$. Write
$`U=\sum_\ell\mathbb E U_\ell`$ and $`J=\sum_\ell\mathbb E J_\ell`$.
Let $m$ be the expected number of eligible pairs of selectors and right
labels and $C$ the expected total of their list sizes under a uniform
subset. The same random subset can be used for every pair by linearity
of expectation. At fixed $`A,i,S`$ each listed index forces membership
and can be used at most $H$ times. Thus

```math
 \frac{pm}{1024 K}\le C\le H U .
```

In part 1, $`m\ge tq/4`$ by the empty selector and good column counts.
In part 2 the omissions in Section 1 give

```math
 m\ge(t/2-2td/p)q/4-2tqd/p\ge tq/16 .
```

There is no independence requirement between kept tuples, qualifying
columns and empty selectors in this estimate. The column guarantee holds
on every kept tuple.

### Part 1. Avoidance at exact ties

If a factor is active, choose one sign on its cell where the row value
is positive. Nonnegativity at the ties forces its column value to be zero
at every $`(i,A_i,j)`$, using that same translation. For any fixed binary
support array among the $`M_\ell`$ possibilities, let $`u_i`$ denote its
mass at selector $i$. The probability of avoiding all its hits is at most

```math
 \prod_i(1-u_i/2)\le\exp\left(-\tfrac12\sum_i u_i\right).
```

A tuple can pick its array adaptively, but any active choice has avoided
it. Bounding its exponential by the sum over all avoided arrays, with a
one for inactivity, gives
$`\exp(\mathbb E U_\ell/2)\le\mathbb E e^{U_\ell/2}\le1+M_\ell`$.
Thus $`U\le2\sum_\ell(1+\ln M_\ell)`$. Combining with Section 4 proves
the first verdict.

### Part 2. Adaptive thresholds and the diagonal

For a fixed factor, take the weak order of the original maxima of the
clipped entries over $j$ across all positions. All attainable sets for
one of the $`N_\ell`$ orders are nested.
A common threshold for all positions preserves ties, and multiplying by
one nonnegative row mean preserves this nesting. For a **fixed** set
$B$ let $`U(B)`$ denote its mass and $`J(B)`$ its sampled hit count.
At selector $i$ the hit probability is at least half its uniform mass
$`u_i`$. Independence gives

```math
 \mathbb E e^{-J(B)}
 \le\prod_i (1-(1-e^{-1})u_i/2)\le e^{-U(B)/4}.
```

For each weak order and integer $`a\ge0`$ take the smallest attainable set
of that order with mass at least $`8a`$. Skip empty families. This set
is fixed before sampling and has the preceding moment at most $`e^{-2a}`$.
If the realized set has $`a=\lfloor U_\ell/8\rfloor`$, it contains the
chosen set for its order and bin. Its hit count is therefore at least
the chosen set's count. Summing over the possible orders and bins gives

```math
 \mathbb E\exp(U_\ell/8-J_\ell)
 \le N_\ell\sum_{a\ge0}\exp(a+1-2a)\le e^2 N_\ell .
```

Jensen gives $`U\le16\sum_\ell(1+\ln N_\ell)+8J`$.
Every hit at a kept tuple has some witnessing $j$ with
$`m_\ell b_{\ell,A}(i,A_i,j)\ge p\gamma`$. Those witnesses may differ
by factor. Summing the entire nonnegative diagonal bounds their cost
by $`\sum_{i,j}\mathbb E_E R_{ij}`$. The cell has probability at least
one half, giving

```math
 J\le\frac{2tqd}{p\gamma}
 =2^{24}\frac{trK^3d}{p\delta^3}.
```

Now Section 4 gives $`\delta^2tpq\le2^{29}K^3U`$.
The last two upper bounds on $U$ and $J$ prove the second verdict.

## Audit of the pinned arguments

**For (20).** The repeated endpoint assignment in
[variation.md, equations (1) and (2)](../dense-mixtures/variation.md)
gives the score of this assignment. The parent's sign innovations make
the within-column matrix upper triangular because earlier signs are
measurable in the past. The total trace deficit bounds the number of
diagonal entries below one half by less than $`pq/16`$. More than half
the columns have at most $`p/8`$ bad positions.

I checked the parent's separate precision argument. With its smaller
norm threshold $`\delta/(65536\sqrt K)`$, the sampling error for mass
two is at most $`\delta/(1024\sqrt p)`$ from
$`k\ge p/(512K)`$ when $`k\ge1`$. For $`k=0`$ the same bound follows
by taking zero and using $`p\lt256K`$. The light and rounding errors
fit the stated total $`\delta/(64\sqrt p)`$. At most $`p/256`$ entries
can then have error at least $`\delta/(4p)`$. Recording their positions
and bits, and the bad diagonal bits, costs at most $`2^{p/4}`$
possibilities by the binomial bound in (24). Strictly smaller errors
elsewhere let one recover bits backwards after subtracting known later
entries. No triangular inverse norm is assumed.

**For (25).** After clipping, the signed shift in (27) can be subtracted
using the cell and pair alone. With the parent's parameters, mass three
in the weak directions costs at most $`\delta/(512\sqrt p)`$.
The extra sample list for small informative coefficients has error
bounded by

```math
 \frac{\delta}{2^{18}K}\sqrt{\frac{2K}{\max(1,k)}}
 \le\frac{\delta}{8192\sqrt p}.
```

For rounding coefficients up to three, the bound
$`1+r(1+12288p^2\sqrt{2K}/\delta)\le e^{5K}`$ follows, for example,
from $`\sqrt{2K}\le e^K`$ and $`e^K\ge4096rp/\delta`$. Even with the
second sample list $`7Kk+(\ln 2)p/4\le(\ln 2)p/2`$. Removing the
exceptional quarter therefore still leaves probability at least one
half for $`p\ge4`$. The parent's integrated tail estimate also holds.
The least upper set reaching the specified mass is chosen before the
tuple, and $`1/4-(1-e^{-1})/2\le-1/16`$. Ties do not add levels.
I found no failed premise in either assigned argument.

## Adverse case and remaining gap

The three-quarter exception can remove every one-bit addition. For
$`t=1,p=5,q=20,\delta=1/2,Q=\{0\}`$ start with one factor per price
row, with a row indicator and the full row slack on columns. For each
empty-set row split that indicator into two copies. For each right label
choose 24 good subsets, excluding the empty set, all five singletons
and two further subsets. Rotate those extra exclusions so the intersection
of the 20 good families is empty.

On the tested words give the first copy half a unit on the designated
good subsets and zero elsewhere. The second takes the remaining slack.
On other words give the second copy all the slack. This is nonnegative
since every designated subset has size at least two. The word determines
the right label on the tested columns. For the empty tuple set the first
copies' offsets to one half, with all others zero. At other tuples use
zero offsets. Then $`d=0`$, the shift at the empty tuple is $`-1/2`$,
and no subset is good for every right label. This confirms why a proof
requiring common good queries would fail.

Both conclusions concern the specified factorization. They leave open
a lower bound when the first hypothesis fails and large residuals or
many weak orders can pay for the second inequality. One follow-up would
test whether a width-preserving change of factors can force either small
mean residual or a bound on the weak orders. An immediate control is to
split a constant payment across two complementary column supports and
check its restoration by merging identical row factors.

## Dependencies and prior work

The derivation uses finite averaging, elementary exponential inequalities
proved above, and standard real linear algebra. The following are comparisons.

* [Clifford, Grønlund and Larsen, v1, Theorem 3](https://arxiv.org/pdf/1504.01836v1#page=8)
  (April 2015, [FOCS](https://doi.org/10.1109/FOCS.2015.71)) bound probes
  for matrix-vector multiplication over a finite field with bounded cell
  sizes. Here entries of the dictionary are unrestricted real functions.
  Positivity controls the coefficients used at one observation.
* [Brugger, v2, Theorem 3](https://arxiv.org/pdf/1911.01541v2#page=7)
  (May 2020, [journal](https://doi.org/10.1016/j.orl.2021.11.006))
  bounds the hyperplane separation value by four for the specified
  slack matrix of one weighted graphical zonotope. The present lower
  bounds use a common representation across many weight matrices.
* [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 5](https://arxiv.org/pdf/1204.0957v3#page=16)
  (May 2014, [journal](https://doi.org/10.1287/moor.2014.0694))
  give nonnegative rank bounds for shifted unique disjointness with
  prescribed entries. Here the signed shift after clipping can depend on
  the entire sign input and the selector and right label. It disappears
  in the second conditioning because it is fixed across the queries.

I searched the shared index and semantic history for repeated selectors,
simultaneous slack, entropy and sparse sign factorizations, and searched
the academic index and current public sources for matrix-vector and
nonnegative rank lower bounds. The local layers included S2AG CS v2
of November 10, 2026 (both endpoints in CS, citing years from 2020 and
abstracts from 2018), the July 2026 Crossref matches and arXiv release
316 with updates through December 29. I sampled both citation directions
under the preprint and published identifiers above. Outgoing coverage was
sparse, the Brugger journal identifier lacked a resolved S2AG record, and
text and citation requests remained pending. I used the linked primary
texts to check the comparisons. No direct implication was located.
**Priority is open.**

## Verification

[Exact tests](checks.py) passed 34,479 square-free readouts including
$`q=1`$ and extreme contrasts, and 20,480 clipped queries for the adverse
case. The projection tests used all 163 subsets of at least half the
three-sign cube, padded with independent coordinates. They gave 86 distinct
cross moments and 79,707 projection checks counting multiplicity. The
threshold tests used 65,536 weighted tuples, choosing the worst level
and order after seeing the tuple. They use rational bounds on exponentials.
I also replayed the parent's `contrast_check.py` and the two declarations
in `Contrast.lean` from the pinned bytes.

The four new Lean 4.19.0 files check 20 declarations. Every printed axiom
list in the replay, including the two parent declarations, used only
`propext`, `Classical.choice` and `Quot.sound`.

| File | Formal coverage |
|---|---|
| [Projection.lean](Projection.lean) | Bessel estimate with possibly zero innovations, Frobenius error and the surviving pairing from the projection energy bounds |
| [Envelope.lean](Envelope.lean) | Exponential estimate for a finite maximum from directional moments, and contradiction from the residual budgets with query-dependent coefficients |
| [Levels.lean](Levels.lean) | Nesting with ties, independent product estimate, selection of the smallest qualifying set and the adaptive exponential moment |
| [Counts.lean](Counts.lean) | Column and query losses, eligible pairs, charging hits, reuse, and both final constants |

The exposure of bits, moment hypotheses, orthogonal projector construction,
query classification, probabilistic reductions and assembly were checked
by hand. The formal coverage is partial.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-dense
python3 -B "$d/checks.py"
for f in Projection Envelope Levels Counts; do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean") || exit 1
done
rev=663628d156324a360a8616f0441af114a80999f9
parent="${d%/*}/dense-mixtures"
git show "$rev:$parent/contrast_check.py" | python3 -B -
git show "$rev:$parent/Contrast.lean" | (cd lean && \
  LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin)
```
