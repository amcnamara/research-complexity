# Fixing the entire source before the period

The [quadratic witness](proof.md) can depend on the proposed period $P$. There is also a **single source plat per degree**, independent of $P$, at the expense of a larger polynomial. Only the choice of which slot to edit needs to depend on the missing factor and residue.

**Corollary.** For each $k\ge5$ there is an oriented knot plat with at most $88k^3$ strands, $2404000k^4$ crossings and a list of at most $4k^2$ distinguished slots of initial exponent at most $30$. It has the following equivalence for every positive even $P$.

1. $2\exp(A_k)\mid P$.
2. Increasing any one of the listed exponents by $P$ preserves the number of connected cover classes of degree $k$ over the base after preferred $1/15$ surgery.

Only one slot is changed in each comparison. Sufficiency is [the parent upper bound](../connected-period/proof.md#upper-bound-and-small-degrees).

## Building the list

For $k\ge6$ let $r$ range over the largest power at most $k$ of each odd prime up to $k$, together with the largest power of two at most $k-2$. For each such $r$ take all even integers $Q$ satisfying

```math
0\le Q\lt 2\,\mathrm{lcm}(4,r),\qquad 2r\nmid Q.
```

There are $m\le4k^2$ entries $(r,Q)$ since there are at most $k$ primes and at most $4r$ even residues for each. Use a fixed order. For each entry make (2) of the quadratic proof with the chosen pair of order $r$ and with $Q$ used to prepare $W$. Include these two successive summands

```math
-L_Q^{(r,Q)}\mathbin{\#}L_0^{(r,Q)} .
```

The superscript indicates the surrounding braid, fixed throughout. The distinguished slot in this pair is the middle exponent $1$ of the second knot. Make the connected sum of all pairs, preceded by a **single** copy of the whole cap $J$ from that proof. Use the same top joins. The length and width are at most the sums of the bounds for $m$ separate witnesses. Indeed the number of torus copies drops from $mk$ to $k$ and the number of joins drops from $m(k+1)$ to $k+2m-1$, saving $(m-1)(k-1)$ joins. This gives the displayed bounds.

Given a failing $P$, pick $r$ with $2r\nmid P$ and the matching residue $Q$ modulo $`2\,\mathrm{lcm}(4,r)`$. The [braid construction](routing.md) depends only on $k,r$ and $P\bmod 2r$, so we can use exactly the precomputed choices. In that pair change $L_0$ to $L_P$. In the new action use the selected pair of summands and $J$ as before, and on every other summand use meridional abelianization with the common meridian image. Each unused longitude is one. Hence the extra action fills and is transitive, with noncyclic restriction on the changed summand.

For the old classes collapse just that changed summand to its meridian. All other factors, including the fixed mirrors, remain unrestricted for the old actions. This preserves the entire old set of classes with their own stabilizers. The new class is outside its image. Thus increasing this slot by $P$ strictly raises the count.

## Degree five

Use [the six-plat](../framed-period/sharp.md) with $(d,p,q)=(30,15,15)$, of length $74$. Its number of classes is three. If $P$ misses three or five, increase $q$ by $P$. The new count is

```math
[3\mid 15+P]+2[5\mid 15+P]\lt 3 ,
```

where brackets indicate truth. The remaining failing case has $P\equiv30\bmod60$. Increase $d$ by $P$ to leave zero classes. Thus in this degree the two-slot test detects the failure by a decrease.

## Replay

[uniform.py](uniform.py) checks all thirty even residues at degree five, using the fixed-first-meridian factor from the six-plat count. At degree six it constructs all $27$ pairs before selecting a period. The source has $2088$ strands and $643528$ literal crossings. The three single-slot replays give

| Increment | Order | Mirror increment | Edited crossing in the source, counted from one |
|---|---|---|---|
| $60$ | $4$ | $4$ | $63201$ |
| $40$ | $3$ | $16$ | $250239$ |
| $24$ | $5$ | $24$ | $510135$ |

Each full replay checks the cyclic extension of a transitive old table, the new transitive table, its failure to close on the source, and literal equality outside the slot. The proof handles all old classes. This construction leaves open whether one fixed slot in one fixed source can detect every failing $P$ by a direct increment from its initial exponent.
