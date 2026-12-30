# Supplying the multipliers and signs on one fixed graph

**Unconditional author control for the complete McCormick body.** Use the [all-execution readout](readout.md) at `8c4a501533ce459d2ed2846a935f91f0e535ce83` with $`b\ge2`$, $`d=b+\binom b2`$ and $`m=2b+4\binom b2`$. Write $g$ for the least number of physical binary maxima in any signed support circuit of this body on all real inputs. Write $H$ for the cost of a supplied network returning an actual maximum flow on the fixed doubled topology below, for all nonnegative real capacities. The following size suffices for optimized joint correction rank at most $b$ on **all** incident open executions, with every persistent choice kept.

```math
\min\{(2m+1)g,\ H\}+O(b^3).                                            \qquad (1)
```

The first term is a relative guarantee $`O(b^2 g)`$, since $`g\ge d`$ by the raw rank argument. The second gives $`O(b^6)`$ by [Hertrich and Sering, v5, 17 July 2024, Theorem 2, p. 4](https://arxiv.org/pdf/2102.06635v5#page=4), [journal](https://doi.org/10.1007/s10107-024-02096-x). This keeps the polynomial order of that particular flow bound. A scalar cut value alone supplies no vector of flows for the second term. Neither estimate establishes a constant factor of the unknown scalar optimum.

## 1. Two queries for each slack

This first argument needs only a supplied scalar support $h$ on sign coordinates. Take the nonnegative slacks $`F_l(v)=1+n_l\cdot v`$ in [the certificate](readout.md#2-certificate-and-cost). At every vertex the possible slack values are $`0,a,2a`$, where $a=1$ for unary rows and $a=2$ for pair rows. This uses half-integrality and the vertex sign criterion. In particular a mixed pair has value zero or two.

Start with current price $w=y$, with known support $h(w)$ from one call. Take any fixed order of the rows. At row $l$ let

```math
D(t)=t+h(w+t n_l)-h(w)=\max_v\big(t F_l(v)-(h(w)-w\cdot v)\big),
```

where $v$ ranges over vertices. For nonnegative $t$ the expression is nonnegative because some vertex currently wins. Let $M=h(y)$, nonnegative since the origin is feasible. The largest step $`t_*`$ with $`D(t_*)=0`$ is the minimum of $`(h(w)-w\cdot v)/F_l(v)`$ over positive slacks. It is at most $`h(w)\le M`$ by evaluating the new support at the origin. At this step some vertex with positive slack wins and every old winner persists. Indeed at a positive step all old winners have zero slack, while a step zero leaves the price unchanged.

Exactly two further evaluations suffice. Compute

```math
u=M-D(M)/(2a),\qquad t_*=u-D(u)/a .                                  \qquad (2)
```

For $`0\le t\le M`$, $D(t)$ is the maximum of zero, $`a(t-A)`$ and $`2a(t-B)`$, where $A,B$ are the least ratios for the two positive levels, clipped above at $M$ and taken as $M$ for a missing level. The first update is at least $`\min(A,B)`$ and at most $B$. The second therefore reaches $`\min(A,B)`$. This only uses the two checks of $h$ because $h(w)$ is known.

Set $`\lambda_l=t_*`$, update $`w\gets w+t_* n_l`$, and update the known support by subtracting $`t_*`$. At the end, for every row some final winner has positive slack there. Their average has every slack strictly positive, so the final price exposing it is zero. All initial winners persist throughout. This proves

```math
y+\sum_l n_l\lambda_l=0,\qquad \sum_l\lambda_l=h(y),\qquad \lambda_l F_l(v)=0\quad\text{for every initial winner }v.                      \qquad (3)
```

There is no branching or test of equality in (2). The new affine wiring can update just the at most three affected coordinates per call. With support copies of depth $k$ the added sequence has comparison depth at most $`(2m+1)k`$ before decoding. Wires for the distinct copies are charged with their supplied implementations. Only small rational constants are added. Taking homogeneous copies by the recession limit is possible.

## 2. Alternative using one supplied maximum flow

Use the [classical doubled-literal comparison](../incident-pairs/cuts.md#the-established-fractional-control) at `f31a422817bb69cd07500c71efc079ea02c1b908`, based on [Kolmogorov, v2, equations (12a)–(12c)](https://arxiv.org/pdf/1005.2305v2#page=7). Here the individual arc residuals give (3).

In the original unit coordinates let the objective be $`K+\sum_i h_i x_i+\sum_{i\lt j}w_{ij}z_{ij}`$ by substituting $`t_i=2x_i-1`$, $`C_{ij}=1-2x_i-2x_j+4z_{ij}`$ into $`y\cdot v`$. For $`i\lt j`$ put $`p_{ij}=[w_{ij}]_+`$, $`n_{ij}=p_{ij}-w_{ij}`$. Use $`u_i=h_i+\sum_{j\gt i}p_{ij}`$ and $`B=K+\sum_i[u_i]_+`$. Index the doubled nodes by $i$ and $`\bar i`$, with literal readings $`X_i=x_i`$, $`X_{\bar i}=1-x_i`$. Source and sink have readings one and zero.

For each arc $e$ give capacity $`c_e`$ and a linear or affine crossing reading $`d_e`$ on the original gradient. The last column subtracts the potential difference $`\Delta_e=X_{\mathrm{tail}}-X_{\mathrm{head}}`$.

| Arcs | Capacity each | $`d_e`$ | $`d_e-\Delta_e`$ |
|---|---|---|---|
| $`i\to j,\ \bar j\to\bar i`$ | $`p_{ij}/2`$ | $`x_i-z_{ij}`$ | $`x_j-z_{ij}`$ |
| $`i\to\bar j,\ j\to\bar i`$ | $`n_{ij}/2`$ | $`z_{ij}`$ | $`1-x_i-x_j+z_{ij}`$ |
| $`s\to i,\ \bar i\to t`$ | $`[u_i]_+/2`$ | $`1-x_i`$ | $0$ |
| $`s\to\bar i,\ i\to t`$ | $`[-u_i]_+/2`$ | $`x_i`$ | $0$ |

Terminals are denoted $s,t$ only in this table and the flow discussion. Each nonzero slack in the last two columns is one of our sign rows divided by four for a pair or two for a unary. Direct summation gives $`\sum_e c_e d_e=B-y\cdot v`$. For any feasible flow $f$ of value $V$, conservation gives

```math
B-V-y\cdot v=\sum_e\left((c_e-f_e)d_e+f_e(d_e-\Delta_e)\right).           \qquad (4)
```

To check sharpness take a minimum cut with binary literal readings $R$, unconstrained by complementarity. Average it with its complemented mirror to get $`X_i=(R_i+1-R_{\bar i})/2`$ and $`X_{\bar i}=1-X_i`$. The directed positive-part cost $`\sum_e c_e[\Delta_e]_+`$ cannot increase by convexity and the mirrored capacities. At these unit singles choose $`z_{ij}=\min(x_i,x_j)`$ for positive prices and $`z_{ij}=\max(0,x_i+x_j-1)`$ for negative ones, either at zero. Then $`d_e=[\Delta_e]_+`$ on every positive-capacity arc. By flow-cut duality and (4), $`B-V=h(y)`$ for every maximum flow. Collecting the nonnegative coefficients of the slacks in (4) gives (3) by comparison of affine functions and evaluation at winners. The graph has $`2b+2`$ vertices and $`4\binom b2+4b`$ possible directed arcs, without parallel or opposite pairs. Preprocessing uses $`O(b^2)`$ maxima and wires. Postprocessing the flow into multipliers uses affine operations alone.

## 3. Reading the signs without branching

Either source of multipliers is sufficient. Outside a finite union of proper linear subspaces the normals of the rows with strictly positive multipliers span dimension $d$. Indeed $y$ belongs to their span by (3), and the row list is fixed. On this dense open set all their equality constraints therefore determine the vertex uniquely. This argument requires generic prices. Even a unique winner at a special price can have a certificate of deficient rank.

Signals below are nonnegative. Being positive means a condition has been certified. Compute conjunction by minimum and disjunction by maximum with zero for an empty list. Use the multipliers as the initial signals.

1. A unary equality fixes $`t_i=-a`$. At least one positive row is present on each pair, by full rank in the pair column. One such equality fixes $`C_{ij}`$ given the two singles. For any two positive rows on that pair compare their signs $a,c$. If just $c$ changes then $`t_i=-a`$, if just $a$ changes then $`t_j=-c`$, and if both change then $`t_i=-ac\,t_j`$. Use the minimum of the two signals. These equations on singles, together with one positive row per pair, are equivalent to the original positive equations by substitution.
2. Use two literals per single for its two signs, with two more for the constants one and minus one. Join equal quantities by an undirected edge carrying the signal, and likewise their negatives. Take the maximum for duplicate edges. Compute path values by the usual ordered intermediate-vertex recurrence, replacing each entry by its maximum with the minimum of the two entries via the current intermediate vertex. A positive path certifies equality. This costs $`O(b^3)`$ minima and maxima with $`O(b)`$ comparison depth.
3. For $`t_i`$ read three signals for paths to one, minus one and $`-t_i`$ respectively. Exactly one is positive on the generic set. Two would contradict feasibility. With none, the connected component of $`t_i`$ and its negative would be disjoint and free of constants. Shifting the first by any small amount and the second oppositely would preserve the listed linear equations on singles. The pair coordinates could then follow their defining equalities, contradicting full rank.
4. Read each $`C_{ij}`$ by a constant table on the two signed ternary readings and the four row signals. For each possible ternary value take the maximum over compatible positive rows and values of the singles of the minimum of their signals. The actual value is ternary by the [vertex criterion](../incident-pairs/gates.md#1-sign-coordinates-and-vertex-certificates), so exactly its signal is positive. The positive slack tags $`p_l`$ now use constant tables on at most three ternary coordinates. Take the signal for a positive sign minus that for a negative sign to get $`q_i`$ for the flag and $`g_k`$ for the orientation in the readout. A zero-amplitude orientation can use zero.

The circuit performs every step on all inputs. No discrete graph or vertex is returned. Correctness of the signs on the dense open set suffices because each full-dimensional execution has a representative in that set. At other prices the continuous readout still gives the exact value. This proves (1) with $`O(b^3)`$ additional wires besides the supplied graphs. It gives a nonuniform real gate bound with no new bit complexity premise.

## Replay and limits

[Prices.lean](Prices.lean) checks the two-step formula in scale $a=2$ (multiply the deviation by $`2/a`$ for either choice), retention at a step, the nonnegative arc identity and the equality deductions. The axioms are `propext`, `Classical.choice` and `Quot.sound`.

[prices.py](prices.py) imports [readout.py](readout.py). It uses exact integer scaling with a finite support table for three and four labels. It checks 1,666 prices including perturbed ones in two row orders each, 146,560 doubled cuts and 3,716 end-to-end readout tapes from spanning certificates. It also finds 632 and 208 rank-deficient certificates respectively at unperturbed unique winners, counting both orders. All perturbed prices in the test have full rank. The unary rows need the smaller scale in (2). Using the pair scale there fails even at the all-negative unit price on three labels. The test exercises the scalar route and the doubled cut value. The flow network is an external theorem. The unrestricted graph arguments, normal spanning, decoding and general dual identities are hand proofs.
