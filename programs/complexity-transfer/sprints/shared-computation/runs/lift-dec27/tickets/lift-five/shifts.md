# Removing the adaptive choice at five losses

[Model and reduction to mixed tables](split.md) · [The four-loss boundary for the earlier transfer](transfer.md) · [Restrictions and one-way implications](paths.md)

For any contradictory list $G$ of clauses of width at most three let $D(G)$ be the minimum size of a rooted binary covering rectangle DAG, **including** its terminals, for finding a clause violated by $`a\oplus z`$ on the full product of the two bit strings. Clauses retain occurrence labels. A restriction deletes satisfied clauses and the fixed false literals of the others. An empty clause is a valid answer.

## Five ordinary variable restrictions suffice

Let $E$ range over lists of at most five additional forbidden tuples $(c,u)$ on original scopes $`S_c`$, excluding the original falsifying tuple $`s_c`$ of that occurrence. In $`F\cup E`$ the added occurrences are separately labeled. The augmented list need not be minimal or regular. For each added tuple select **one** of its three variables and set that bit to the opposite of the tuple bit. Keep only consistent selections. Let $`\mathcal B(E)`$ consist of the resulting restrictions, with the empty restriction for an empty list. These sets are nonempty since five cylinders of mass one eighth cannot cover the cube. Define

```math
R=\min_E\max_{\rho\in\mathcal B(E)}D(F|_\rho),
\quad D_*=\min_E D(F\cup E),
\quad T=(N+1)\sum_{j=0}^{5}\binom{7p}{j}.
```

For the [original full model](split.md) with arbitrary redesign and sharing,

```math
R\le D_*\le 6^5(R+6),
\qquad
g_5(V)\le D_*+64N,
\qquad
D_* \le T\bigl(g_5(V)+1\bigr)-1+L+80. \qquad (1)
```

In particular the full polynomial question is equivalent to finding one list whose at most $`3^5`$ resulting ordinary XOR restrictions all have polynomial cost. An exponential lower bound is equivalent to **every** such list admitting one exponentially hard restriction, with a uniform exponent. At most five original variables are fixed in any one restriction. This removes both the adaptive map and the extra output labels from the lower-bound test. No assumption of a common hard restriction across lists is necessary.

**First comparison.** Fix $E$ and any $`\rho\in\mathcal B(E)`$. Pin the selected variables of $a$ to $`\rho`$ and of $z$ to zero. Pull back each rectangle of the augmented graph. Every added occurrence is satisfied and any nonempty sink identifies an original restricted clause. This gives the lower comparison for each list.

Conversely check its extra tuples successively. For each tuple read XOR bits in a fixed order, by one binary address query on each side per bit. If all three match, return that extra label. At the first mismatch retain just that variable and its two queried values, alongside the previously retained mismatches. Forget all preceding matches of the current tuple. The next rectangle fixes the recorded bits and otherwise allows the full product. These are valid enlargements because every checked extra already has a retained mismatch. Discard inconsistent or empty cases. After all checks, run the ordinary restricted graph on the free coordinates and return its original label. This is valid for arbitrary values of forgotten bits.

Each check has at most six continuing states (three mismatch locations and two possible address pairs at each), with at most $`3(1+2+4)=21`$ query nodes and eight success leaves. If $r$ is the maximum restricted cost, the resulting count for $m$ checks is at most $`6^m r+29\sum_{j=0}^{m-1}6^j\le 6^m(r+6)`$. The bound permits disjoint copies. Taking the best list gives the first comparison in (1).

**From a fixed list to the adaptive model.** On mixed tables each original word identifies its offset $z$. For an added $(c,u)$ erase the port $`(c,u\oplus z|_{S_c})`$. At an augmented XOR sink the violated tuple $u$ is fixed. On a nonempty rectangle with $`(a\oplus z)|_{S_c}=u`$ the row tuple is already fixed, by holding any one column constant. That row tuple names a legal physical port, for an original or added occurrence alike. Thus the [rectangle conversion](split.md#what-remains-on-all-mixed-words) gives at most $`D_*`$ gates. Combine with the constant-table separator for the second comparison in (1).

**From an arbitrary separator to a fixed list.** Write $`P_d`$ for the permutation XORing each port address with $`d|_{S_c}`$. It sends $X(a)$ to $`X(a\oplus d)`$ and $Y(z)$ on mixed tables to $`Y(z\oplus d)`$. Take an optimum circuit $f$ and its chosen map. Normalize each mixed column's loss set by $`P_z`$. The result is one of at most $`Q=\sum_{j=0}^5\binom{7p}{j}`$ potential lists, because each canonical block has seven ones. Some list $E$ occurs on a set $B$ of offsets of density at least $1/Q$. Denote by $w$ the mixed word at offset zero with exactly $E$ erased. Then $`f(P_z w)=0`$ for $`z\in B`$.

Choose $T$ independent uniform shifts. The probability any one offset misses $B$ on all translates is at most $`e^{-T/Q}`$. Since $`2^N e^{-(N+1)}\lt1`$, some **fixed** list of shifts $`d_1,\ldots,d_T`$ works for every offset. Hardwire it. The circuit

```math
f'(x)=\bigwedge_{j=1}^T f(P_{d_j} x)
```

accepts all rows and rejects $`P_z w`$ for **every** $z$. It uses at most $`T(g_5(V)+1)-1`$ physical gates. Permutations are just input wiring. No runtime randomness, column classifier or extra input is used.

Make one covering rectangle per gate and used input for this separator on $`X(a),P_z w`$. At input $(c,t)$ the rows fix $t$. Bob can determine which of the original or added prohibitions is violated by computing $`u=t\oplus z|_{S_c}`$. If block $c$ has $`e_c`$ additions, split this leaf by Bob into at most $`1+e_c`$ outcomes. Its cost including sinks is at most $`1+2e_c`$. There are at most eight physical input leaves per block, shared across all copies, giving at most $`L+16|E|\le L+80`$ nodes besides gates. This proves (1). The fixed list is fixed **in XOR coordinates**. Erasing the same physical positions on every negative is a different operation.

## What survives at four

On $`V_\oplus`$ alone the same argument applies with four replacing five throughout, $L+64$ replacing $L+80$, and no additive $64N$. To address the full product without assuming a mixed reduction, the following simultaneous version works.

Use a profile $`\pi`$ giving for each variable either a mixed table in standard orientation or one of the two constant tables. Let $`Z_\pi`$ be the set of zero ports of its canonical word. Every negative is a translate of such a word. Keep **all** offsets $z$ even for constant tables, where some offsets act trivially. For each profile allow a fixed list $`E_\pi`$ of at most four ports outside $`Z_\pi`$. Let $`D_{\rm prof}`$ minimize the cost of **one shared** rectangle DAG, jointly over these lists, with Alice input $a$, Bob input $(\pi,z)$, and answer $(c,u)$ such that

```math
u=(a\oplus z)|_{S_c},
\qquad (c,u)\in Z_\pi\cup E_\pi.
```

Then with $`T'=(3N+1)\sum_{j=0}^{4}\binom Lj`$,

```math
g_4(V)\le D_{\rm prof}\le T'(g_4(V)+1)-1+15L.
```

Indeed a sink still fixes the physical tuple on its row side. When the same negative has many presentations, choose one presentation once and erase its prescribed translate. The circuit read from the graph rejects even the edited images for the other presentations. Conversely normalize a given map by the entire offset for every presentation. Choose a most frequent normalized list separately for each profile. One common collection of $T'$ shifts hits all the chosen classes at every offset by the same union bound, now using $`3^N 2^N e^{-(3N+1)}\lt1`$. The AND of translated circuits works simultaneously. Refine each physical input leaf by Bob's computed tuple, with at most eight possibilities, hence at most fifteen nodes. All labels fit in $`\lceil\log_2 L\rceil`$ bits. [Shift.lean](Shift.lean) checks the shift identities, simultaneous AND argument given the hitting shifts, and the fixed physical tuple at a sink.

One may omit entire orbits already handled by the [split circuit](split.md), paying at most $64N$ additional gates. The four-loss test still permits different lists across the remaining profiles, with a single graph required to serve them. Taking a maximum of separate graph costs would omit this sharing requirement.
