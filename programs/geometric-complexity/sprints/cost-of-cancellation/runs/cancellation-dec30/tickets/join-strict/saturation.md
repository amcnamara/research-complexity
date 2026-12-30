# Equality on the tie surface forces a small ordinary graph

**Stronger form of [the product test (15)](amplify.md).** Let $Y$ have exactly $`2^k`$ vertices, in affine-hull coordinates. Even allowing any added polytope and arbitrarily many physical gates in the [definition of the tie cost](packing.md),

```math
                         T(Y)=k\quad\Longleftrightarrow\quad G(Y)=k. \qquad (18)
```

The right side requires an ordinary signed graph for $`h_Y`$ on all prices. This extends the [dimension equality case](boundary.md) to a different bound, with $k$ arbitrarily large relative to dimension. In (18) the easy direction follows from $`k\le T(Y)\le S(Y)\le G(Y)`$. A single vertex is immediate. Take $`k\ge1`$ below.

## The saturated histories

Fix a homogeneous graph with at most $k$ strict tests on the tie surface $`\Sigma`$ and output

```math
 \phi(v,t)+h_Q(v,t),\qquad \phi(v,t)=\max(0,t+h_Y(v)).
```

Write $`p_y(v,t)=t+y\cdot v`$ for each vertex. Its **patch** is the relatively open part of $`p_y=0`$ where all other $`p_x`$ are strictly negative. Use ordered tests in [normalized form](rays.md), each a linear reading of the prices and of earlier positive parts. On a given binary history, substituting signs gives a linear form on the **entire** price space. A test or readout may be zero on a patch without this substituted form being zero.

Take an independently chosen generic price in every patch, avoiding the kernels of the finitely many substituted forms nonzero on its plane. Recall the vertex proof of [(10)](packing.md#a-weighted-bound-with-a-one-sided-comparison). Before a first tie with nonzero substituted form, a history with $n$ strict signs remaining has capacity $`2^n`$ patches. Such a tie, called a contact here, has substituted form proportional to $`p_y`$ since it vanishes on that patch. It identifies that one vertex, with at most one strict child carrying the others. Each patch eventually needs a contact, since the required output has a genuine kink there even after adding $`h_Q`$.

At capacity and $`n\ge2`$, a contact is impossible since $`1+2^{n-1}\lt2^n`$. Unless the substituted form is zero, the test must split the patches evenly. No open patch can admit both strict signs. Moving just its representative would violate the capacity on one side. At $n=1$ two patches remain, and a nonzero form must either split them by opposite strict signs or make contact with one and be strict on the other. Again each patch has fixed generic status, since both on the same strict side are impossible. These statements hold inductively for each history. No sign is chosen on behalf of a price outside the finite counting argument.

Two elementary facts about substitution will be useful.

* **One sign flip.** At histories differing at just index $i$, the substituted forms of any later test or linear readout differ by a scalar multiple of the common substituted test at $i$. Indeed the changed positive part differs by that test up to sign. All the later decisions in the substitution are identical, so the assertion follows successively. This compares formal substitutions and needs no geometric adjacency of cones.
* **Vanishing on all words.** For $j$ tests realizing every strict word, if a linear reading of the raw prices and their positive parts has zero substituted form at all words, it vanishes identically. In fact the coefficient of the last positive part is zero, by comparing opposite last signs at a fixed prefix with nonzero last test. Repeat backwards and the raw form is zero as well. Even just substituting all words proves the functional identity, since every input permits some substitution.

Consider a full level of $`2^j`$ strict histories with $`j\lt k`$, including the initial empty word. The next test is either zero as an ambient form on **every** history or nonzero on every one. Otherwise take neighboring words of this binary cube on which one form is zero and the other nonzero. By the flip fact the latter is proportional to a previous test strict with fixed sign there. Both a split and a contact are impossible there. This contradicts capacity. Thus tests of the first kind can be deleted globally. Inductively there are $k-1$ active tests realizing every strict sign word on the patches, followed by a test at the two-patch stage. There is no skip in this list except globally zero tests.

Write $r=k-1$ and call the first $r$ tests the prefix. Call the test at the two-patch stage $a$. Let $D$ be the set of full strict words of length $k$ up to and including $a$ on the chosen prices. Over each prefix word there are either both signs of $a$ or just one. A missing sign means a contact on the other patch.

## The strict words remain connected

Over neighboring prefix words the available signs of $a$ intersect. Indeed disjoint sign sets would require two contacts, with substituted forms proportional to their respective $`p_y`$ by coefficients of opposite signs. This is because $`p_y`$ is strictly negative on the other patch at its parent. Their difference up to sign would be a **positive** combination of two facet forms, nonpositive throughout $`\Sigma`$ and nonzero as a form by the offset coefficient. But it is a multiple of the earlier flipped test, which takes both signs on $`\Sigma`$. This is impossible.

Consequently $D$ is connected by single sign flips. Follow any path in the prefix cube, using a common last sign at each step and switching that last sign within a fiber when necessary.

Each word in $D$ has already used $k$ strict tests. Every subsequent test must therefore vanish on its patch. In particular, consider a test obtained by a linear reading of prices and the first $k$ positive parts there, with any intervening tied outputs omitted. Its substituted form at each word of $D$ is a multiple of that word's $`p_y`$, possibly zero. If it is zero at one word and nonzero at a neighbor, the latter would be proportional to the flipped test, which is strict at the neighbor. This is impossible. Thus **nonzero at one word as a form implies nonzero at every word**. The first such index exists by the necessity of a contact on each of these patches.

## Case 1. Some prefix has both strict children

In this case a linear reading of prices and the first $k$ positive parts with zero forms throughout $D$ is globally zero. Compare the two strict siblings to eliminate the coefficient of $`(a)_+`$, then use all prefix words. Thus before the first nonzero form just identified all intermediate tests after $a$ can be deleted. Call that first nonzero test $b$. Its forms $`B_\sigma`$ for $`\sigma\in D`$ are all nonzero. The function $b$ itself vanishes at the selected prices in $D$.

Let $H$ be any linear reading of the same inputs as $b$ that vanishes on a relatively open part of each of these patches with its indicated word. Its linear form vanishes on the patch plane, giving

```math
 H_\sigma=c_\sigma B_\sigma .
```

For neighboring words both differences, of the $H$ forms and of the $B$ forms, are multiples of the same flipped test. Subtract $`c_\sigma`$ times the second difference from the first. The result is a multiple of the neighboring $B$ form and of the flipped test. The former vanishes at the neighboring representative and the latter is strict there. Since $B$ has nonzero form, the two coefficients $c$ agree. Connectivity makes $c$ constant. By the preceding global vanishing test, $H=cb$ identically.

Every later comparison is consequently a homogeneous two-slope function of $b$ alone. Indeed separate any contribution of $`(b)_+`$ and of earlier such functions. These all vanish where $b=0$. What remains is a linear reading $H$ as above, since at the selected prices all later tests must tie. Vanishing holds on open parts of those patches by persistence of the $k$ strict signs. The induction works because positive parts of homogeneous two-slope functions of one real input have the same form. They are linear combinations of $b$ and $`(b)_+`$. Hence the entire output can be computed with just the first $k$ tests and $b$.

Now take the high offset $e=(0,1)$. Some test is strict there, since the first raw offset reading is strict. Differentiation on directions $(v,0)$ leaves $`h_Y`$ plus a projected addition. This needs at least $k$ physical tests by the vertex bound. Thus exactly one of the retained $k+1$ tests is strict at $e$. After reorientation and rescaling it has the form $z=t+g(v)$, since its predecessors use no offset. On $`z\ge0`$ every later test depends only on $v$. Indeed substitute $`(z)_+=t+g(v)`$ and proceed in order. The raw offset term cancels at each step because the test vanishes at $e$. The output on this side is therefore affine in $t$ with a single slope.

The required kink at $`t=-h_Y(v)`$ precludes this price from being strictly above $-g(v)$. Hence $`g\le h_Y`$, and this strict test at $e$ has just one possible strict sign on $`\Sigma`$. Every one of the first $k$ tests takes both signs there, including $a$ by the two strict siblings. Therefore $z$ is $b$ up to normalization, and the first $k$ tests use only $v$. On $`z\le0`$ the output is also affine in $t$ for each fixed $v$, since there are no further tests. The kink forces $`g=h_Y`$. The prefix through $a$ thus computes $`h_Y`$ with $k$ maxima.

## Case 2. Each prefix has just one strict child

The available last sign is the same at every prefix by connectivity. Orient $a$ so this sign is negative. Reversing a test uses $`(-x)_+=x_+-x`$ in later linear readings. At every prefix $`\rho`$ the form of $a$ is a **positive** multiple of the facet form for its contact patch. Let $`f_\rho`$ denote that vertex and $`g_\rho`$ the other vertex at this prefix.

For the first subsequent test with nonzero form on $D$, strip off the contribution of $`(a)_+`$ and of intervening tests. Denote the remaining linear reading of raw prices and prefix positive parts by $b$. The intervening tests really are multiples of $`(a)_+`$. Successively remove the earlier multiples and the positive part of $a$ from such a test. The remaining forms vanish on all prefix words as ambient forms, by definition of this first subsequent test, giving the claim. The forms of $b$ are nonzero multiples of $`p_{g_\rho}`$ throughout. Their coefficients have one common sign. Otherwise at neighboring prefixes their difference would again be a signed positive combination of facet forms and also a multiple of a two-sided prefix test. Orient the stripped reading $b$ for positive coefficients. The actual next test is a function of $a,b$ that can include $`(a)_+`$.

At every generic patch there are now $k$ strict tests. On the $`g_\rho`$ patch they are the prefix and $a$. On the $`f_\rho`$ patch the prefix is strict, $a$ vanishes and the actual next test is strict since $`p_{g_\rho}`$ is negative there. All later tests vanish on these patches. Decompose them successively as a linear reading of raw prices and prefix positive parts plus a combination of the positive parts of tests from $a$ onwards. In this argument **only the positive parts that vanish on both patches** may be omitted. Orient the actual next test as $`b+c(a)_+`$, correcting later affine expressions. If necessary the sign correction introduces a multiple of $b$ into the prefix reading. After orientation its positive part vanishes on both patches. All intervening positive parts also vanish on both, as do the later ones by the strict budget. The linear reading thus vanishes on open subsets of both patch planes at each prefix. These planes are distinct, so its form is zero. All prefix words occur, making the reading identically zero. Inductively the output has the form

```math
                       H(v,t)+\psi(a(v,t),b(v,t)),
```

where $H$ uses only the linear inputs and prefix positive parts, and $`\psi`$ is continuous, positively homogeneous and piecewise linear with finitely many pieces.

At $e=(0,1)$ both $a$ and $b$ are positive. Every prefix substitution gives a positive offset coefficient for each. The directional derivative of $`\psi`$ at a nonzero planar point costs at most **one** maximum. In a finite conical subdivision only the line through that point and the origin can carry a wall locally. The two linear pieces agree on the line, and their difference is a multiple of its defining form. A single positive part with a signed coefficient suffices, also in the linear case.

Differentiating the displayed output at $e$ in directions $(v,0)$ now uses at most the number of tied prefix tests plus one. The result is $`h_Y`$ plus an addition and needs at least $k$ maxima. Hence all $k-1$ prefix tests tie at $e$, and by induction none reads the raw offset. Consequently

```math
 a(v,t)=a(v,0)+\alpha t,\qquad b(v,t)=b(v,0)+\beta t,\qquad
 \alpha,\beta\gt0 .
```

On $`\Sigma`$ both are nonpositive and at least one is zero, first on generic patches and then by continuity everywhere. Thus $`h_Y(v)=\max\{a(v,0)/\alpha,b(v,0)/\beta\}`$. This uses the prefix and one maximum, proving (18) in the remaining case.

Both patterns matter. For a segment, $`\max(0,t+(v)_+)`$ has an ordinary binary split before the offset. The same value $`\max((t)_+,(t+v)_+)`$ instead has a contact at each end, and a final comparison tied on all of $`\Sigma`$. Deleting every test tied on the whole surface would lose that comparison.

## Consequences and scope

* For a factor with $`2^k`$ vertices and $`S(Y)\le k+1`$, integrality gives $T(Y)=S(Y)$. Indeed at $S(Y)=k+1$ we have $`G(Y)\gt k`$. If instead $`G(Y)\le k+1`$ then $T(Y)=S(Y)=G(Y)$. Thus the [ordinary join rule (8)](packing.md) gives strict equality and the requested physical lower bound against arbitrary opposite modes in the first class, and physical equality in the second. The same holds for products of these factors by superadditivity and separate evaluation. For positive costs only the lower bound with $T$ is automatic.
* For the polygons of [(14)](addition.md), an ordinary graph with $k$ maxima for $Y$ would give a graph with $k+1$ for its pyramid, contradicting (14). Hence $`T(Y)\ge k+1`$. By product superadditivity and (8), for $`C=S^+,G^+`$ and any nonempty $P$,

```math
 C(J(P,Y^r))\ge C(P)+1+r(k+1),\qquad C(Y^r)=rk .                   \qquad (19)
```

This improves [(16)](amplify.md) to an excess of at least $r$. In particular the individual positive minima can be cheap even when every homogeneous graph for the enlarged pyramid has strictly greater work **at a mode tie**. The earlier rescaling proof of (15) does not require the two cases above. Nothing here compares $T$ and $S$ at every slack from the vertex bound.

## A two-price matching control with one extra comparison

Fix $`m=2^k`$ with $`k\ge3`$. Take the [parabolic star](packing.md#sharp-examples-far-above-dimension) on $m-1$ edges, increasing just the second score coefficient of its last edge from $`(m-1)^2`$ to $`(m-1)^2+1`$. Call the price image $Z$. The empty matching still supplies zero. Then

```math
 T(Z)=S(Z)=G(Z)=S^+(Z)=G^+(Z)=k+1.
```

Indeed the consecutive slopes of the lower chain are $`1,3,\ldots,2m-5,2m-2`$, strictly increasing. The closing edge has nonintegral slope $m-1+1/(m-1)$. All $m$ points are vertices and no edges are parallel. Compute the first $m-1$ labels by the old fold with $k$ maxima and compare with the last by one more maximum, retaining both at equality.

If $`S^+(Z)=k`$, the open binary comparison tree in the plane would have exactly $`2^k`$ leaves. Each open vertex cone of $Z$ has to occur and each leaf fixes one vertex even after addition. Thus the first nonzero linear comparison cannot split the interior of any such cone. Both rays of its zero line must expose edges, forcing a parallel pair. This contradiction proves the four graph costs. Applying (18) gives the tie cost, where that first comparison was allowed to read the offset too. In this example the dimension test alone gives at most three and the bare vertex bound gives $k$. Products of these stars on both sides therefore have exact join cost one plus the sum of the $k+1$ contributions for all four minima.
