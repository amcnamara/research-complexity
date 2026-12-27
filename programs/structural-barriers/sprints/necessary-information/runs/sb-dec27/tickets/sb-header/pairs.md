# Reoptimizing both encoders still leaves a cost for privacy

Use the [exact model](endpoint.md) with $b=1$. There are infinitely many $R$ at $`p=\lfloor R^{3/4}\rfloor`$ for which one task has the following two optima.

* If the reader also receives $`A(x)`$ for free, the report costs exactly two bits.
* If the reader receives only $z$ and the report, the report costs between $m$ and $`m+1`$ bits, with $`m\sim(\log_2 R)/4`$.

The first map is optimized separately in the two models. The private bound here is below $`R^{1/4}`$. This distinguishes the models at the requested budget while leaving room for the proposed worst-case upper bound.

## Incidence and two simple codes

Fix integers $`m\ge2`$, $`h=2^m`$, $`t\ge1`$, $`p=t(m-1)`$. A supplier has $`x\in[h]^t`$. An observer has $`(u,V)\in[t]\times\{0,1\}^h`$. A reader has $`(v,S)`$ with $`v\in[t]`$ and $S$ a singleton or pair in $`[h]`$. The tests and output are

```math
P(x,(v,S))\iff x_v\in S,\qquad Q((u,V),(v,S))\iff u=v\ \land\ V\text{ is constant on }S,\qquad f=V|_S\text{ evaluated at any member}.
```

The first separate code uses no message. The second sends $`V_{x_u}`$. Triangular length is exactly $`1+t(h-1)`$. The first word rules out its symbol in every row for all later questions. Each later diagonal uses a new symbol in its question's row. Conversely start with the all-ones word, ask for a singleton one in any row, then change a single coordinate of that word in turn to each other symbol, asking for that singleton in the changed row.

Pair the symbols in a fixed public order and have the supplier give the pair index for every row. With the extra free message the reader knows the pair at $v$. The observer sends the two table bits at the pair for $u$. On a legal input the reader can use any member of the intersection with $S$. With a private message, repeat the single relevant pair index in $`m-1`$ bits and send the same two bits. Both codes meet the supplier budget. Even with the free message, some class has two possibilities in some row because $`2^p\lt h^t`$. Singleton questions there force all four patterns, proving the two-bit optimum in that model.

## A matching forced by every first message map

For each row $u$ form a graph on $`[h]`$. Join two distinct symbols if both occur in this row in some common first-message class. If every row had a matching of maximum size strictly below $`h/4`$, remove the endpoints of such a matching in each row. The remaining sets would be independent, of sizes strictly above $`h/2`$. The product of those sets has more than $`(h/2)^t=2^p`$ words. Two different words in that product sharing a first message would give an edge inside one of the independent sets, a contradiction.

Fix a row $u$ with a matching $`e_1,\ldots,e_n`$ of size $`n\ge h/4`$. For each $i$ choose any message $`c_i`$ witnessing $`e_i`$. It is immaterial whether different edges have different messages.

For $`c_i`$ use two observer tables on row $u$. On $`e_i`$ they take the two nonconstant patterns, in either order. On **all earlier edges** both tables are one. On **all later edges** both tables are zero. Fill the rest arbitrarily. Allow also a zero pattern on the first edge and a one pattern on the last edge, with the same rules off that edge.

All $`2n+2`$ reports must be different.

1. For the same edge, any difference on the edge is detected by a singleton and a supplier in the witnessing class.
2. For $`i\lt j`$ select a zero endpoint of $`e_i`$ in the earlier table and a one endpoint of $`e_j`$ in the later table. These endpoints exist including the extra patterns. Take their unordered pair as $S$. The earlier table is zero on both endpoints and the later one is one on both. The earlier class has a supplier meeting $S$ at the first endpoint, the later class has one meeting it at the second. With the same reader question $`(u,S)`$ opposite answers are compulsory.

Consequently $`2^q\ge2n+2\gt2^{m-1}`$ and $`q\ge m`$. The second comparison is exactly where a public first message would invalidate the proof. For singleton questions alone the fixed pairing lets a private reader select either of the two reported bits using the public within-pair order.

## Putting the gap at the specified budget

Let $m$ grow, and take

```math
t=\left\lceil\frac{h^3}{(m-1)^4}\right\rceil,\qquad
p=t(m-1),\qquad R=\lceil p^{4/3}\rceil.
```

Then $`R\ge th`$ since $`t(m-1)^4\ge h^3`$. Also $`p\le R^{3/4}\lt p+1`$, as consecutive positive integers raised to the power $`4/3`$ differ by more than one. Finally $`R\sim(h/(m-1))^4`$. This gives the stated asymptotic and keeps the actual length asymptotic to $R$.
