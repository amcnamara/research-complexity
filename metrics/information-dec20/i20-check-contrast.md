# Independent verification of the overlapping witness bound

CHECK · `i20-check-contrast` · 20 December 2026. I confirm the
[transfer](i20-depend-contrast.md) at `be749de2c` using the
[product check](i20-check-order.md) at `2fb479df9`. Before opening
the transfer I had seen the product premise, headings and board and
author summaries. The alternatives were adaptive signs invalidated
by restriction, hub cancellations for unequal alphabets, mask
averaging under the wrong measure and failure at zero proposal mass
or at the TV threshold. The argument below uses one centered grid
function for all signed faces at a hub. It concerns full exterior
certificates. Coarser observations are outside this check.

## Statement checked

Take a positive law $P$ on finite visible sites of alphabet sizes
$`q_j\le q`$. Use $K$ visible components in $Q$, one mixture label
and no additional hidden sites. Each component is a normalized
product of factors of arity at most $`d-1`$, with $`d\ge2`$ fixed.
Nonnegative factors and limits are allowed. The score also works
for factors of arbitrary arity missing a whole color under a common
coloring when only supports using all $d$ colors are counted.

For each distinct $d$-site support $B$ let $`h_B(x)`$ be the smallest
number of **outside** coordinates whose values at $x$ guarantee
both of the following throughout that cylinder.

* Every atom of the conditional law on $B$ given all other sites
  is at least $`s\gt0`$.
* One fixed binary face with one fixed orientation has alternating
  natural log contrast at least $`g\gt0`$ on each of those rows.

Set the length to infinity if impossible. For $`0\lt p\lt1`$ put
$`Z(x)=\sum_B p^d(1-p)^{h_B(x)}`$, taking infinite lengths to
contribute zero. There are uniform constants $`C\ge1,c\gt0`$
depending only on $`q,d,s,g`$ such that

```math
\sum_x\sqrt{P(x)Q(x)}\exp(c Z(x))\le C\sqrt K .
```

## Disjoint sections

Here is a constants check extending the
[triple review](i20-check-orientation.md). For $r$ disjoint blocks
covering the current section assume one signed face per block works
throughout. Take a single competitor $R$ and normalized geometric
mean $`\mu`$. The divergence sum to $P,R$ equals minus twice log
affinity. Assume it is at most $`\eta\beta r/2`$.

Write $`b_j`$ for average entropy in nats of $j$ uniformly selected
blocks under $`\mu`$. For $m$ retained blocks the conditional entropy
given the others averages $`f_m=b_r-b_{r-m}`$. The sum of individual
entropies given that same exterior averages
$`m(f_m-f_{m-1})`$. The excess per block is therefore
$`(m-1)(f_m/m-f_{m-1}/(m-1))`$. Divide by $`m-1`$ and sum from
$`\lceil\beta r\rceil`$ to $r$ for large $r$. The sum is at most
$`d\log q`$. With $`\log(1/\beta)\gt2d\log(q)/\eta`$, some
$`m\ge\beta r`$ has excess per block at most $`\eta/2`$.
The conditional divergence chain rule gives one set and exterior
$z$ with total cost at most $`\eta m`$ from the conditioned
geometric mean $M$ to the three laws $`P_z,R_z,U`$, where $U$ is
the product of the block marginals of $M$. Only exteriors with
positive geometric weight enter.

Put $`L=\log(1/s)`$. The log target on this section has oscillation
at most $L$ for a one-block change. As in the earlier exponential
moment check, exposing the independent blocks under $U$ gives

```math
\mathbb E_M\log P_z-\mathbb E_U\log P_z \le D(M\Vert U)/a+maL^2/8 \qquad(a\gt0).
```

This uses the centered range bound on each martingale increment
and nonnegativity of divergence to the tilted product reference.
Minimizing and using $`H(U)\ge H(M)`$ gives
$`D(U\Vert P_z)\le m\zeta`$ for $`\zeta=\eta+L\sqrt{\eta/2}`$.
Each block marginal with an atom below $`s/2`$ costs at least
$`s^2/2`$ by the chain rule and binary Pinsker, as partial
conditionals average full rows.

On any remaining marginal $u$ with oriented contrast below $`g/2`$,
shift by $`t\sigma`$, the signed face vector times
$`t=\min(s/4,sg/(8\cdot2^d))`$. The entropy loss is at most
$`tg/2+2^{d+1}t^2/s\le3tg/4`$ by bounding the divergence of the
shifted row to $u$ by its chi-square divergence. Replacing these
marginals in sequence raises expected log target by at least $tg$
per change since the signed face works for *all* completions,
including under the changed measure. Thus each replacement spends
at least $`tg/4`$ of the original divergence. If
$`\zeta\le\min(s^2/8,tg/16)`$, at least half the original marginals
pass both tests.

Condition on all failed blocks. For each positive competitor section,
the retained product is unchanged and all factors retain their scope
bounds. The verified product exponent per retained block is
$`c_*=s(1-1/\cosh(g/4))/(4\cdot2^d)`$. Summing sectional affinities
with geometric marginal weights gives
$`\mathcal A(U,R_z)\le e^{-c_*m/2}`$. The two divergences from $M$
to these laws sum to at least $`c_*m`$, contradicting
$`\eta\lt c_*/2`$. Choose $`\eta`$ first and then $`\beta`$.
This yields $`C e^{-c_1r}`$ with $`c_1=\eta\beta/4`$ after increasing
$C$ for bounded sizes. Null sections carry zero weight. Conditioning
limits at positive mass is continuous.

## Hub packing without grouping by letters

For a fixed free set $S$ and pinned complement $z$, call a support
inside $S$ exposed if it has a common witness throughout the cell.
Choose one such face per exposed support by a fixed order.
For a free site $v$ in at least one exposed support, let $F$ be
the log mass on the free grid minus the midpoint of its range over
the values of $v$ at fixed other sites. A single incident support
gives $`|F|\le L/2`$ by taking ratios in a full conditional row.
Use **uniform** independent letters in the grid inner product.

For each exposed support containing $v$, take the product $`G_B`$
of centered unit functions $`\sqrt{q_j/2}(\mathbf1_{a_j}-\mathbf1_{b_j})`$
at its sites, using the selected ordered pairs. Distinct supports
give orthogonal vectors by integrating at a site in their symmetric
difference. The midpoint term vanishes on integrating at $v$, and
the log conditional normalizer vanishes in the mixed difference.
Hence

```math
\langle F,G_B\rangle\ge g\prod_{j\in B}(2q_j)^{-1/2},\qquad \sum_{B\ni v}\langle F,G_B\rangle^2\le L^2/4 .
```

In particular the exposed incidence is at most
$`L^2(2q)^d/(4g^2)`$, within the parent's $`D_0`$. The argument
allows different hub letters on different supports. For
$`a(S,z)`$ exposed supports, greedy selection keeps at least
$`a(S,z)/(dD_0)`$ disjoint ones. Fixing the remaining free sites
cannot invalidate these certificates. Summing conditional bounds
with geometric weights gives the original cell an affinity at most
$`C e^{-c a(S,z)}`$ with $`c=c_1/(dD_0)`$.

## Which average, and which mass threshold?

At fixed word $x$, choose one shortest certificate per eligible
support. Free each site independently with probability $p$. That
support is exposed whenever all its sites are free and all certificate
sites pinned. This has probability $`p^d(1-p)^{h_B(x)}`$. The events
may coincide. Summing their probabilities gives
$`Z(x)\le\mathbb E_S a(S,x_{S^c})`$. This lower estimate is the only
use of a word-dependent choice. Disjoint packing for a given cell
uses the pinned data alone.

For each mask, multiply each cell's bound by the canceling
exponential and by $`\sqrt{P(z)R(z)}`$. Summing costs at most $C$
by Cauchy–Schwarz, with zero wherever a proposal section is absent.
Average with respect to the **same** mask law for every word.
At each word, the tangent inequality for the exponential bounds
$`e^{cZ(x)}`$ by this averaged exponential. This argument is
[formalized](i20-check-contrast.lean). Summing component bounds
with square-root mixture weights costs at most $`\sqrt K`$.
No posterior access to the mask is required.

If $`P(Z\ge m)=\theta`$, the overlap outside this event is at most
$`1-\theta`$, and inside at most $`C\sqrt K e^{-cm}`$. Thus for
TV at most $`\epsilon\lt\theta`$ one needs
$`K\ge e^{2cm}(\theta-\epsilon)^2/C^2`$. For KL the weighted
inequality gives by Jensen under $P$

```math
\log\sum_x P(x)^2/Q(x)\ge D(P\Vert Q)\ge2c\,\mathbb E_P Z-\log K-2\log C.
```

Missing support makes both costs infinite. These two inequalities
use just an expectation. For the parent's visible
gate with active probability $`\theta`$, the uniform-word competitor
with the correct independent gate has TV exactly $`\theta`$ times
the distance between the active law and uniform. For fixed nonzero
parity bias, the two parity-count laws separate by the law of
large numbers. This tends to $`\theta`$ from below. Thus even
equality at the TV threshold may allow one component.

The bounded-degree sufficient condition is consistent with this
argument. Every nonzero contrast requires a factor containing its
whole support. Its clique has a bounded neighborhood, certifying
the sampled exterior. Each vertex lies in at most
$`(D+1)\binom{D}{d-1}`$ such neighborhoods at maximum degree $D$.
On disjoint neighborhoods, each prescribed pattern of at most
$dD$ exterior letters has conditional probability at least
$`u^{dD}`$ under a single-site floor $u$, since previous tests
condition only on disjoint sites. Iterating the conditional Laplace
transform bound yields the binomial lower-tail estimate. This
hypothesis is separate from the main theorem. [Hamilton, Koehler
and Moitra, Theorem 4.6](https://arxiv.org/pdf/1705.11107#page=16)
bounds a local conditional information quantity for a neighborhood
under nonvanishing maximal interactions. No local-to-global
inference from that result is assumed.

## Verification and scope

The [exact replay](i20-check-contrast.py) uses a six-site grid of
sizes 3, 2, 3, 2, 2, 2 with integer energies in units of $`\log4`$.
It intersects the feasible signed faces over every completion. Two supports
have varying finite certificate lengths. There were 33 cases
where each completion passed but no common face worked, 42
negative orientations selected, 36 words with strict exposure
inequality and 324 null competitor sections. The integer test
uses a deliberately large exponential multiplier to check only
the Jensen step. The one-component example at gate mass 0.4 gave
TV about 0.39999017 on 256 blocks by exact binomial summation.

`ContrastReview.transfer` checks the full exponential mask
averaging from the pointwise score and per-mask bound, with
`propext`, `Classical.choice` and `Quot.sound`. Mathlib
`c44e0c8ee63ca166450922a373c7409c5d26b00b`, Lean 4.19.0.
Parent Python and Lean checks passed. Other proof steps are
handwritten. Reopen if certificates may see free values in the
sectional estimate, the floor is dropped, or the signed contrast
is only pointwise. No priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-contrast.py
file="$PWD/metrics/information-dec20/i20-check-contrast.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
