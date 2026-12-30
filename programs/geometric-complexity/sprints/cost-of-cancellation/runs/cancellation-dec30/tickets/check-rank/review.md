# Rank loss on the correlation polytope with equivariant row coefficients

**Confirmed.** This CHECK concerns only [inequality (13)](../broken-symmetry/circle.md)
of `broken-symmetry`, with the complete parent pinned at
`99aafda93981300a3951a9304f5c920f38526d2a`. I obtain the requested bound
by a swap argument that also removes the incident-sum cost in that proof.

Let $`n\ge16`$, $`D=n(n+1)/2`$ and $`X=C_n+H`$, where $`C_n`$ is the
convex hull of the singles and unordered pair products of $n$ bits, and
$H$ is any nonempty polytope in these coordinates. Assume a fixed
nonnegative representation on all prices and all vertices of $X$,

```math
 h_X(w)-w\cdot x=\sum_{j\in J} a_j(w) z_j(x)+F(w,x),\qquad
 a_{\sigma j}(\sigma w)=a_j(w).
```

Here $`S_n`$ acts by relabeling prices and by any action on $J$.
The action on prices and the one on slots are linked only by the
row coefficient identity.
The nonnegative remainder has ordinary real column rank $r$ on the
whole price domain. Assume $`|J|\lt\binom n3`$ and put
$`T=\lfloor |J|/\binom n2\rfloor`$. For integers $`m\ge3`$, $`d\ge2`$
and $`md\le n`$, the proof gives

```math
 \binom m2(d-1)^2
 \le r+m(d-1)^2 T
 \le r+m\big(d+(d-1)^2\big)T .
```

The two inequalities together give the [assigned statement](../../results/check-rank.json).
There is no requirement that $H$ or $X$ be symmetric, or that a rank
decomposition of $F$ be nonnegative.

## Review design and dependency

My prior exposure included small permutation orbits and two-block
contrasts in an earlier review of tree lifts, and slack and common
optimizer questions in this program. I first tested a grid with one bit
per group, fixed convex decompositions for the added points, and mixed
differences against an asymmetric summand. After reading the parent I
retained its distance prices and used individual swaps between two groups
in place of its conditional average over permutations fixing an edge.
The distinction matters because a slot can distinguish ordered placements.

**Established group input.** [Kaibel, Pashkovich and Theis, v3 of July 30,
2012, Lemma 20](https://arxiv.org/pdf/0911.3712v3#page=15)
([journal](https://doi.org/10.1137/110839813)) gives the following.
For $`1\le k\lt n/4`$, a subgroup of $`S_n`$ of index at most
$`\binom nk`$ contains all even permutations fixing pointwise a set of
at most $k$ labels. This is the only specialized theorem used.

Apply it at $`k=3`$ to each slot stabilizer, whose index is the orbit size.
Call such a set a support. For two supports of size at most three,
the alternating groups on their complements generate the alternating
group on the union of the complements. Indeed the complements share two
labels, and all three-cycles through those two and any other label in
the union are available. Conjugating one by another gives the cycles
through one common label and any two others, which generate the group.
The intersection is therefore also a support.

The least support among these small sets is unique and transported by
relabeling. Size three would give at least $`\binom n3`$ distinct images.
All slots consequently have support of size at most two. Denote by $O$
the set of orbits with support size two. Each such orbit meets every
unordered pair by transitivity, so $`|O|\le T`$. This counts an entire orbit only once,
even if it has several slots over a pair.

## 1. Fix the columns before changing the prices

Use $`s=md`$ labels in $m$ groups of size $d$, indexed cyclically. Let
$`\rho(i,j)`$ be the smaller cyclic distance between groups, and $`N_i`$
the number of selected bits in group $i$. Use the price $`w(t)`$ given by

```math
 -\sum_i(N_i-1)^2 + \sum_{i\lt j}t_{\rho(i,j)}N_iN_j,\qquad
 |t_h|\lt 1/(4D),\qquad 1\le h\le\lfloor m/2\rfloor ,
```

dropping constants and reducing squares of bits. Its single prices on
used labels are one, its internal pair prices are $`-2`$, and unused
labels have zero prices. The perturbation is bounded by $`1/4`$ on all
words, against a penalty gap of one. All words selecting one label in
each group maximize, and we fix unused bits to zero.

On some open ball in parameter space a fixed vertex $b$ of $H$ maximizes.
To see this, remove the finitely many proper tie hyperplanes between
distinct affine evaluations of vertices. Identical evaluations can stay
tied. Choose a base point $`t^0`$ and all steps
$`t^0+\epsilon e_h`$ inside this ball for a common $`\epsilon\gt0`$.
These are the only parameter values needed.

For every indicated word vector $y$, fix the point $`x=y+b`$.
If it is a nonvertex, fix one convex decomposition into vertices of
$X$ and use it on every row for both $z$ and $F$. The resulting columns
remain nonnegative, satisfy the same equation by affinity, and their
exceptional columns stay in the original span. At the base and step
prices every contribution vanishes individually by tightness. On their
translates we only use the equation. In particular $b$ need not maximize
at any of the swapped prices.

In each group mark a reference label. For every unordered pair of groups
and every choice of one nonreference label in each, form the four-column
difference varying those two choices against the references. Use signs
$`+1,-1,-1,+1`$ and fix all other groups at their references. The added
point cancels. The output change is a rectangle on exactly that pair
of groups, with zero row and column sums and a single nonzero
nonreference-by-nonreference entry. No singles or other pairs change.

Use the formal span $V$ of these differences. Its dimension is
$`M=\binom m2(d-1)^2`$ and the output map is injective by the stated
entries. Impose just one linear condition on changes $`\Delta`$,

```math
 K=\{\Delta\in V:\ \Delta F=0\ \text{as a function of all prices}\}.
```

It has codimension at most $r$. Thus for every $`\Delta\in K`$ and every
price $w$, taking that column change gives

```math
 w\cdot\Delta x+\sum_{j\in J}a_j(w)\Delta z_j=0 .
```

The support value cancels because the column weights sum to zero. The
same change works on all translated rows.

## 2. Identify the coefficients, including orientation and parity

At $`w(t)`$, for $`o\in O`$ the coefficient over an edge of two used
labels depends only on $o$ and the cyclic distance of their groups.
Write $`A_o(t)`$ at distance zero and $`C_{oh}(t)`$ at distance $h$
greater than zero.

Indeed, suppose $g$ carries one slot to another on such a placement of the
same type. Rotations and reflections of the circle can match the **ordered**
group placements. Within-group permutations then agree with $g$ on
each source label. The resulting permutation preserves the price. If its
parity differs from that of $g$, compose it with a transposition in a
group missing both target labels. This works even at $`m=3,d=2`$.
The corrected permutation $k$ has $`k^{-1}g`$ even and fixing the source
support pointwise, hence $k$ carries the slot to the same target as $g$.
Equivariance gives equality of the coefficients. For a slot seeing at
most one used label and a permutation of the used labels alone, the
same argument works, fixing every unused label.

**Failed simplification.** I tried distinct independent prices for
each named group pair. With three groups and three different cross
prices, a price symmetry need not interchange any two groups.
An ordered slot can then have coefficient one on a reversed placement
and zero on the original placement and on internal pairs. Such a
pattern is consistent on the price orbit because the stabilizer fixes
group names. It defeats the coefficient identification above. A spare
transposition repairs parity only. The reflection is what supplies the
ordered placement in the actual test.

## 3. Localize by transposing one label from each side

Fix two groups $U,V'$ at distance $h$, and a change $`\Delta\in K`$.
Write $Y$ for the $`d\times d`$ output change on this block pair.
Let $`Z_o(a,b')`$ be the sum of $`\Delta z_j`$ over slots in $o$ with
support $`\{a,b'\}`$, $`a\in U,b'\in V'`$. This is a signed matrix with
unrestricted margins. At the original price we know, entry by entry,

```math
 C_{oh}(t)Z_o(a,b')=0.
```

For each $`u\in U,v\in V'`$ take the homogeneous row at
$`(u\,v)w(t)`$. On the fixed cross edge $`\{a,b'\}`$ consider three
weights, cross $c$, internal left $l$ and internal right $k$. By
equivariance the row reads the type of the inverse image of the edge.
Indeed $`a_j(gw)=a_{g^{-1}j}(w)`$ and a transposition
is its own inverse. The resulting weight is

```math
 c+(k-c)\mathbf1_{a=u}+(l-c)\mathbf1_{b'=v}
    +(2c-l-k)\mathbf1_{a=u}\mathbf1_{b'=v}.
```

When both endpoints move the type is again cross. For output prices the
triple is $`(t_h,-2,-2)`$. For an orbit the triple is
$`(C_{oh}(t),A_o(t),A_o(t))`$. The column values remain at the original
edge throughout.

Every term off this block pair depends on at most one of $`u,v`$.
For example, a pair meeting $U$ and missing $`V'`$ can change type when
one of its labels is $u$, but the new group is always $`V'`$, regardless
of $v$. The same applies if both labels are in $U$. Slots with fewer
than two used labels have invariant coefficients by Section 2.

Multiply each row equation by $`Y_{uv}`$ and sum over $`u,v`$.
All terms depending on at most one index vanish since $Y$ has zero
margins. This amounts to taking linear combinations of four-row
differences. Only the last term of the weight formula survives. With
the entrywise pairing this gives

```math
 2(t_h+2)\|Y\|_F^2+
 2\sum_{o\in O}(C_{oh}(t)-A_o(t))\langle Y,Z_o\rangle=0 .
```

Use the entrywise tightness at the original price to conclude

```math
 (t_h+2)\|Y\|_F^2=\sum_{o\in O} A_o(t)\langle Y,Z_o\rangle . \qquad (1)
```

The right hand side uses the **same** functions at all group pairs.
The matrices paired there depend on the chosen changes but stay fixed
when moving from the base point to the price steps.

## 4. Count the surviving group pairs

Call a distance visible if some pair at that distance has a nonzero
$Y$ for some change in $K$. Choose one such pair and change per visible
distance. Subtract (1) at the base from (1) at the step for distance $j$.
The functional with coefficients $`\langle Y,Z_o\rangle`$ reads the vector

```math
 (A_o(t^0+\epsilon e_j)-A_o(t^0))_{o\in O}
```

as $`\epsilon\|Y\|_F^2`$ when $`j=h`$, and zero otherwise.
The vectors for visible distances are therefore linearly independent.
In particular at most $`|O|`$ distances are visible. This uses only
finitely many values of the coefficient functions.

Each distance accounts for at most $m$ group pairs. For distance $h$,
use the pairs starting at $i$ and ending at $`i+h`$ on the circle.
If $`2h=m`$, pick one of the two starts for each antipodal pair.
Each block pair has at most $`(d-1)^2`$ independent entries. Injectivity
of output on $V$ now gives

```math
 M-r\le\dim K\le m|O|(d-1)^2\le mT(d-1)^2 .
```

This proves the bound, including empty $J$ and the case of a zero
kernel. The column rank is charged once across all distances.

## Audit of the pinned proof

I found no failed premise in the assigned argument. I checked the
[coefficient hypothesis and support count](../broken-symmetry/descent.md)
and [Sections 1–4 of the circle proof](../broken-symmetry/circle.md).
The fixed decompositions and common price cell give exactly the needed
quantifiers. At the ties it suffices that the total exceptional entry is
nonnegative. Its individual signed rank factors never have to vanish.

The parent imposes up to $`s|O|`$ further equations to make the incident
sums of each slot change zero. In that subspace the centered price and
coefficient arrays and their paired changes all have zero incident sums.
For a distinguished edge with centered value $a$ each of the two adjacent
stars excluding the edge sums to $`-a`$, and the disjoint edges sum to
$a$. Fixing the two endpoints leaves an alternating group on at least
four letters, transitive on each of the required classes. The resulting
multiplier for the edge product is

```math
 1+\frac{2}{s-2}+\frac{1}{\binom{s-2}2}=\frac{s-1}{s-3}.
```

It is common to all terms and nonzero. Subtracting the unrestricted
average removes invariant terms. Tightness applies at the unpermuted
edge. The centered distance map has linear part
$`I-\mathbf1\lambda^\top`$ with
$`\lambda^\top\mathbf1=(s-d)/(s-1)\lt1`$ because internal prices do
not vary. Thus the parameter steps in the parent's final rank argument
exist. The extra incident equations account for its $`mdT`$ allowance.

The limitation in both derivations is the coefficient hypothesis.
An arbitrary low-cost representation need not provide that action on its
row coefficients. A separate follow-up would test how much the rank
cost changes if only the four-row differences of the coefficients have
the required symmetry. The first check is to add terms depending on one
swap index only and see whether both the cancellation and the original
tightness used in (1) survive.

## Related results and scope

* [Pokutta, v2 of October 12, 2026, Theorem 2.3](https://arxiv.org/pdf/2606.17017v2#page=7)
  also states a strict-index form of the group input. Its Theorem 1.1
  concerns symmetric extensions of the spanning-tree polytope. The
  argument here uses no symmetry of the image or lift.
* [Kaibel and Weltge, v6 of February 25, 2016, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3)
  ([journal](https://doi.org/10.1007/s00454-014-9655-9)) bound ordinary
  extension complexity of the correlation polytope below by $`1.5^n`$.
  This does not give a bound on the real rank of a remainder after
  arbitrary Minkowski addition.
* [Braun and Pokutta, v1, Theorem 6.2](https://arxiv.org/pdf/1206.6318v1#page=13)
  ([conference](https://doi.org/10.1007/978-3-642-32147-4_14)) use
  invariant faces for an alternating-group action on the polytope.
  The shared columns here are selected using a neighborhood of tied
  prices and need no action.

I checked the shared program and historical indexes, semantic matches
for partially symmetric slack and rank, and public and academic searches
for symmetric extended formulations and correlation polytope bounds.
I sampled references and citing papers under the preprint and published
identifiers, including the [earlier conference version of the group source](https://doi.org/10.1007/978-3-642-13036-6_11).
Coverage included the November 10, 2026 S2AG CS v2 snapshot (both
endpoints in CS, citing years from 2020 and abstracts from 2018), July
2026 Crossref matches and arXiv release 316 updated through December 29.
Some preprint and journal records have different citation links, outgoing
coverage is sparse, and the October version lacks a resolved core S2AG
neighborhood. Some text and citation updates remained pending. I checked
the primary preprint statements. **Priority remains open.** No other
claims in the parent are reviewed here.

## Verification and replay

[Exact tests](checks.py) use $`n=16`$ and
$`(m,d)=(3,2),(4,3),(5,3),(3,5),(4,4),(8,2)`$.
The tests cover 182,516 ordered transports with parity choices, 50,629
symbolic slot differences, 39,006 group count vectors and 23,822 mixed
slack entries. At this $n$, ordered pair slots with two parity copies
fit strictly below the index threshold. The test with independent prices
exhibits the orientation failure described in Section 2.

Using zero-based labels, the asymmetric addition in the tests is the
convex hull of zero and the two points

```math
 e_{\{0,d\}},\qquad e_{\{0,d\}}+e_{\{1,d+1\}}-e_{\{0,d+1\}} .
```

They tie at the chosen base and all steps. The opposite parameters
instead select zero. The common midpoint gives nonvertex columns and
loses optimality at 270 switched prices. The mixed identities still
hold because that added deficit is constant across the word columns.
I also replayed `circle.py` using the pinned `edge` and `rank` helpers
and checked the three declarations of `Circle.lean` from the pinned bytes.

The new [Lean replay](verify.sh) uses Lean 4.19.0 and trust level zero.
All 17 new declarations and the three from the parent printed only
`propext`, `Classical.choice` and `Quot.sound`.

| File | Formal coverage |
|---|---|
| [Transport.lean](Transport.lean) | Parity repair given a matching placement, termwise vanishing and homogeneous row identities |
| [Switched.lean](Switched.lean) | Weight expansion, cancellation of separated terms and (1) from the local equations |
| [Charge.lean](Charge.lean) | Linear independence of measured directions and injection using the single exceptional map |
| [Estimate.lean](Estimate.lean) | Combined rank bound from the localized equations, with one price step per distance in `RankEstimate.byDistance` |

For the combined Lean theorem, assign each pair its distance and starting
group as above. The code uses one copy of the internal coefficient vector
per start. A step for one pair changes only the copy with that start,
using the corresponding distance step. For any other pair with that start
the distance is different. For any other start one uses the base equation.
This simply selects from the available homogeneous identities on the
same kernel. There is no assertion that the prices vary independently
by named group pair.

The cited small-index theorem, combinatorial support and placement
arguments, tied price construction, convex decompositions, identification
of the word changes, localization of the original table and instantiation
of the dimensions are hand steps.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-rank
python3 -B "$d/checks.py"
sh "$d/verify.sh"
```
