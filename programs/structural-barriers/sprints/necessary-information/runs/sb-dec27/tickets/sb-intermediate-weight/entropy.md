# A double logarithm in place of the logarithm

Use the [finite exact model](integer.md) with **any** fractional rectangle cover of weight $w$ for $P$. At $`p=\lfloor w^{3/4}\rfloor`$ there is a common deterministic reader with

```math
|A|\le p,\qquad |B|=O\left(w^{1/4}\big(1+\ln(1+\ln w)\big)^3\right).
```

All constants are absolute. There is no assumption on the number or smallest weight of the terms. This improves the [previous general estimate](comparison.md#two-nearby-guarantees) when triangular length is comparable to $w$. It still leaves a factor diverging with $w$.

The idea is to measure the **average** drop over the two outcomes of a test under a changing distribution on suppliers. This controls the entropy of a leaf for every initial distribution. A second argument turns that conclusion into a fixed maximum length. Two kinds of witnesses then handle each observer input. A public sample handles rectangles with enough probability under one global law. A few unions of question sets handle the rest, even if no short list of public suppliers works.

## Parameters and notation

It suffices to take $w$ sufficiently large. For bounded $w$ greedily choose suppliers admitting a new question until all incident questions are covered. At most $w$ choices suffice by triangular length. Send the labels of these suppliers, with a silent first link.

Use positive terms $`(U_i\times V_i,w_i)`$ with nonempty sides. Write $`\omega`$ for their weight measure. For a supplier class $F$ write

```math
\begin{aligned}
A_G&=\{x\in F:\exists z\in G,\ P(x,z)\},\\[0pt]
I(F,G)&=\{i:U_i\cap F\ne\varnothing,\ V_i\cap G\ne\varnothing\},\\[0pt]
m(F,G)&=\omega(I(F,G)).
\end{aligned}
```

Removing $`A_G`$ from $F$ kills every index in $`I(F,G)`$. For any probability $`\nu`$ supported on $F$, coverage gives

```math
\nu(A_G)\le\sum_{i\in I(F,G)}w_i\nu(U_i). \qquad (1)
```

Set $`k=32w/p`$, $`D=\ln w`$, $`J=1+\ln D`$. Choose a global probability $`\mu`$ on suppliers maximizing $`\sum_i w_i\ln\mu(U_i)`$. By the [derivative toward a point](integer.md#assign-costs-and-cover-the-suppliers), every supplier $x$ satisfies

```math
\sum_{i:x\in U_i}\frac{w_i}{\mu(U_i)}\le w.
```

Put $`b_i=k\mu(U_i)\gt0`$ and $`r_i=k\nu(U_i)`$. The global numbers $`b_i`$ never change. Averaging the derivative bound gives

```math
\sum_i w_i r_i/b_i\le w. \qquad (2)
```

## A test on the class and its distribution

Take dyadic scales beginning at $`u=1/(64J)`$, doubling through the first scale at least $`T=D^2`$. Let $h=O(J)$ be their count. Define

```math
f(r)=\frac1h\sum_l\frac{lr}{l+r},\qquad
g(r)=f(r)-rf'(r)=\frac1h\sum_l\frac{lr^2}{(l+r)^2},
```

where $l$ ranges over these scales. The function $f$ is concave on the nonnegative axis, $`0\le f(r)\le r`$ and $`f(0)=0`$. For $`u\le r\le T`$ one scale is between $r$ and $`2r`$, so

```math
g(r)\ge r/(9h). \qquad (3)
```

With natural logarithms let $`H(a)=-a\ln a-(1-a)\ln(1-a)`$ using the zero convention. Call a pair $`(F,\nu)`$ good if for **every** set of questions $G$ with $`a=\nu(A_G)\le1/2`$,

```math
M(G):=\sum_{i\in I(F,G)}w_i\left(1+\frac{g(r_i)}{b_i}\right)\le 2k H(a). \qquad (4)
```

The measure of the class is allowed to vanish on some of its members. In particular (4) at zero is a real constraint.

## The first message

For any starting probability on $X$, begin at $F=X$ with that probability for $`\nu`$. While (4) fails choose a violating $G$. Branch according to whether the supplier belongs to $`A_G`$. On the negative branch remove $`A_G`$ from $F$. On the positive branch **keep the entire current class**. Use the corresponding conditional probabilities on both branches, omitting zero probability branches. In the positive case the support of the conditional law strictly shrinks. In the negative case the class strictly shrinks. Both sizes are nonincreasing, so this tree is finite.

Use the potential

```math
\Phi(F,\nu)=m(F,Z)+\sum_i w_i f(r_i)/b_i\le 2w
```

by (2). The expected loss of the first term is at least $`(1-a)m(F,G)`$. For the second term the conditional arguments have mean $`r_i`$, so no summand increases in expectation. For a charged index the argument on the negative branch is zero. The tangent line at $`r_i`$ exceeds $`f(0)`$ there by $`g(r_i)`$. It dominates $f$ also at the positive argument. Thus the expected drop is at least

```math
(1-a) M(G)\gt kH(a).
```

This includes $a=0$. [Drop.lean](Drop.lean) checks the tangent and conditional loss inequalities at each scale, including the estimate in (3). [The finite replay](entropy.py) tests the conditional losses and leaf entropy with positive branches keeping the original class. The expected sum of the split entropies is the entropy of the reached leaf, by multiplying conditional probabilities down each path and taking negative logs. Telescoping the potential gives leaf entropy at most $`2w/k=p/16`$. Some leaf has probability at least $`e^{-p/16}`$. Its class contains all suppliers reaching it, including in the presence of the enlarged positive branches.

Consider all nonempty classes obtained by intersecting complements of question supports, allowing the empty intersection. Keep those admitting a good law. This finite family is fixed independently of the starting probability. We have shown that every distribution gives some such class mass at least $`e^{-p/16}`$. Finite minimax gives a distribution on those classes covering every point with probability at least $`e^{-p/16}`$. The ranges of classes containing a given supplier have VC dimension at most triangular length, hence at most $w$. Indeed on shattered classes choose suppliers excluded from exactly one class each. A question used to exclude each chosen supplier is missed by all the others.

Apply the [finite sampling estimate](https://github.com/amcnamara/research-complexity/blob/7136a487f10e3d50753f4182551f74229aacc842/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-growing-labels/sampling.md#a-sampling-fact) with error $`e^{-p/16}/2`$. A covering list exists of size $`O((w+1)(p+1)e^{p/8})\le 2^p`$ for all sufficiently large $w$. Fix it and a good law on each listed class. Send the first containing index. The observer uses the listed class, which may contain more suppliers than those actually sending this index. This proves the **maximum** first length.

## Public samples

Call an index frequent if

```math
b_i\ge b_*:=1/(500 h J).
```

There is a public library of polynomially many lists of length
$`N=\lceil 10 k J/b_*\rceil=O(kJ^3)`$ such that for every set $S$ of frequent indices of weight at most $`2k`$, some list misses left sides of weight at most $`3k/D^8`$ in $S$.

Indeed a list of $N$ independent samples from $`\mu`$ misses the left side of a frequent index with probability $`\pi_i\le e^{-10J}\le D^{-10}`$. For $`n=\lceil w^4\rceil`$ independent lists, let $`\widehat\pi_i`$ be its empirical miss fraction. By the variance bound,

```math
\mathbb E\sum_i w_i|\widehat\pi_i-\pi_i|\le w/\sqrt n\le 1/w .
```

Fix an outcome attaining at most this bound. The average missed weight on any such $S$ is at most $`2k/D^{10}+1/w\le3k/D^8`$. This proves the assertion without counting the indices.

## The remaining questions

Given a listed class and observer value $y$, take the two sets of permitted, incident questions forcing the respective labels. Their supplier supports are disjoint by the two identities. Choose a side $E$ forcing label $j$ with $`\nu(A_E)\le1/2`$. Write $B'$ for the opposite set. By (4), $`m(F,E)\le 2k`$. Choose the public list above on the frequent indices in $`I(F,E)`$.

In addition select $`\lceil k/D\rceil`$ suppliers from $F$ so that they miss very little of the indices with $`r_i\gt T`$ in $`I(F,E)`$. In fact independent draws from $`\nu`$ miss each such index with probability at most $`e^{-r_i/D}`$. Since $`r e^{-r/D}\le D^2 e^{-D}`$ on this range, there is a choice for which

```math
\sum_{\substack{i\in I(F,E),\ r_i\gt T\\[0pt] U_i\ {\rm missed}}} w_i r_i\le 2k D^2 e^{-D}. \qquad (5)
```

These additional suppliers need not be in a public library.

Let $G$ consist of the questions of $E$ admitted by none of the suppliers from either list. All indices in $`I(F,G)`$ are missed by both lists, by completeness. We claim

```math
m(F,G)=O(k/D). \qquad (6)
```

Put $`a=\nu(A_G)\le1/2`$. If $`a\le D^{-2}`$, (4) and $`H(a)\le a\ln(\mathrm e/a)`$ immediately give (6). Otherwise $`H(a)\le 2Ja`$, so $`M(G)\le 4kJa`$. Bound the sum of $`w_i r_i`$ on $`I(F,G)`$ as follows.

* Terms with $`r_i\lt u`$ contribute at most $`u M(G)\le ka/16`$.
* Terms with $`u\le r_i\le T`$ and $`b_i\lt b_*`$ contribute at most $`9h b_* M(G)\le(36/500)ka`$ by (3).
* The other terms with $`r_i\le T`$ contribute at most $`3kT/D^8=3k/D^6`$ by the public list.
* For $`r_i\gt T`$ use (5).

This contradicts (1) after multiplying it by $k$, since $`a\gt D^{-2}`$ and $D$ is sufficiently large. Thus (6) holds.

## Reporting the two parts together

Send the bit $j$, the public list index and the actual separate labels on that list. Every question hit there can be answered immediately using a listed witness. On permitted questions all witnesses give the required answer under $`D_2`$.

The additional suppliers cover part of $E$. For $G$ greedily add suppliers in $F$ admitting a new question of $G$ until all are covered. Their diagonal incidences form a triangular list of length at most $`m(F,G)`$. Keep only those suppliers from the two nonpublic lists that admit some question of $E$. In all there are $`O(k/D)`$ such suppliers. None admits a question of $B'$.

For each of them use [the interval construction](unions.md#a-polynomial-list-before-taking-unions) with the normalized optimal cover as the distribution. Equivalently apply its proof to the given cover of weight $w$. A single public list of polynomial size contains, for every required supplier $x$ and opposite set $B'$, a union containing all of $`C_x`$ and missing $B'$. Send the indices of these unions in padded slots. This costs $`O((k/D+1)\log(w+1))=O(k)`$ bits. The reader uses $j$ on their union and $`1-j`$ elsewhere for questions not already answered by the public list. Questions with equal outputs on both labels work in either case.

All fields can be fixed and padded according to the worst bounds. The reader never sees the selected class, its distribution or any privately chosen supplier. The dominant cost is the $`O(kJ^3)`$ public labels.
