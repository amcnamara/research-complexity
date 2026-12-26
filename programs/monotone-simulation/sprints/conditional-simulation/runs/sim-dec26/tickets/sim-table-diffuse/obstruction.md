# Where one distant rejection already forces diffuse mass

**Conditional on sparse monotone matching hardness.** This is a converse test of the same signed answer as in [the weighted transfer](weighted.md). It applies after **any** common redesign within the size bound. Its conclusion concerns request mass on proofs at a specified central start $w$. It imposes no lower bound on ordinary circuit size.

## External input and quantifiers

Use [the sparse host and hard-law derivation at 74f22e67f, (9)](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/lower.md#external-input-and-hard-distribution). Its external input is [Cslib Frontier, revision 377e003c, `degreeThree_lower_bound`](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L80-L97). In the binary gate model take a fixed $`0\lt\lambda\lt1`$ so each sufficiently large side $u$ admits a bipartite host on $`u\lt r\le3u`$ actual edges where monotone perfect matching requires size at least $`2^{\lambda u}`$. A circuit on actual edges serves the all-pairs host promise by ignoring other positions. Reduce the exponent for polynomial input and constant overheads. A host with no perfect matching or at most one could not be hard.

For this host there is a law on perfect matchings under which every positive circuit of size at most $`2^{\lambda u/2}`$ rejecting all matching no inputs accepts at most a $`2^{-\lambda u/4}`$ fraction. Otherwise greedily cover the remaining perfect matchings by such circuits, removing more than that fraction each time. At most $`\lceil(r+1)2^{\lambda u/4}\rceil`$ suffice since there are at most $`2^r`$ matchings. Their OR computes the whole increasing function, contradicting the lower bound. Take the uniform law on the nonempty remainder when this process stalls.

Fix $C$ and $`c\gt4(C+1)/\lambda`$, and set

```math
u_0=\lceil c\log_2 N\rceil,\quad
u=\max(u_0,\lceil\sqrt g/4096\rceil),\qquad
m_*=\max(2^{27}(3u)^2,1024g).
\qquad (19)
```

Take $`2u_0\le g`$ and $`m_*\le m\le N`$. For every fixed edge law $`\mu`$ with atoms at most $`1/m`$ there exists a law on low true graphs $Y$ such that **every** signed DAG of size at most $`N^C`$ rejecting every false graph at $`w+g`$ satisfies, for some fixed $`b_0\gt0`$,

```math
\Pr_Y\left[\exists T\in\mathcal T_Y:
                 \mu(T)\le b_0/u\right]\le 2^{1-3\lambda u/16}.
\qquad (20)
```

The input law can depend on the edge law, the start, the order, the gap and the size exponent. It is fixed before the circuit. Each tested circuit is fixed before the input draw. When low completeness also holds, this yields

```math
D_m(H)\ge b_0/u
 =\Omega_C\left(1/\max\{\log N,\sqrt g\}\right)
\qquad (21)
```

for a choice of $c$ fixed in terms of $C$ and the external exponent. In particular this extends the [earlier single-set bound (21)](https://github.com/amcnamara/research-complexity/blob/74f22e67fd143738167c241cf8d8c7801780e80e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-negative/endpoints.md#what-a-single-distant-no-weight-forces) without a logarithmic loss. The required $m$ may now be as small as $`m_*=O_C(\log^2 N+g)`$.

## Proof of the probability bound

Take $`a=u`$. Use the matching certificate with one part for each left vertex, one record per incident edge, and compatibility forbidding a repeated right endpoint. Each edge has one waiver forbidding its own record. Thus $`L=2r`$. Since $`m\ge2^{27}r^2`$ and $`N=\binom V2\ge m`$, the order bounds in (11) hold. Also $`g\ge 2u`$ eventually and $`a+g\le m/800`$ since $`u/m=o(1)`$ and $`g\le m/1024`$. Use (13) and take the hard matching input independently of the weighted placements. The resulting unmasked graph with spares low defines the law in (20).

Choose $`0\lt\theta\lt1/2`$ with $`3H_2(\theta)\le\lambda/8`$, where $`H_2`$ is binary entropy in bits. Choose $`b_0`$ small enough that

```math
3\cdot 2^{28} b_0\le\theta,\qquad
1600(1+2^{24})b_0\le\lambda\log(2)/16.
```

At $`\varepsilon=b_0/u`$ equation (12) uses $`h\le\theta r`$. For **one fixed draw** of data and reserve, OR only its masks. The size is at most $`(N^C+1)2^{H_2(\theta)r}\le 2^{\lambda u/2}`$ eventually. The mask count follows by assigning independent inclusion probability $`\theta`$ to each index, under which each listed mask has probability at least $`2^{-H_2(\theta)r}`$. Since $`a+g\ge r`$, the circuit is safe on **all** matching no inputs. Thus its acceptance probability under the hard matching law is at most $`2^{-\lambda u/4}`$.

On the other hand, given the matching and its exposed positions, the event of a cheap proof in (20) is determined. Select one such proof when possible. Equations (14) and (15) give conditional success at least $`2^{-1-\lambda u/16}`$ on this event, since $`g\le2^{24}u^2`$. Average first over the remaining positions and reserve, then over the exposure. Comparing the two acceptance bounds gives (20). No deterministic choice of proof needs to be computable. A mixed law of low expected price would supply such a proof.

## What must be requested jointly

Apply [the adaptive bound (17)](challenges.md) with $`m=m_*`$ and $`\rho=b_0/u`$. In at most $`1+\lceil4u\log(N/m_*)/b_0\rceil`$ rounds one can present low graphs so **every** sequence of mixed proof replies incurs average request frequency at least $`b_0/(4u)`$ on each of all but $`m_*-1`$ edge positions. The next graph may depend on preceding replies. One can instead take the entire list after fixing the reply policy. At a sufficiently large logarithmic gap this uses $`O_C(\log^2 N)`$ graphs and allows $`O_C(\log^2 N)`$ exceptional labels. This frequency statement is different from a count of labels in one proof.

For the power assumptions of (16), the external input excludes single gaps satisfying (19) and $`g\varepsilon=O(\log N)`$. Indeed $`u\varepsilon=O(\varepsilon\log N+\sqrt{\varepsilon\log N})=o(1)`$. For $m$ polynomially large and $`g\le m/1024`$, the size condition $`m_*\le m`$ is automatic eventually. The logarithmic term squares to $`o(m)`$. When the square-root term dominates, $`2^{27}(3u)^2\le288g`$ by rounding up by a factor at most two. For an interval reaching $`2u_0`$, test that very gap. A full signed ordinary source is therefore an inappropriate place to demand this property. The interval or frozen answer at smaller diverging widths remains a separate question.

## A support boundary for the single-gap inference

One cannot simply delete the relation between $g$ and the atom cap. For any $`1\le g\le N-w`$, use the positive low-layer answer for HC from the ordinary premise, obtained by the threshold substitution in [the decoder](sharp.md#a-polynomial-circuit-can-enforce-them). AND it with the threshold on negative rails

```math
\sum_e z_e\ge N-w-g+1. \qquad (22)
```

This costs $`O(N^A+N^3)`$ gates including threshold tables and negated inputs. The circuit is correct on the low layer and rejects **all** inputs at the upper weight. For any sorted law $p$ as in (2), at a low yes it can omit the $`g-1`$ heaviest positions from its required negatives. There are enough absent positions left. Use a threshold recurrence whose true proofs can be supported on any prescribed subset of the threshold size. Thus its price is at most $`\sum_{i\ge g}p_i`$. For the uniform law on $m$ edges this is $`\max(0,m-g+1)/m`$. At $`g=m`$ this gives $`1/m`$, and at $`g\gt m`$ zero, for instance with $`m=\lfloor\sqrt N\rfloor`$. This precludes extending the mass lower bound unchanged that far. It does not establish an optimal constant in the gap restriction. Even if correctness on the upper yes graphs is requested, OR in a positive answer on that exact layer guarded by $`[|Y|\ge w+g]`$. The guard is zero at $w$, so there is no change in low proof costs and the order of the gate bound is unchanged. This example gives no rejection guarantee at intermediate weights.
