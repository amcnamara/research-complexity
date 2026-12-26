# When redesign restores even the requested parameters

Use [the common-law definition (1)](threshold.md) and the additional power-size and rejection hypotheses of [the weighted transfer (16)](weighted.md#lengths-intervals-and-one-degree). The earlier fixed-DAG losses concern reducing the witness to one set **before** this transfer. Here the family may be redesigned with one larger polynomial exponent. Work at every sufficiently large native order, retaining the eventual ordinary size hypothesis $`N^A`$ throughout.

## A rate condition

Write $`G(v)`$ for the requested span at order $v$, either an interval of $`G(v)+1`$ layers or one upper no test at that distance. In the single-gap case retain $`G(V)\le m(V)/1024`$ and $`G(V)\varepsilon(V)\le B_0\log N`$ at the source. For each old length $`r=\binom v2`$, suppose there is an available source order $`V=V(v)`$ with

```math
r^{2/\min(\beta,\gamma)}\le V\le r^B,\qquad
G(V)\ge G(v)
\qquad (23)
```

for one constant $B$ and every sufficiently large $v$. Constant factors and integer rounding can be accommodated by increasing $B$.

Then, **at the original order $v$**, there is a positive answer on every interval of span $`G(v)`$, of size polynomial in $r$ at one common degree. To see this, choose the desired interval as the block in (16). For one upper no test apply (12) at the full $`g=G(V)`$, using each desired positive weight $a$ as a separate low weight. Every false input in the old interval has weight at most $`a+g`$. The proof uses no shortening of the source gap. In the interval case just use a subinterval of the available rejection promise. An interval containing zero can drop that weight and mask the answer by $`[|x|\ge1]`$ since HC is false there at large orders. A singleton zero interval takes the constant zero.

This redesign uses a different circuit fixed before the input, with **zero** requests, so it meets even the original cap and density on a uniform set, including at the prescribed start. A uniform witness trivially gives the diffuse one. The equivalence under (23) preserves the numerical parameters at the destination while charging polynomially larger source lengths and allowing the polynomial degree to change. It gives neither size preservation at the original exponent nor a procedure on just the original DAG.

Nondecreasing spans satisfy (23). So do spans of order $`\Theta((\log N)^\alpha)`$ with fixed $`\alpha\gt0`$, even with bounded-factor oscillations, by taking a sufficiently large constant power in (23). An arbitrary diverging span need not do so. For example take $`\lceil\sqrt{\log v}\rceil`$ at $`v=2^{j!}`$ and $`\lceil\log\log v\rceil`$ elsewhere. For any fixed $B$, eventually every strictly larger order through $`r^B`$ after a peak misses the next peak. This is an example about length schedules only. Same-order exact-parameter redesign at such peaks is not proved here. With any diverging span, (16) still gives growing positive bands at all orders and (2) still preserves the actual DAG and required weights with a changed density exponent.

## A matched test at square-root logarithmic width

In particular for fixed $`\alpha\gt0`$ consider the following family conditions, with constants independent of length.

1. For some $`c\gt0`$ one central low start has a polynomial signed answer with inverse-power request mass under one polynomially diffuse law and rejection at **just** distance $`\lceil c(\log N)^\alpha\rceil`$. Proof choice may be mixed as in (8).
2. The same condition holds with one uniform set of size at least a positive power of $N$.
3. At every start where it fits, there is a polynomial positive answer on an interval of $`\Omega((\log N)^\alpha)`$ consecutive weights, with one common width at each order and one common degree.

Conditions 1 and 2 require all sufficiently large orders as well. They are equivalent to 3 by (23). The inequalities on the single gap hold automatically here. For the return implication pick a smaller coefficient, use a central interval and take zero requests. At $`\alpha=1/2`$, this gives the exact budget $`\lceil\log_2\lceil r/d\rceil\rceil`$ from (16) with $`d=\Theta(\sqrt{\log r})`$ at the old order, conditional on any of the three hypotheses.

This matches assertion 2 of [LIMIT at 4dfaefff9](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/result.md#precise-equivalence). **If its candidate equivalence holds**, the three tests are also equivalent to its input-independent circuit law at pointwise signed advantage $`\Omega((\log N)^{3/2+\alpha}/N)`$ with polynomial mean price, the stipulated depth-two descriptions of frozen NOT inputs and unrestricted positive continuations. That law randomizes whole circuits, whereas (1) prices edge positions in one DAG. The link is through exact positive answers at matched lengths. No sampling of a proof from an advantage guarantee is asserted. The present transfer and all three equivalent tests above stand independently of that comparison.

For $`\alpha=1/2`$ the obstruction (21) begins at **larger** gaps. It leaves open the existence of a redesigned answer under ordinary polynomial HC size alone.
