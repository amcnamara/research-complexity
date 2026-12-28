# Two suppliers with enough columns determine the candidate cheaply

Fix one proposed common negative and actual suppliers matching the [level messages](../tape2-prefix-donors/levels.md). Use the notation of [the general recovery bound](recovery.md). If there are only $J$ distinct YES prefixes, then at **every** matching suffix

```math
 S\lt C(Vs_T)\le O_{\mu,\epsilon,b}(S\ell)=O_{\mu,\epsilon,b}(B).
 \qquad (14)
```

This applies to **two** prefixes at $J=2$. It is independent of the number of hidden error locations. The two suppliers may have different circuits, different suffixes and different hidden errors, including errors absent from the candidate. The claim uses the positive labels for the two circuits. The lower endpoint uses the negative label. The intact adjustment gives the separate [lower estimate](restriction.md#the-loss-bound-on-one-circuit) for the price of each supplier.

## Why two prefixes suffice for reconstruction

Assign each of the $K$ columns to one actual positive prefix matching on that column. The [pointwise column bound](../tape2-prefix-donors/levels.md#why-reusing-the-same-positive-prefix-fails) puts at most $r$ columns in any one class. For exactly $J$ prefixes every class has size $r$. Take **any two** classes $A_1,A_2$ and call their positive prefixes $Y_1,Y_2$. Fix one circuit of size at most $S$ from one actual column in each class. Its prefix applies unchanged throughout that class.

Fix a unit at the last required level. Write $V_0,U_1,U_2$ for the field polynomials of its raw data on the three prefixes in normalized order, without subtracting the prediction. For $j=1,2$ set

```math
 d_j=U_j-V_0,\qquad
 M_j(X)=\prod_{i\in A_j}(X-\alpha_i).
```

The raw polynomials are independent of the column within a class. By (8) in [the measurement proof](recovery.md#reading-the-difference-from-a-local-measurement), at each assigned index either the raw arrays agree, or both evaluations agree with the same prediction. Hence $`M_j\mid d_j`$. This statement concerns the difference with the candidate, including when the supplier alone is erroneous.

All intervals except the first have degree bound strictly below $r$, so $`d_j=0`$ on them. In the first interval $`d_j=a_j M_j`$ for some scalar, possibly zero. In particular the **entire** difference of the two positive prefixes is confined to these first intervals. In each such interval

```math
 U_1-U_2=a_1 M_1-a_2 M_2 .
 \qquad (15)
```

Both $`M_j`$ are monic of degree $r$ and they differ since their nonempty root sets are disjoint. Choose a fixed lower coefficient $w$ at which they differ. Reading just the coefficient of degree $r$ and the one of degree $w$ on both sides of (15) gives an invertible two by two linear system. The determinant is the difference of the two lower coefficients up to sign. Recover $`a_1`$ and answer the requested bit of $`V_0=U_1-a_1 M_1`$. In particular the procedure never has to guess which class, if any, concealed an erroneous candidate frame.

These two positions are common to all units. Route addresses as in [the general recovery calculation](recovery.md#circuit-price). There are $4\ell$ bit lookups at the two circuits plus a direct output query. The fixed linear system, field operations and address routing cost polynomial in $n$. Selecting a stored coefficient of $`M_1`$ by its degree costs $`O(K\,\mathrm{poly}(n))=o(S)`$. Supply the other intervals, literal and nonfield data from one of the two circuits. The target suffix comes from a fixed original YES on the target column. This proves (14), without needing the differing positions to form a circuit of their own.

## A tradeoff with the number of positive prefixes

More generally take disjoint nonempty assigned sets of sizes $t_1,t_2$ with $`t_1+t_2\gt r`$. Put $`d=2(r+1)-t_1-t_2`$ locally. For a unit of length $l$ the two spaces of polynomials of degree below $l$ vanishing on the respective classes have dimensions $`\max(0,l-t_j)`$ by division by the monic products above. Their intersection is zero since the union has more than $r$ points. Thus taking the difference is injective on the product of the two spaces. This is [pairUnique](Intact.lean). In their image some set of at most $d$ coefficient positions determines both unknown polynomials linearly, by selecting independent rows in a matrix for the difference.

Hardwire these positions for the at most three interval lengths. The linear map from those selected coefficients to any one requested coefficient of $`d_1`$ can be tabulated with $`O(K^2\ell)`$ bits. Even expanding the gates for selecting the map at each address and applying it costs only $`O(K^2\,\mathrm{poly}(n))=o(S)`$. This gives

```math
 C(Vs_T)\le O_{\mu,\epsilon,b}\big(S\ell(2+2r-t_1-t_2)\big).
 \qquad (16)
```

If the number $s$ of used prefixes satisfies $`J\le s\lt2J`$, the two largest classes have sum at least $2K/s\gt r$. This gives (16) with $2K/s$ in place of their sum. For many very small classes [the sampling proof](recovery.md) still works. Nothing in this argument converts a price higher than $S$ to a legal YES or establishes that any chosen candidate is negative.
