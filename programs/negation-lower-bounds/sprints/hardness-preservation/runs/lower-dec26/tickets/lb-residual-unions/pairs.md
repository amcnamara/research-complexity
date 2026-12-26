# When direct avoidance fails on pairs

There are two separate failures. The two disjoint terms in [the main proof](unions.md#claim-and-first-failed-step) defeat any fixed order of swaps. With **many** pair terms, even the subsequent attempt to avoid every active pair at the pivot can fail on an entire affine orbit. This second example is inside [the narrow-term theorem](width.md).

## What can be done by avoidance alone

Suppose all the additional supports in [the shared-list argument](shared.md) are pairs. That argument works with $`o(Qk)`$ distinct pairs. In fact the short incidence sum is just twice their number. There are no long terms, and the count of bad positions from words with more than $`m^3`$ distinct pairs is zero. The rest of the proof is unchanged.

Now let $m$ be the large prime of the seed and $`k=\Theta(\sqrt m)`$. Identify the positions with residues around a cycle and put

```math
r_0=\lceil 2m/k\rceil,\qquad
H_j=\{j\pm d:1\le d\le r_0\}.
```

For large lengths $`2r_0\lt m`$. In each word take every pair joining a position $j$ to a member of $`H_j`$. There are $`mr_0`$ distinct pairs per word. For $`bm=\Theta(Q)`$ this gives $`\Theta(Qk)`$ distinct pairs overall. They fit as terms on physical edges. For example with $b$ even and $`bm\le Q`$, partition the words into couples. Give each couple $`(i,i')`$ and each position $j$ one edge whose rule is

```math
\left(x_{i,j}\land\bigvee_{z\in H_j}x_{i,z}\right)
\lor\left(x_{i',j}\land\bigvee_{z\in H_j}x_{i',z}\right).
```

Use constants elsewhere. This takes $`bm/2`$ edges and $`O(bm r_0)`$ binary gates even without reusing the local disjunctions. The two centers are incomparable under swaps since a partner in one word cannot witness the term in the other.

## Every affine copy has partners at every pivot

Let $`S=\{1,\ldots,k\}`$, the qualifying support from the identity polynomial. For every $`a\in S`$ and $`\phi(t)=j+s(t-a)`$ with $`s\ne0`$, the image $`\phi(S)`$ meets $`H_j`$. To see this, take $`l=\lfloor k/2\rfloor`$ and place the $`l+1`$ distinct residues $`0,s,\ldots,ls`$ on the cycle. A consecutive gap, allowing wraparound, has length at most $`m/(l+1)\le r_0`$. Thus some $`1\le d\le l`$ has $`ds`$ within distance $`r_0`$ of zero. At least one of $`a-d,a+d`$ lies in $S$ since $`\max(a-1,k-a)\ge l`$. Its image supplies a partner.

Consequently on the isolated positive indexed by this $S$, every possible lost position occurs in an active pair. Each such pair has only one possible companion for that position. The small forbidden-set argument alone cannot give a uniform avoidance lemma for all qualifying supports at this list size.

## Why this does not give recovery

The comparison may use a different minimizing support. Moreover losing a **term** need not lose the physical edge. On a mask of density $p$, the chance that all the partners of a given center are absent is $`(1-p)^{2r_0}`$. Even a union bound over $`bm`$ centers and $`m^2`$ relabellings tends to zero since $`r_0=\omega(\log n)`$. On the favorable masks, on every superset of each mask, the displayed rule agrees with the OR of the two centers. That OR dominates it on every input. This is the same direction of comparison used by [the general shortening](width.md#shortening-a-family-on-one-edge). Thus the example locates a limit of a proof step and still obeys the ceiling. It supplies no legal correction above it.

[The finite controls](check.py) check all nonzero slopes and all pivots for three small pairs of parameters. Translating the target position does not change cyclic distance.
