# How many ordinary literals are needed?

Here $w$ is an upper bound on **all original lifted bits fixed per term**, including its complete failure pattern. It excludes tests on the joint register and affine readings. Keep the first-link sources and the [pointwise model](list.md#input-and-selection). Use $`K=\lceil\log_2 n\rceil`$, $`k=\lfloor\log_2 K\rfloor`$ and $S$ first-link switches.

## A matching range

For any integer width sequence with $`8\le w\le k`$, the minimum rank at a sufficiently large fixed linear mass budget, for example $`2112S`$, is

```math
\Theta\!\left(\frac{S}{wK\log_2 K}\right).
\qquad (17)
```

The constants are uniform over that range. The construction is unconditional. The lower estimate uses the earlier signed activity argument.

**Upper bound.** For $`w\ge32`$ use

```math
\ell=k+\lfloor\log_2 w\rfloor-5,\quad
b=2^\ell,\quad J=\lceil\log_2 w\rceil,\quad
s_j=2^{\lfloor\log_2(w/(2(j+3)))\rfloor}\quad(1\le j\le J).
```

Keep the [interval partition](intervals.md) with $`T_j=b/2^j`$ and the same singleton core. Since $`\ell\ge k\ge w`$, all divisions fit as before. In (3) the number of codes is at most $`21b/w\le2^k`$. In (8) the numerator bound is $`2^{w/2}\le\sqrt b`$. In [the full list (12)](list.md#print-a-fixed-list), ordinary width is at most $`8+2(w/8-1)\le w`$. We still have $`\ell=\Theta(\log_2 K)`$ and now $`b=\Theta(Kw)`$, proving the desired upper rank. The mass bound (14) is at most $`2112S`$ since $`M\le S`$. For $`8\le w\lt32`$ use $`b=2^k`$ and a single band of singleton intervals on all odd magnitudes. The same reciprocal expansion has charge one per sign. Only the local source bits occur as ordinary literals. This gives the stated order as $w$ is bounded in this case.

**Lower bound.** Use the finite conditions [in (10)–(16) of the preceding argument](../bit-even-normalization/rank.md#bound-the-dimension-seen-at-one-window) at `68260df5f2f68456fec3daeecadb83551980562f`. Its asymptotic statement was for fixed width. Here are the substitutions with variable $w$.

Restrict each lift in the first link to $`(0,x)`$ and fix the other bits to zero. Freeze all affine and register tests. Each remaining function is a sum of ordinary conjunctions on at most $w$ raw bits. Every surviving source still fixes a first-link failure. At every fixed affine reading, the product of the $K$ residuals has degree at most $`t=wK`$ and vanishes on that fiber. Each frozen sum costs at most the original mass $A$. The finite argument applies to any positive integer $t$ of this form. In its notation take $N$ the least power of two at least $`K^3`$, and put

```math
D_0=\lfloor N/(64\cdot4097)\rfloor,\quad q=\lfloor D_0/8\rfloor,\quad
h=\log_2 N+18,\quad
a=\lfloor m/h\rfloor,\quad b_0=\lfloor n/2^h\rfloor .
```

We have $`t\le K\log_2 K\le q/2`$ eventually, and for any polynomial $A$,

```math
\log_2\!\big(4(1+A)^K\big)+q/4-90D_0\lt0 .
```

Indeed the log term is $`O(K^2)`$ and $`D_0=\Theta(K^3)`$. Thus the remaining rank condition in the earlier contradiction must fail. This yields

```math
r\gt\frac{ab_0 q}{4(2t+a)}
=\Omega\!\left(\frac{S}{wK\log_2 K}\right)
```

since $`a=\Theta(K/\log_2 K)`$ and $`b_0q=\Theta(n)`$. The earlier proof averages the square of the entire product **before** folding inputs, then tests a single signed fiber. It uses [the signed activity estimate (7)](../bit-even-violations/activities.md) at `b769f6445c7f50a804bccb5646451211723359c2`. This is an internal candidate premise. The new counterexample needs none of this lower-bound machinery.

In particular any family beating $`S/(K\log_2 K)`$ by a factor tending to infinity needs unbounded ordinary width under these rules. There is no assertion here that still larger widths cannot improve on the value at $`w=k`$.

## All settings on the same reading

There is a reading of the [new construction](list.md) allowing **every** signed odd total between $`-b`$ and $b$. Choose an interior switch batch $B$ in the second physical copy, with a complete copy before it and one after. Delete its vertex from the incidence graph on batches. The preceding slabs are connected using the first complete sweep and straight continuations. The following slabs are connected by the same argument going backwards through a later complete copy. Each of the other batches in the chosen slab meets both sides, and there is at least one such batch. Thus the remaining graph is connected.

Assign the $b$ entering and $b$ leaving bits of $B$ to give any desired odd difference in that range. All other parities can be set to zero by choosing the remaining crossing wires. Indeed the residual required parity difference on the other vertices has even sum, so it is a sum of paths there. Every such assignment has the same vector of affine readings, selecting $B$. Arbitrary lifts of each assigned bit are allowed.

Let $z$ run over the allocated settings, and freeze the path readings at this value. The polynomial of [equation (13)](list.md#print-a-fixed-list) for setting $z$ is $`F_z(D)=H_v(\sigma D)`$ in the corresponding band, with $`D=D_B`$. Unallocated words may contribute zero. Multiplying **all** residuals gives the polynomial identity

```math
\prod_z (1-F_z(D))=
\prod_{\substack{1\le d\lt b\\[0pt]d\ {\rm odd}}}
\left(1-\frac{D^2}{d^2}\right).
\qquad (18)
```

Every legal odd total zeros one factor. The product has constant term one and degree $b$. If all frozen responses were polynomials of $D$ vanishing at zero of degrees at most $u$, a cover of these same $b$ values would require $`Ku\ge b`$ by root counting. This last observation is about univariate responses only. The lower bound in (17) does not assume univariate responses.

## A sparse long refinement can be indispensable on a whole fiber

Here is a second, deliberately adverse list. Begin with the bounded-width singleton-interval list above, of width eight, with frozen sums $`F_s`$ and one shared register. At a first switch having constant inputs one fix both lifted outputs to the pair $`(0,0)`$ each. This complete forbidden pattern $C$ has change two. Choose $p$ further distinct original bits on disjoint sites and prescribe an alternating string of zeros and ones. Write $Q$ for the conjunction of $C$ and the $p$ additional literals. Its probability on the uniform lifted cube is $`2^{-p-4}`$.

Add the $`p+4`$ individual original bits as affine readings and let $I$ be the same tests as $Q$ on those readings. For every original term retain it and print one negated-coefficient copy with the extra affine guard $I$. Print one additional ordinary term $Q$ with coefficient one, independent of the register. The new frozen sums are

```math
F'_s=(1-I)F_s+Q .
\qquad (19)
```

On the consistent register they equal one pointwise since $`I=Q`$. The mass is at most twice the old mass plus one, the physical register is unchanged, and the extra readings are projections. For example $`p=K^3`$ is negligible compared with the old rank, and there are enough distinct sites. The added guard uses $`p+4`$ further affine literal occurrences per copied term.

There is a reachable joint affine reading fixing $`I=1`$. On **every** original assignment remaining in that fiber and at **every** setting, $`F'_s=1`$ solely because of $Q$. Delete the single long term, or delete all terms exceeding an ordinary width between eight and $`p+3`$. Every frozen sum there becomes zero. Hence the product of all residuals changes from zero to one throughout that fiber. Marginal rarity on the original cube does not justify width deletion after restriction. This example tests deletion only. The improvement in (9) uses the separate interval construction and no truncation.
