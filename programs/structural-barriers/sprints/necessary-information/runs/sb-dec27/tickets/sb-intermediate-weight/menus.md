# The improved class condition still does not imply short supplier lists

This test concerns [the stronger terminal condition (8)](gain.md). There are examples with an affordable first partition for which every class admits a law satisfying (8), yet the public supplier lists in that argument cannot simply be shortened to the target length. This remains true if the lists need to address only one of the two labels, chosen separately for each report, and they can ignore a small fraction of the active groups. A common reader using a different rule works at the target length on the **same partition**.

## Instance and scale

Use [the balanced cut example](examples.md#incidence) with $H$ ordinary groups per row (called $h$ there), $`n=2^{H^2}`$ symbols and $H$ even tending to infinity. Set

```math
J_0=\ln\ln H,\qquad t=\left\lceil H^3/J_0^4\right\rceil,
\qquad c=4(1-1/n),\qquad w=ctH.
```

Use the hard answer, and put $`p=\lfloor w^{3/4}\rfloor`$, $`k=32w/p`$, $`D=\ln w`$, $`J=1+\ln D`$, as in the upper proof. Then $`J\sim J_0`$ and

```math
H/k\sim J_0/(32\sqrt2),\qquad p/t=32cH/k.
```

Put $`g=2\lfloor k/2048\rfloor`$. In any optimum each term has weight at most $`4/n`$ by [the optimal weight bound](examples.md#no-optimum-avoids-tiny-weights).

Use the uniform global law and balanced rectangles. The left probabilities remain $`1/(2H)`$. The weighted logarithm has zero derivative toward every supplier, hence is maximal there.

## The first partition

Reveal the entire second row. Fix a surjection from its symbols to all $g$-sets of groups, possible since $`n\ge 2^H`$. Use the indicated set as one bin of row one, partitioning the rest into $`\lceil (H-g)/g\rceil`$ nearly equal bins. Name the bin of the actual group. Thus every $g$-set occurs and gives exactly that projection. For each row beyond the second name a bin in a fixed partition into $`\lceil H/g\rceil`$ nearly equal bins. All bin sizes in these partitions are between $`g/2`$ and $g$ eventually. The first length is at most

```math
H^2+\lceil\log_2 H\rceil+(t-1)\lceil\log_2\lceil H/g\rceil\rceil\le p
```

eventually, since $`H^2/t=o(1)`$, $`H/g=\Theta(J)`$ and $`p/t=\Theta(J)`$.

Use the uniform law on each class. This is a product, with the second row fixed and each other row uniform on its bin and on all symbols. Write $`g_u`$ for the bin size in row $u$ outside row two.

Each class is itself an intersection of complements of question supports. To exclude a group on a row use two singleton questions there with different exclusions. After fixing the second group, force its symbol by excluding the support of the question using that group and symbol. Classes are disjoint, so there is no dependence on tie breaking. There are $`2^{o(p)}`$ classes and even the uniform law on classes covers each supplier with probability at least $`e^{-p/16}`$ eventually.

## Every test in (8)

In this paragraph $h$ is the number of dyadic scales in [the improved proof](gain.md#full-gain). In particular $`h\ge 4\log_2 D`$. For any set of questions $G$ let $a$ be the class probability of admitting at least one. For $`a\le1/2`$ no question in the second row is live, since each is admitted by the whole class or by none. Omit this row from the sums. In all others only questions using a group in the corresponding projection can be active. Let $`m_u`$ count those groups occurring in $G$ in row $u$, and let $`a_u`$ be the probability of admitting a question of $G$ in that row. Then

```math
a_u\ge(1-1/n)m_u/g_u,\qquad
\sum_u m_u/g_u\le 2[-\ln(1-a)]\le4a\quad(a\le1/2).
```

Indeed the miss probabilities multiply. The live weight for each such group is at most $c$. For any of its live indices we have $`r_i=k/(2g_u)`$ and $`b_i=k/(2H)`$. Thus $`m(F,G)\le16ga`$ and $`\sum_{i\in I(F,G)}w_i r_i\le8ka`$.

Write $`\mathcal H(a)`$ for binary entropy in nats. For $`0\lt a\le1/2`$ the expression for the gain at a scale $l$ is bounded by $`\min(l,r,r^2/(al))`$. The scales below $r$ contribute in sum at most $`2r`$, those above $`r/a`$ at most $`2r`$, and the middle has at most $`1+\log_2(1/a)`$ terms. Hence

```math
d_a(r)\le (r/h)(5+\log_2(1/a))\le 9(r/h)\ln(1/a).
```

The left side of (8) is at most

```math
16ga+144\frac{H}{kh}\,ka\ln(1/a).
```

This is at most $`k\mathcal H(a)`$ eventually. Indeed $`16g/k\le1/64`$, $`\ln(1/a)\ge\ln2`$ and $`\limsup 144H/(kh)\le144\ln2/(128\sqrt2)\lt0.56`$. For $a=0$ there are no live indices in $G$. Thus the condition holds on all classes, even for tests using many rows.

## Counting the lists

Suppose a library of at most $`2^q`$ lists, each of at most $q$ suppliers, has the following property. For each class and observer table it can select either bit and some list mentioning the row's group for all but at most $`g/8`$ of the class groups having that bit. This relaxes actual question coverage. Hitting a group once does not necessarily hit all of its permitted exclusions.

Fix a table on row one with half its entries of each bit, and use just classes projecting to $`g/2`$ groups of each bit there. For a uniformly chosen such projection a given list mentions at least $`s=\lceil 3g/8\rceil`$ selected groups of one bit with probability at most

```math
2\binom qs(g/H)^s.
```

For each side, any specified $s$ distinct groups there belong to the projection with probability at most $`(g/H)^s`$ by sampling without replacement. Take a union bound over subsets of list positions and the two bits. A further union bound over the library implies

```math
1\le 2^{q+1}\binom qs(g/H)^s\le 2^{2q+1}(g/H)^s,
\qquad q=\Omega(k\log J).
```

In particular a scheme with $`q=O(k)`$ cannot rely on a public list and leave only $`O(k/\log w)`$ groups for individual supplier corrections. The same conclusion holds for constant multiples of $q$ in the list length. The counting argument does not cover corrections that can settle a whole collection of groups at once.

## Unrestricted control

For a projection of size at most $g$ the observer needs to specify only the table entries there. Draw full binary tables on $H$ positions uniformly. Each prescribed assignment on any projection has probability at least $`2^{-g}`$, and there are at most $`3^H`$ partial assignments. Thus $`\lceil 2^g(1+H\ln 3)\rceil`$ independent tables suffice with positive probability. Use one fixed such library for all first messages and rows. The reader knows its group and looks up the bit. The cost is $`g+O(\log H)=O(k)`$ with no list or private name. On this partition one projection of size $g$ forces at least $g$ bits by varying the table.

This obstruction is specific to the list requirement even among partitions passing (8). It neither forces the loss for every permitted first map nor rules out the desired communication bound.
