# A no-winner test determined by covered moments

The [earlier mixture ceiling (32)](../ge-order-scales/local.md) at `a969b73a9fd97699e123f2f2761f01ef8f2c5132` uses a precise cutoff of the comparison characters. Here we change the test. We fix the **covered marginals** and put **no conditions on higher moments**. Only one block size and one row budget are needed. The particular choice of the free coefficients *inside* the rank construction matters.

## Block and observables

Use [Potechin and Zhang, Definitions 5–9 and 30](https://doi.org/10.4230/LIPIcs.ICALP.2024.117). On a tournament on $n$ labels a source beats all others. A triangle is a directed cycle of length three. A refinement of either fixes all of its comparisons and any additional literals, with both polarities allowed. On each finite signed measure write expectations for signed sums. No probabilistic conditioning on a signed event of unknown mass is used.

Take integer $k$ and widths $`b_i=2^{k-i}b_k`$ for $0\le i\le k$, with $`b_k\ge2`$ and $`m\ge b_0-1`$. Use the [successive-difference arrays](../ge-order-peak/gaps.md) at `ffb7bca10aa3c29627448797b188afc22fe01e07`. For a marking $A$ of $i\le k$ labels, give a permutation of the $m$ labels weight $`w_i/m!`$ indexed by the increasing list of their zero-based ranks, and read comparisons in that order. Call the signed law $`\lambda_A`$. We recall the precise prescription.

* The ordinary gap polynomial $`P_i`$ has coefficient $`w_i`$ for each vector of gap lengths, the numbers of unmarked labels before, between and after the marked positions. Put $`P_0(z)=z_0^m`$ and substitute $`z_j=y_0+\cdots+y_j`$ to get $`Q_i`$.
* In the $y$ coordinates use the coefficients of the divided difference
```math
\frac{P_{i-1}(z\text{ omitting }z_{\ell-1})-
P_{i-1}(z\text{ omitting }z_\ell)}{z_\ell-z_{\ell-1}}
```
whenever the exponent of $`y_\ell`$ is less than $`b_i`$, $1\le\ell\le i$. Set all coefficients with **every** such exponent at least $`b_i`$ to zero. We call this the canonical choice.

These prescriptions agree on overlaps by the [adjacent and disjoint split calculation](../ge-order-peak/gaps.md#compatibility), using only $`b_{i-1}=2b_i`$. The initial exponent of $`y_0`$ is at least $`b_0-1`$ and decreases by at most $`b_i`$ in a retained split at level $i$. Thus the first rank is at least $`b_i-1\ge1`$ on the support for $i\gt0$. The same congruence proof gives the insertion rule on each full gap $I$ between a retained tuple $R$ of $i-1$ ranks,

```math
\sum_{x\in I}w_i(R\cup\{x\})f(x)=
w_{i-1}(R)\sum_{x\in I}f(x)\qquad(\deg f\lt b_i).
\qquad (1)
```

An admissible completion is any signed measure $\mu$ on tournaments on $m$ labels agreeing with $`\lambda_A`$ on each event fixed by comparisons incident to $A$, simultaneously for all $`|A|\le k`$. Equivalently this fixes products of edge signs having vertex cover number at most $k$. The other products are arbitrary.

For existence, the [shared comparison argument](../../reports/2026-12-26-050558-row-covers.md#agreement-on-shared-comparisons) at `acb5817c2d2818bc8bedafd2ea5b4e2fceb60efb` applies to these widths. For two covers with $c$ common labels, fix the common rows and also the order within each of their gaps of the other labels in the union. This determines every common comparison. Sum out the exclusive marked ranks on either side. With $v\ge1$ such ranks remaining, the placement polynomial has degree at most $2(k-c)-v$, by counting the other slots with binomials and allowing one degree for each previous summation. This is less than $`v b_{c+v}`$ since $`b_{c+v}\ge 2^{k-c-v+1}`$. For each monomial apply (1) first to a rank of exponent less than $`b_{c+v}`$. Summing over its gap raises the degree by at most one. Both sides reduce to the common marking. The empty observation has mass one. Orthogonality of comparison characters now allows arbitrary real values on uncovered products. In particular invariant completions exist.

Delete every tournament with a source to obtain $\nu$. For $`|A|\le k-1`$ the deleted part on any event in these rows is zero. Indeed intersect with the full source star at each possible center $v$. The intersection is measured by $`\lambda_{A\cup\{v\}}`$, where that center cannot be first. The stars are disjoint. Thus $\nu$ has mass one and all the claimed marginals through $k-1$. This exact argument needs no variation bound on $\mu$.

## Moments of disjoint stars

Let $i$ labeled centers beat respectively $`h_1,\ldots,h_i`$ specified leaves with all stars vertex disjoint. Allow empty stars. Denote their joint indicator by $U$. For a fixed order $\pi$ of the centers its contribution under the row law is
```math
d_i(\alpha)=[y^\alpha]Q_i\,\frac{\prod_{j=0}^i\alpha_j!}{m!},
\quad
\alpha_\ell=h_{\pi(\ell)}\ (\ell\ge1),\quad
\alpha_0=m-i-\sum_{\ell=1}^i h_\ell .
\qquad (2)
```
Indeed $`y_\ell`$ in a gap factor assigns the corresponding slot to a leaf of the center in position $\ell$, which must precede the slot. The unrestricted labels use $`y_0`$. Assigning distinct labels to those slots gives the factorials. The [normalized recurrence](../../reports/2026-12-26-053558-truncated-mass.md#normalized-coefficients) at `b121d45f6e3cbf2fb67337acb04b9c3c9828c431` gives $`|d_i|\le2^i`$. For a prescribed entry multiply by $`\alpha_\ell+1`$ to obtain the difference of the preceding two normalized entries with $`\alpha_\ell+1`$ merged left or right, omitting the right term at the end. This follows by canceling the binomial against the factorials in (2). The free entries vanish and $`d_0=1`$.

For $i\le k-1$ it follows that

1. $`|\nu(U)|\le i!\,2^i`$ for all counts.
2. $\nu(U)=0$ when all $`h_\ell\ge b_i`$, by the canonical choice.
3. $`\nu(U)=\prod_\ell(1+h_\ell)^{-1}`$ when $`i+\sum_\ell h_\ell\le i b_i`$.

For the third assertion use the [order agreement argument](../ge-order-scales/response.md#agreement-with-the-uniform-order) at `680d25fb05a7ab37c2d168c061f4f6d5e80a43cf`. For $a$ labels in a specified relative order including the centers, slot counts have degree $a-i$. With $v$ live marked ranks the degree is at most $`a-v\lt v b_v`$ since $`v b_v\ge i b_i`$. Monomial elimination by (1) gives the uniform order law. Disjoint relative orders are then independent.

A further useful equality has **no total count restriction**. If one center has $`h_\ell\lt b_i`$, its row can be forgotten and the corresponding factor $`1/(1+h_\ell)`$ taken out. Indeed fix the other marked ranks and gaps of all other labels, including the gap of this center. Count the slots of its own leaves on the required side in that gap as a polynomial of degree at most $`h_\ell`$ in its rank. All other stars are fixed by these data. Apply (1). Under the remaining marking the center and its leaves are exchangeable even with all other stars fixed, so each is equally likely in the signed sum to be first in this group.

## The test

Let $t\ge1$ and $s=t+1\le k-1$, $`b=b_s\ge4`$. Fix $t$ disjoint stars as above with $`H=\sum h_i`$. Separately choose $r\ge1$ labels $S$ outside these stars. Write $F(S)$ for the indicator that the induced tournament on $S$ has no winner. Set $F(\varnothing)=0$. On a nonempty set,
```math
F(S)=1-\sum_{v\in S}\prod_{w\in S\setminus\{v\}}1_{\{v\to w\}} .
\qquad (3)
```
Each product multiplied by $U$ uses only $t+1$ rows, regardless of $r$. Define $D=\nu(U F(S))$.

* For $1\le r\le b$, $D=0$ with no restriction on $H$. Forget the last center in each summand of (3). It wins $r-1\lt b$ comparisons, contributing $\nu(U)/r$.
* If $H+r-1\le7tb/4$, then
```math
D=\begin{cases}
\displaystyle\prod_{i=1}^t(1+h_i)^{-1},
   & r\ge b+1\text{ and }\min_i h_i\ge b,\\[0pt]
0,&\text{otherwise}.
\end{cases}
\qquad (4)
```
Indeed $`t+H+r-1\le2tb=t b_t`$, so the $t$ old stars alone have their uniform value. If all $s$ counts reach $b$, each new term vanishes. Otherwise forget a center of count below $b$ and use uniform agreement for the $t$ remaining stars. This gives the uniform value of the $s$ stars and cancels the first term of (3).
* For every size and count vector,
```math
|D|\le (1+r)2^s s! .
\qquad (5)
```
This follows by expanding (3) and applying (2). In particular exceptional leaf counts can be bounded without inspecting any higher moment.

## Placement

Place $\nu$ on a uniform $m$-subset $B$ of $n$ labels and let the block beat a transitive tail, writing $Y$ for the resulting functional. The argument works for each assignment of the block labels to the selected positions and each order of the tail chosen independently of the internal tournament given $B$. Take $t$ named centers and an additional fixed set $S$ of $b+1$ labels. Choose disjoint leaves among the rest, independently of $B$. Test $U F(S)$.

For a fixed placement $F(S)$ reduces to $F(S\cap B)$, including when the intersection is empty, since the tail is transitive. An outside center cannot have a selected leaf. Reject that case and check any remaining tail comparisons. For the centers inside the block count only their selected leaves. If there are $u\lt t$ such centers then the new winner in (3) has at most $b$ leaves, strictly below $`b_{u+1}\ge 2b`$, so its row can be forgotten and the whole response is zero. If $u=t$ and any member of $S$ is missing, the response is also zero by the first case above. Thus with $`(m)_a`$ denoting a falling factorial,

```math
Y(U F(S))=\frac{(m)_{t+b+1}}{(n)_{t+b+1}}\,
\mathbb E[D\mid \text{all named centers and all of }S\text{ selected}].
\qquad (6)
```

Only the ordinary random placement and any random leaf allocation are averaged on the right. On this event every required win against a tail label holds. This identity gives an observable whose value is unchanged by *every* choice of the uncovered moments, even if their magnitudes are arbitrarily large. The next step is to price it by actual triangle refinements.
