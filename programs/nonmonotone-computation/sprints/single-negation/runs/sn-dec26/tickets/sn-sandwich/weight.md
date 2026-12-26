# One bound for all record sizes at a shared gate

The [separation proof](separation.md) counts closed families above any prescribed intersection, with one bound for each pair of sizes. The following strengthening handles all sizes at once. It is enough to use the [moment estimate](moment.md) for arbitrary distributions, as proved there.

## Weighted extension bound

Let $\mathcal A$ be the minimal records of a closed family and $w$ the product of the vertex and marker weights of the moment estimate. For **every** set of atoms $C$,

```math
 L(C)=\sum_{T\in\mathcal A,\ T\supseteq C}\frac{w(C)}{w(T)}\le1. \qquad (1)
```

There is no legality assumption on $C$. A nonzero sum already implies legality. Choose $D$ maximizing $L$. If the maximum is zero we are done. Otherwise, above $D$ choose $T$ with probability proportional to $`1/w(T)`$. For $E$ disjoint from $D$,

```math
 \Pr[E\subseteq T\setminus D]=\frac{L(D\cup E)}{w(E)L(D)}\le\frac1{w(E)} .
```

Any nonempty request intersecting $D$ is impossible. If all these $T$ strictly contain $D$, the remainder law thus satisfies the moment hypothesis. Conditioned on $D$ hitting, some member of the family hits with probability at least $`1-q^{-12r}`$. Closure forces a member below or equal to $D$, contradicting minimality of its strict extensions. So $D$ itself is present and is its only extension, giving $L(D)=1$. This proves (1).

[Weight.lean](Weight.lean) proves the maximizer and bound for an arbitrary finite atom set, positive multiplicative weights and an antichain. Its `closed` premise says that a nonempty fiber with the displayed spread property forces a member contained in the core. If the core itself is a member that implication is automatic. Otherwise it follows by the preceding application of the moment estimate. This probabilistic step is by hand.

For fixed numbers $a,b$ of additional vertices and marker labels, each summand in (1) is $`1/(s^a t^b)`$. Thus (1) implies the earlier count. It also gives a direct bound at AND. Take two closed minimal families $\mathcal A,\mathcal B$. For $`T\in\mathcal A`$, group $`U\in\mathcal B`$ according to $`C=U\cap T`$. Multiplicativity and (1) for the second family give

```math
 \sum_{U\in\mathcal B}\frac1{w(T\cup U)}
 =\frac1{w(T)}
   \sum_{C\subseteq T}\ \sum_{U\in\mathcal B,\ U\cap T=C}\frac{w(C)}{w(U)}
 \le\frac{2^r}{w(T)} .
```

Extend the product weight to arbitrary atom sets in this display, even when a union is illegal. Sum over $T$ and use (1) for the first family at the empty core. A legal union of size above $r$ hits on a positive test with probability at most $`q^{-r/6}/w(T\cup U)`$. Illegal unions cannot hit. Thus the entire local loss costs at most $`2^r q^{-r/6}`$. Even if both inputs are the same physical gate, this accounts for all pairs of records.

## A sufficient range for the hand estimates

The following margins work already for primes $`q\ge2^{6000}`$. The threshold is only a convenient common bound.

* $`r\ge64`$, $`2h+1\le2001q^{1/1000}\le q^{3/1000}`$, $`d\le q^{4/1000}`$, $`N\ge q/2`$ and $`k-1\ge q^{1/3}/2`$. Thus $`d\le N`$, $`2r^2/(k-1)\lt1/2`$, and both positive ratios $`s/k`$ and $`td/(Nq)`$ are at most $`q^{-1/6}`$.
* In the touch estimate $`2hr(2h+1)q^{-1/8}\le q^{-118/1000}`$. Use $`\exp(x)-1\le2x`$ on $`0\le x\le1`$. In the even moment, $`72(2h)^2\le q^{8/1000}\le q^{1/60}`$.
* There are at most $`(r+1)(q^2+q)^r\le(4q^2)^r\le q^{3r}`$ records. For the original AND estimate $`(r+1)^4 2^r\le 2^{5r}\le q^{r/24}`$. The number of different raw leaves and constants after fixing selectors is at most $`2q^2\le q^{r/20}`$.
* These margins give the two strict final probability inequalities in the [gate count](separation.md#counting-each-shared-gate-once). The finite tests in [field.py](field.py) check identities at much smaller sizes. They do not certify this asymptotic argument.
