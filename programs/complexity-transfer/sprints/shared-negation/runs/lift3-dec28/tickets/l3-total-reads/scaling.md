# One placement for many budgets and a shorter list of matchings

This refinement keeps the [residual experiment](residual.md) and [common parity argument](splice.md) intact. It compares the lower bound with the actual price of the [tree filter](control.md#a-paid-filter-specialized-to-the-placement). In particular, one can test a range of proof budgets on the **same** positive inputs.

## Simultaneous prefixes

For an integer $`2\le R\le(\log_2 n)/128`$, introduce an integer scale $`2\le D\le R`$. Replace just the piece load, piece count and matching list length by

```math
 \delta=\frac{1}{128RD},\qquad B=256R^2D+1,\qquad
 T_{R,D}=128\left\lceil\frac{R\log_2 R}{\log_2 D}\right\rceil .
```

The total load bound remains $Rn$ and the threshold for light positions remains $16R$. Use one list of independent matchings of length the maximum $`T_{R,D}`$ over any desired nonempty range of these parameters. For each parameter pair inspect just its prefix. All arguments apply for sufficiently large orders. A read allowance below two may use the case $R=D=2$.

To prove simultaneous existence, fix the parameters and an assignment of incidence sets. There are at most

```math
 \sum_{j=0}^{Rn}\binom{Bn}j
 \le (\mathrm e B/R)^{Rn}\le R^{12Rn}
```

such assignments, since we can record all incidence pairs together. For the middle inequality weight the binomial expansion by $R/B$. The last follows from $`B/R\le257R^2`$ and $`257\mathrm e\le2^{10}`$.

In one random matching inspect the first $n/4$ pairs as before. At most $n/16$ of them can meet a heavy position, deterministically. If fewer than $n/32$ good pairs occur, more than $n/8$ pairs have two light positions whose sets intersect. At each exposure, even conditionally on all earlier pairs, this latter event has probability at most

```math
 \frac{16R\delta n}{n/2}=\frac1{4D}.
```

Indeed after a light first position, expose the second. The numerator bounds the positions sharing one of the first position's numbers. A union bound over the indices of at least $`\lceil n/8\rceil`$ occurrences gives failure probability at most $`2^{n/4}(4D)^{-n/8}=D^{-n/8}`$. Hence failure throughout the prefix costs at most $`R^{-16Rn}`$ for this assignment. Union first over assignments, then over the at most polylogarithmically many parameter pairs. Fix one list with no failures.

Use **all** the information bits of the longest list in the installed ordinary and common equations. Its length is still polylogarithmic. In the count for $R,D$, select a successful matching from the corresponding prefix for each proof. Only the selected matching's bits can change in a record, so all later information bits entering the equations agree. The number of centers is still the number of all coherent assignments, which cancels exactly. Thus (1) of [the splice bound](splice.md#claim-and-parameters) holds with $`T_{R,D}`$ in the record count and the new $B$, with $m$ unchanged.

For an entire range of central weights the same routed graph and preliminary padding also work. Start at the smallest weight and add a fixed ordering of exterior ports. For any lower weight in the range, mixtures can use that same lower padding before adding just enough exterior ports for the upper test. If additional prescribed checks are used, specify their joint polynomial list before choosing the route. These choices do not need to see the proofs or the gate labels.

## Comparing costs

All three new parameters are at most polylogarithmic in size or reciprocal size. The proof of [the growing-gap estimate](splice.md#growing-gaps-at-one-fixed-exponent) with $`k=\lceil20(a+b+3)B\rceil`$ gives

```math
 g=O_{a,b}(R^2D).
```

* With $D=2$ this retains the quadratic bound using $`O(R\log(2R))`$ matchings. The primary conclusions on the halfway and endpoint scales hold with this shorter list. One list can cover every allowed read parameter through the largest chosen $R$.
* With $D=R$ there are just $128R$ matchings at a cubic gap bound. For example take any growing $`R\le(\log_2 n)/128`$ and $g$ at least a sufficiently large constant times $`R^3`$ at fixed size degree. The explicit tree filter on this list costs $O(RP)$ gates and has proofs with $128Rn$ ordinary parity reads. Any positive polynomial-size implementation of its tested answers at these two weights, at the stated degree, must exceed $Rn$ reads on almost all the placed positives. The same proof needs only the singleton flips, coherent positives and odd splices, all handled by that filter. Thus the necessary and sufficient orders of ordinary parity reads **for this observation** agree up to constants in this regime.

The filter for a longest list is priced by that full length. The shorter prefix is used to count collisions. The matching-price comparison uses the specified list as the full one in each example. It gives no circuit deciding every residual word. In particular, specializing an observation to a placement still leaves the [external path contradiction](control.md#first-failed-premise-for-a-conversion).
