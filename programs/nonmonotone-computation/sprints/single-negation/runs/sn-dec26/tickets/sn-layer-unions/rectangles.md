# Exponential overlap on the proof layers themselves

The basic [graph example](lower.md#two-full-layers-of-observations) has large rejecting unions. Distinct polynomial graphs there can share raw observations but cannot share a whole member of the same layer. Here is a strengthening in which exponentially many **maximal rejecting rectangles of proofs** share a large common subrectangle. The same lower bounds (1) and (2) hold. The negative test in the proof samples from the overlapping family.

## Match the points across sides

Keep the field, two disjoint domains, $`m=nQ`$ positions per side and graph predicate (3). Fix a bijection between the domains. Call a matched pair of evaluation points a site, and index the sites by $`[n]`$. Use

```math
K_*(p,q)=K(p,q)\lor
[\text{some site is used on both sides}]. \qquad (14)
```

This adds only $`O(m)`$ binary gates. For fixed $q$ the new disjunct just adds to the left OR all positions at sites used by $q$. The right argument works symmetrically. When both words reach threshold, the union answer rejects exactly if all observations lie on one graph and the two sides use disjoint sites. Every position is in some contained layer member, so any common site can be witnessed. The cost of ordinary evaluation remains polynomial.

Fix a polynomial $P$ of degree less than $k$ and a set $`A\subseteq[n]`$ of size between $k$ and $`n-k`$. On the left take all $k$-subsets of the graph observations of $P$ on sites of $A$, using the left evaluation points. On the right take all $k$-subsets on the complementary sites using the right evaluation points. This rectangle is rejecting. It is maximal. Any new left member must agree with $P$ by testing against one right member. It must also avoid every site outside $A$, since each of those occurs in a right member. Hence it is already present. The same proof applies on the right.

Fix disjoint sets of $`n/4`$ sites required on the left and $`n/4`$ required on the right. Allocate each remaining site either way. For large $n$, $`k\le n/4`$, so this gives $`2^{n/2}`$ distinct maximal rectangles for one $P$, all containing the same $`\binom{n/4}{k}^2`$ pairs. Their full-list rejecting unions have size $n$ against pair size $`2k`$. A fixed rejecting pair uses $`2k`$ distinct sites. Exactly $`2^{n-2k}`$ orientations on its graph contain that pair.

## Keep the lower bounds with these negatives

Use the proof of [the hitting and circuit estimates (4)–(10)](lower.md#a-hitting-estimate-for-mutually-exclusive-labels) as follows.

* A site now has $`2Q`$ possible observations. Choose a uniform polynomial and, **independently at every site**, a fair choice of side. Include the graph observation for that side at the site with independent retention probability $`\rho`$. This word always rejects. Conditional on the choices at at most $k$ sites, the evaluation points are distinct and the values independent uniform. Thus on these sites before thinning the labels, including the side, are independent uniform among $`2Q`$ possibilities. No other independence is used.
* In (4)–(8), use consistency at **sites**, $`a=2Q/\rho`$, $`\beta=2QR/\rho`$. The observation on a site is still a single raw bit. The proof of (6) now unions over $`2Q`$ competing labels. Conflicting terms can be discarded on these negative tests and on consistent inputs in (7).
* Draw sparse positives by choosing $k$ sites uniformly from the first half for the left and independently $k$ from the last half for the right, with independent uniform field labels. This word is consistent at sites and (14) accepts with probability $`1-Q^{-k}`$. Its containment bound uses $`\alpha=2k/(nQ)`$.
* In (9) replace 256 by 512. Thus $`k\le R/16384`$ and the asymptotic exponents are unchanged. Still $`\beta\le n^2`$ eventually for both choices below, and the moment error only improves.

For $`R=\sqrt n`$ and no thinning we have $`\gamma=4kR/n\le1/4096`$. The contradiction for positive circuits follows as before. For $`R=n^{1/3}`$ and $`\rho=1/(64R)`$ the first comparison gives $`\gamma=4kR/(n\rho)=256k/R\le1/64`$. In the second, the thin word and the independent sparse word have a site in common with probability at most $`2k\rho`$. For their union one can take $`\alpha=\rho/(2Q)+2k/(nQ)`$ by the same partition of each tested set. Against the full law this gives $`\gamma=R(\rho+4k/n)\le1/32`$. Thus the [two-cofactor argument](lower.md#why-the-hard-query-itself-is-no-cheap-one-not-source) applies. Both examples again admit the central padding. Filler bits are outside the sites, the padding restriction uses the old answer, and all fillers are available on both sides of every rejecting rectangle. Each padded member still fixes the polynomial.

## Realization and controls

In the [forced-miss construction](application.md#the-hard-query-occurs-at-a-forced-miss), use classifiers for (14) and keep the position probes. Some prime products now fit the query, specifically the products requiring one position on each side of the same site. For any two required positions at **different** sites, pick a polynomial through their two specified values. Allocate those sites as required and complete to at least $k$ sites per side. This gives a rejecting pair in that product. Finally, an inconsistent pair on disjoint sites is accepted and lies in none of the fitting products. The grid still fails. All other width and clipping arguments are unchanged.

[rectangles.py](rectangles.py) checks all 238 orientations with two or more sites per side when there are eight sites and $`k=2`$. Sixteen of these contain one specified pair. It checks the slices and maximality directly on a fixed polynomial, verifies that different polynomials cannot add members there, and tests the site sampling law through two sites. As in the other controls a small prime field has spare evaluation points.
