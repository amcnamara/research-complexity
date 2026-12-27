# How much of the report must be able to change with the supplier?

The logarithm in the [new upper bound](peeling.md) is necessary for its report format, even allowing a much more flexible choice of the bits. The obstruction uses ordinary indexing. It also shows why improving the bound requires a different format.

Use $b=1$ in the [exact model](endpoint.md). For a given chain, suppose that from $y$ alone one can specify a **menu** of at most $`2^c`$ possible reports using $r$ bits. Formally there is a public collection of at most $`2^r`$ subsets of report strings, each of size at most $`2^c`$. For each $y$, one subset contains $`B(A(x),y)`$ for every $x$. The actual choice inside it can depend arbitrarily on the first message and $y$. This includes reporting $r$ observer-only bits and $c$ other bits, with arbitrary public recoding. It allows the menus to overlap and needs no common prefix. The earlier construction has $c=1$ for the one-bit problem, since only the last label needs the supplier.

## A bound for any partition and any menus

Let $`x\in[h]^t`$, $`y=(u,V)\in[t]\times\{0,1\}^h`$, $`z=(v,i)\in[t]\times[h]`$. Require $`x_v=i`$, $u=v$, with answer $`V_i`$. The separate bit is $`V_{x_u}`$. The triangular length is $`1+t(h-1)`$ by the singleton argument in [the pair construction](pairs.md#incidence-and-two-simple-codes). Put $`d=h2^{-p/t}`$. For any integers $`0\le c\lt a\le h`$,

```math
r\ \ge\ (1-c/a)\big(h-(a-1)2^{p/t}\big). \qquad (1)
```

This holds even for a reader additionally given the first message. The comparison with such a reader below is limited to this lower bound.

Fix any first map. In each row choose a maximal collection of disjoint $a$-sets of symbols, each contained in the projection to that row of some first-message class. Different sets can have different witnessing classes. Write $`s_u`$ for the number of symbols left outside the collection in row $u$. Each class contains at most $`a-1`$ leftover symbols in its projection there, by maximality. Restrict to the product of the leftover sets. Counting words over all classes gives

```math
\prod_u s_u\le 2^p(a-1)^t.
```

Some row therefore has $`s_u\le(a-1)2^{p/t}`$. Fix it. For one menu, the tables using it realize at most $`2^c`$ patterns on each chosen $a$-set. Indeed, fix its witnessing message. Every one of those positions is legal with some supplier having that message, and a particular report fixes the answer at every such position. The decoder could even use the fixed message in this comparison.

There are $`(h-s_u)/a`$ disjoint sets. The total number of tables that can use the menu is at most $`2^{s_u+c(h-s_u)/a}`$ by multiplying the pattern counts. All $`2^h`$ tables must fit across the menus. Taking logarithms gives (1).

## At the requested budget

For integers $`j\ge2`$, take

```math
h=2^{2j},\qquad
t=\lceil h^3/j^4\rceil,\qquad p=tj,\qquad R=\lceil p^{4/3}\rceil .
```

Then $`p=\lfloor R^{3/4}\rfloor`$, $`R\ge th`$ and $`R\sim(h/j)^4`$, as in [the rounding calculation](pairs.md#putting-the-gap-at-the-specified-budget). Here $`d=\sqrt h`$. Taking $`a=2c`$ for $`1\le c\le d/4`$ gives

```math
r\ge h/4=\Omega(R^{1/4}\log R).
```

In fact for $`c=o(d)`$ one has $`r\ge(1-o(1))h`$, by taking $`a=\lceil\sqrt{(c+1)d}\rceil`$ in (1) for large $j$. Thus if only $`o(\sqrt h)`$ bits may depend on the supplier, in any fixed public locations, the observer-only portion must already have nearly $h$ bits.

Even without a specified format, suppose a report has $q$ bits and, for each $y$, takes at most $L$ different values as $x$ varies. Listing the possible values and padding by repetition gives $`r=Lq`$, $`c=\lceil\log L\rceil`$. Consequently for $`q=O(R^{1/4})`$ this instance needs $`L=\Omega(\log R)`$. This follows from $`Lq\ge h/4`$ when $`c\le d/4`$, and otherwise directly from the size of $L$.

**Unrestricted control.** The exact private optimum on the same instance is $d$. Give the bin of each supplier symbol using $j$ bits per row, in one fixed partition into $d$ equal bins. Report all $d$ bits of the relevant bin in public within-bin order. The reader knows the offset of its index. Conversely some first class projects onto at least $d$ symbols in one row by the product count $`h^t\le2^p d^t`$ with equality here. Strictly smaller projections everywhere would violate that count. All binary assignments to these symbols are distinguishable. The optimum is therefore much smaller than the menu lower bound for small $c$. This rules out an inference from (1) to an unrestricted separation.
