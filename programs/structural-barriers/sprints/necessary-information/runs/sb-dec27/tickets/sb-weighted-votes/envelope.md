# Worst cost under a weight cap

Fix $`0\lt\delta\lt1`$. For a real cap $`W\ge1`$ and integer $`b\ge1`$ take the supremum of the optimal common report length over the [stated tasks](proof.md) with $`w\le W`$. Either give each task first budget $`\lfloor\delta w\rfloor`$ or give every task $`\lfloor\delta W\rfloor`$. For both choices the supremum is

```math
\Theta_\delta\big(b\min\{b,W\}\big).
```

The [main theorem](proof.md) gives $`O_\delta(b^2)`$ at the smaller budget. Its first-hit list also gives $`b\lfloor W\rfloor`$ without a supplier message. For the lower bound it suffices to address the larger budget.

One supplier with all questions legal and an arbitrary $b$-bit observer string queried at one position requires $b$ report bits and weight one. This gives the asserted order if $`b\lt144`$ or $`W\lt12`$. Otherwise put

```math
\ell=\lfloor b/3\rfloor,\quad
d=\min\{\lfloor b/48\rfloor,\lfloor W/4\rfloor\},\quad
n=2^\ell,\quad
t=\lfloor W/(4d)\rfloor.
```

Use [the exclusion comparison](examples.md#incidence-and-covers) with these parameters, table alphabet $`n^2`$ and the index tag on $b$ bits. The argument there works unchanged with $`3\ell\le b`$ bits for a position and a table entry. In particular $`d\ge3`$, $`\ell\ge16d`$, $`W/(8d)\le t\le W/(4d)`$ and $`td\le w\le4td\le W`$. Thus even the larger budget is at most $`8td`$. A largest first class has at least $`2^{(\ell-8d)t}\gt d^t`$ suppliers.

Some row therefore forces all $`n^{d+1}`$ table reports by the same pairwise exclusion test. The cost is at least $`\ell(d+1)`$ bits. Here $`\ell\ge b/4`$ and $`d\ge\min\{b,W\}/96`$. This proves the lower bound across the full parameter range. It is a worst-case comparison, and the same domain with the control output still costs $b$.
