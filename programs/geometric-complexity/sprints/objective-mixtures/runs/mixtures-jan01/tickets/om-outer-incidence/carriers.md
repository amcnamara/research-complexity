# A complete monotone cut on every lift, with all word slices

**OUTER · [faces](../../../../../../OBLIGATIONS.md) · author argument.** The original indicator test specifies some required points and some forbidden coordinate faces. Its price, up to additive linear cost in the outer lift, is the minimum monotone separation price of a **total Boolean function** on the lift coordinates. The allowed completions of the partial test are particularly structured. One upward class of **physical faces** decides every bit set in every presentation. Even with that class fixed, changing the outer lift costs at most linear overhead. One polytope gives the corresponding answers simultaneously under every direct word translation.

This is a reformulation of the uniform question. The lower above counting order is open.

## 1. The face class

Use [direct pair space](incidence.md#1-which-supports-are-charged), a full-dimensional admissible $P$, all global open winners $Z$, and the marked facets of the question. Let $E$ be any lift in slack coordinates $s$ with $p$ inequalities, keeping the affine equations, and let $`\pi:E\to P`$ be its physical map. Equal slack vectors have equal physical image by boundedness. For $`S\subseteq[p]`$ set

```math
        E_S=\{s\in E:s_i=0\text{ for }i\notin S\}.
```

When nonempty it has a **carrier** $`K_S`$, the smallest face of $P$ containing $`\pi E_S`$. The projection need not be a face. One can fix a single point $`s^S\in E_S`$ whose image is in the relative interior of $`K_S`$. Average witnesses of strict slack for each facet failing to contain the image, taking any point if there are none. This also works with unbounded fibers. Nested nonempty sets give nested carriers.

Choose an upward class $`\mathcal H`$ of nonempty faces of $P$, meaning membership passes to larger faces. Require all singleton faces of $Z$ and forbid all marked facets. Such a class exists by admissibility. Write $`\Phi(\mathcal H)`$ for the least lift cost of a polytope $`Q\subseteq P`$ with

```math
         K\cap Q\ne\varnothing\quad\Longleftrightarrow\quad
                         K\in\mathcal H                                \qquad (1)
```

for all nonempty faces $K$. This is always finite. Take the convex hull of one relative-interior point of each minimal member. Any face containing a convex combination contains its contributing points with positive coefficients. Every realization includes $Z$ and has strictly positive margins on all marks.

The total monotone cut on $p$ bits is

```math
            f_{\mathcal H}(S)=1\quad\Longleftrightarrow\quad
             E_S\ne\varnothing\ \text{and}\ K_S\in\mathcal H .           \qquad (2)
```

In particular extra bits in $S$ do not require simultaneous positivity. Use $`C_E(\mathcal H)`$ for the least lift size of an upward polytope in $`[0,1]^p`$ whose Boolean points are exactly the positives. Upward means closed under coordinate increases within the box.

**All word slices.** Let $`\mathcal B=\mathrm{conv}\{a_x\}`$ be the convex hull of the direct word slopes, including zero. For $`b\in\mathcal B`$, accept the positives of (2) for which

```math
                         n^\top b=0\qquad(n\in N_P(K_S)) .              \qquad (3)
```

Here the normal cone consists of all outward directions maximizing on the entire face. It suffices to test the normals of the containing facets. Their pairings are nonnegative since none can be marked. Thus each cut is monotone. Let $`C_E^{\rm all}(\mathcal H)`$ charge one polytope in bit and physical coordinates, upward in the bit coordinates, whose slice at every specified $b$ has exactly this Boolean cut. Only those slices are tested. No lift of the set of word slopes is assumed. Then

```math
   \Phi(\mathcal H)-p\ \le\ C_E(\mathcal H)\space
       \le C_E^{\rm all}(\mathcal H)\ \le\ \Phi(\mathcal H)+4p .        \qquad (4)
```

These inequalities hold at a fixed $P$ and fixed class, even if the physical witness, supporting coefficients, preimages and hidden dimensions all change.

## 2. A common contraction proves the upper bound

Take a realization of (1). By the finite marks one $`\gamma\gt0`$ gives $`Q-\gamma b\subseteq P`$ for every $`b\in\mathcal B`$. At a face $K$ the translated body touches it precisely if $`K\in\mathcal H`$ and $b$ satisfies (3) there. Indeed every marked facet has positive slack on $Q$ but a witnessing translation might **reach** it at a maximal scale. Choose $`\gamma`$ strictly smaller, for example half a feasible positive scale, so no marked facet can be reached. For the unmarked containing facets every slack increases weakly. Equality throughout requires a common original point in $K$ and zero change on each of those facets. The converse uses any original point in the intersection.

For small $`0\lt\delta\lt1`$ consider

```math
            (1-\delta)P+\delta(Q-\gamma b).                            \qquad (5)
```

It can meet a face only if the translated summand meets it. Conversely, on every accepted slice the **preassigned** $`\pi s^S`$ belongs to (5). Write $`z=\pi s^S`$ and take any $`q\in (Q-\gamma b)\cap K_S`$. Then

```math
               z=(1-\delta)\left(z+\frac{\delta}{1-\delta}(z-q)\right)
                     +\delta q .
```

The point in parentheses belongs to $`K_S`$ for small enough $`\delta`$, uniformly even over the whole face for $q$, since $z$ is relative-interior and the face is bounded. There are finitely many $S$. Thus one positive $`\delta`$ works for every slice. This proof allows any prescribed finite collection of representatives per carrier, with no promised separation scale.

With a positive $M$ bounding every coordinate of the finitely many chosen $`s^S`$, take the projection onto $`(\xi,b)`$ of

```math
      s\in E,\qquad s\le M\xi,\qquad \xi\le\mathbf1,\qquad
           \pi s+\delta\gamma b\in(1-\delta)P+\delta Q .               \qquad (6)
```

It is a polytope. Nonnegativity gives the other box bound, and $b$ is bounded by the displayed physical equation. Its cost is $p$ for $E$, $`2p`$ for the two lists of bounds and $`p+\Phi(\mathcal H)`$ for the last constraint. It is upward in $`\xi`$. At $`\xi=1_S`$ any feasible $s$ belongs to $`E_S`$, so (5) meets its carrier. The previous paragraph gives the reverse implication using $`s^S`$ itself. This proves the upper bound of (4), and the zero slice gives the middle inequality.

## 3. From the cut to a physical body

Let $T$ realize the zero slice. Combine its lift with the affine equations of $E$ and just

```math
                      \xi\in T,\qquad s\ge\alpha\xi                   \qquad (7)
```

for a sufficiently small $`\alpha\gt0`$. This adds $p$ inequalities. It implies $`s\ge0`$. For each $`K\in\mathcal H`$ choose one preimage $s$ of any point of its relative interior. Its positive support $S$ has $`K_S=K`$. In fact every inverse image of a face is a face, so the minimal lift face through $s$, namely $`E_S`$, lies over $K$. The chosen point forces the opposite inclusion for the carrier. Thus $`1_S\in T`$. Finiteness gives one $`\alpha`$ keeping all these witnesses in (7).

Conversely any feasible pair satisfies $`\xi\le1_S`$ on the positive support $S$ of $s$, so $`1_S\in T`$ by upward closure. Its carrier is exactly the minimal physical face through $`\pi s`$, by the same argument. This face belongs to $`\mathcal H`$, as does every face containing it. Hence the physical projection realizes (1). The proof allows arbitrary preassigned finite lists of relative-interior points on all positive faces. This proves (4).

## 4. The original indicator price and one strictly positive subtraction

Let $h$ denote the indicator price for the given outer lift and **any** supporting certificates and preimages in the question. Then

```math
 h\ \le\ \min_{\mathcal H} C_E(\mathcal H)\space
       \le\ \min_{\mathcal H} C_E^{\rm all}(\mathcal H)\ \le\ h+5p .   \qquad (8)
```

A chosen preimage of a required vertex has support with that singleton carrier, a positive. Zeroing the chosen certificate support of any marked facet gives exactly its inverse image by complementary slackness. The complementary bit set is therefore negative. An upward separator excludes the entire coordinate face below that negative point. Thus it qualifies for the original problem. Conversely start with an indicator lift, even without upward closure, and use (7) with its own domain and $`\alpha`$ small enough for the required preimages. The physical projection contains $Z$ and avoids every mark, since its zero slack there would force all indicator bits on the certificate to vanish. Its class of touched faces supplies $`\Phi(\mathcal H)\le h+p`$. Equation (4) proves (8).

For the total cut put $`M_{T,S}=|S\setminus T|`$, with negative row sets $T$ and positive column sets $S$. Let $`s(M)`$ be the least nonnegative rank after subtracting **one** strictly positive constant from every entry, with nonnegative result, and zero on no rows. Then

```math
             h-2p\le\min_{\mathcal H}s(M)\le h+5p+1 .                 \qquad (9)
```

Indeed an upward separator in the box has positive minimum of $`\sum_{i\notin T}\xi_i`$ at every negative row, by compactness. Take the minimum across rows and use lifted supporting duality and one constant at the Boolean positives. In reverse, impose the box and equations factoring those sums minus the common shift through nonnegative variables. This accepts all positives and avoids every coordinate face below a negative, sufficient for $h$, without first taking upward closure.

The matrix and rank comparison are the monotone separation principle of [Hrubeš, Theorem 3.16](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=21), with the box and upward closure charged here explicitly. Compare the [support replacement at the original marks](../../reports/2027-01-01-facet-shrink.md#how-much-depends-on-the-supports-alone) and the [fixed-body simultaneous implications](../om-dual-losers/contact.md#where-the-remaining-difficulty-lies). Equations (1)–(8) identify the admissible complete cuts on arbitrary lifts and supply all their translated slices. There is no change to the [one-way transfer and fixed-order scope](incidence.md#scope-and-comparison).

**First missing implication.** For a uniform super-counting bound one would have to rule out a cheap such cut on **every** admissible outer body, minimizing also over the upward class on unprescribed faces. A hard assignment on the optional faces would not force this. Conversely a single cheap total cut on an admissible sequence suffices for the opposite rate conclusion by (7) and [the indicator comparison](incidence.md#1-which-supports-are-charged). There is no bound on encoding precision, and no assumption that a chosen lift face projects onto its entire carrier. No priority or independent verdict is claimed.
