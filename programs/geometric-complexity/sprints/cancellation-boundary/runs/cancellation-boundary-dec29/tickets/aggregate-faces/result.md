# One third-product sum raises the log face count by a logarithmic factor

**TORSION · candidate for the third-interaction obligation.** The full mixed display with one sum forces $`\Omega(m^2\log m)`$ inequalities on the positive side of **every** scalar support pair, even with arbitrary common addition. The old two-port display has only $`\Theta(m^2)`$ bits of face count. The same obstruction survives inverse-polynomial error on bounded sets of prices. This is a property of the numerical observations. The affine order and self-linking interpretations in [aggregate-cost](../aggregate-cost/result.md) at `c312c680337d40247466c4af8a0bb7f2b7b9d88f` inherit it with their stated geometric premises.

## Exact counts

Use $`m\in4\mathbb Z_{\gt0}`$ bits and $`q=9m/2`$ rows. A partial matching uses row pairs. Every unmatched row chooses a bit label, with repetition allowed. Retain all bits, row pairs, exits and the products of each bit with its first two designated own-exit flags. This gives $`K_0`$. Append only $`T=\sum_i x_i y_{i3}`$, with $`y_{i3}`$ the third own-exit flag, to obtain $K$. Use $`K_3`$ for the full list of individual third products. All three have the same generating configurations. Write $f$ for the number of nonempty exposed faces including the entire hull, $`e=\binom q2`$ and $`d_0=e+qm-q+3m`$. Use base-two logarithms. As $m$ grows,

```math
\begin{aligned}
\log f(\mathrm{PM}(K_q)) &= e+q\log q+O(q),\\[0pt]
\log f(K_0)&= d_0+\Theta(m\log m),\\[0pt]
\log f(K)&=\Theta(m^2\log m),\\[0pt]
\log f(K)&\le\log f(K_3)\le e\log m+O(m^2).
\end{aligned}
```

The dimension increases from $`d_0`$ to $`d_0+1`$ on appending the sum. Both the dimension and the number of entries even with the redundant host readings are quadratic. The jump is superlinear relative to either measure.

**Simultaneous orders.** Let $p$ be the largest power of two with $`1100p\le m`$, for sufficiently large $m$. In [the construction](diagonals.md) one fixed face permits exactly the subsets of any one anti-diagonal of a $`p\times p`$ array of real row pairs. An occupied-endpoint count and a first moment suffice to enforce a common index sum by a zero variance test. The arithmetic, copies and port links fit in the stated bit budget because each dyadic level uses progressively fewer blocks. All third ports are bound by the same sum. One common height prices a matching of size $t$ by $`t(t+1)/2`$.

Subtract the ranks in **independent** orders of all the anti-diagonals. The winners are all their prefixes simultaneously, with the empty matching once. Each prefix fixes one configuration and keeps its entire cover fiber. Every order tuple gives a distinct simplex of dimension $`d=p^2`$ with $`d+1`$ vertices. There are

```math
 B_p=p!\prod_{j=1}^{p-1}(j!)^2,\qquad
 \log B_p=d\log p-O(d)
```

such faces. Only the $d$ ordinary array prices vary. A fixed positive price for $T$ suffices. Exposing scores use integers of polynomial magnitude, $`O(\log m)`$ bits per entry and $`O(m^2\log m)`$ indexed bits in total. An old price keeping even one whole simplex tied at the top has at least $`(d+1)2^{2p}`$ winning configurations by independent changes of the terminal links.

**Controls.** [Matching](matching.md) counts supports together with laminar odd sets and recovers an ordered chain even when almost all remaining permissions vary freely. Its upper bound for the old display uses the signed matching multigraph before replacing parallel edges. [The general upper bound](counts.md) records tied menus of ordinary exits, then uses the limited total matching mass in a sum representing the relative interior of a face. Counting more faces of this same hull cannot exceed the order exhibited here.

## Consequences for a single representation

Choose the representation before seeing prices. Allow arbitrary sharing, real coefficients, arbitrary auxiliary dimensions, equations and affine outputs. Only a scalar support value is asked for. There is no randomness and no need to return winning labels.

* **Pair.** For $`h_R-h_Q=h_K`$ everywhere, equivalently $`K+Q=R`$, the whole exposed sum face determines each summand face. Thus $`f(R)\ge B_p`$ even with unrestricted negative polytope $Q$. The positive polytope $R$ requires at least $`\log B_p`$ inequalities in any ordinary lift, including one with unbounded auxiliary fibers. Even starting with a free polyhedron $A$, adding $r$ inequalities with unrestricted equations, variables and projection requires $`r+\log f(A)\ge\log B_p`$. Granting a fixed number of copies of the **actual** old hull or the matching control therefore leaves a superlinear charge.
* **Error.** [The local test](robust.md) requires only an upper bound at each rank price and a lower bound on the boundary of the sup-norm box of radius $`1/4`$ varying its array entries. Absolute error $`\epsilon\lt1/(8(d+1))`$ suffices. A tilt by the average prefix gives an interior minimum. The positive face there contains, after projection, a translate of the negative face. A finite boundary mesh of step $`1/L`$ works if $`2\epsilon+W/L\lt1/(4(d+1))`$ for positive projected $`\ell_1`$ diameter at most $W$. No negative width bound is needed.
* **Projection and circuit.** [Perturbing the tilts](slice.md) forces at least $`B_p`$ facets of one fixed image of $R$ retaining the array and one linear form. Separately, a deterministic signed affine and maximum graph passing the continuous tests has at least $`d\log p-O(d\log\log(4p))`$ physical binary maxima. A gate reused at the same input counts once. Fixed matching value calls can be included at their own log face cost.
* **Recoding.** Invertible affine charts preserve all faces. For the previous meridian order or fixed-order self-linking keep the old singles, transport directions by transpose and pay the fixed wiring, translation and precision costs in [the comparison](counts.md#arbitrary-common-addition-and-recoding). An arbitrary projection can lose the count. A sufficiently large common addition can equalize the counts of the old and new hulls by refining both, while preserving the new absolute lower bound.

## Decision and boundary

Retain the obstruction for the shared third interaction. It raises the previous dimension-scale lower bound for the full scalar pair. It gives **no difference of unrestricted optimal lift sizes** between the old and new problems. An unknown old extension may itself have far more faces than the old hull. Nor does the polynomial floor settle the existence of larger polynomial representations. A stronger count-based conclusion would need another invariant or a restriction on the representation.

A first unresolved case within this test is the number $k$ of third terms required in the sum. Bounded $k$ cannot cause the jump by splitting on their bits. The same construction gives superlinear growth whenever $`k\sqrt{\log m}/m\to\infty`$. The gap and sparse edge controls are in [counts.md](counts.md#tests-of-the-mechanism).

For independent checking, first try to violate one of the port bindings while preserving the global sum, then test the perturbation against a negative summand with arbitrarily large slopes. [Sources and replay](prior.md) distinguish the supplied correlation idea, existing prefix and sign methods, eight Lean lemmas, finite tests and the remaining hand proofs. No independent confirmation or priority claim is made.
