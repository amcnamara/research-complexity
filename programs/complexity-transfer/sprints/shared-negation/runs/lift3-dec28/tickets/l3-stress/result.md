# Which restriction survives a change of host?

**The shallow-prefix lower bound survives on a square torus. Its unrestricted extension fails there.** The change of graph alone permits a growing saving at the same eighth-power cap. It preserves both closures and even the leading asymptotic ratio of the minimum number of NOTs to the logarithm of the port count, subject to the lower premises. This is a candidate hand derivation for the gadget obligation.

Use the [assigned convention](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Set $`\ell=\log_2 P`$, $P=16v$, and use deterministic nonuniform circuits counting every physical binary AND, OR and unary NOT once. In particular shared producers and input complements are paid. Independent binary edge addresses and shared two-entry edge tables give the full upward and downward promises. All other answers are free.

| Fixed graph and charge | Finding at size at most $`P^8`$ |
|---|---|
| Ordered split, first core vertex | The [earlier comparison](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md) remains $`\ell-\log_2\ell-O(1)\le K_8\le\lceil\ell\rceil-16`$. Retain induced packing and both rational premises below. |
| Cartesian torus $`C_t\square C_t`$, $`v=t^2`$, singleton at $(0,0)$ | For every sufficiently large $t$, $`\ell-2\log_2\ell-O(1)\le K_8\le\ell-\log_2\ell+O(1)`$. Only the lower side uses the two rational premises. |
| Same torus, first $`j=\lceil H\log_2\ell\rceil\le k`$ inputs to NOTs admitting the specified descriptions of depth $H$ | Under the two rational premises, $`k\ge\ell+\log_2\ell-3\log_2\log_2\ell-O(1)`$ for fixed $`H\ge3`$. |
| Cycle with all distance-one and distance-two edges and singleton at zero | A constant-width sweep gives $`K_8=0`$ eventually. Connectivity and degree alone do not imply even the leading ratio. |

## Evidence and decisions

* [Boundary circuits](boundary.md) at `a0e69640ffd846c57f828f234ffab78c71e29676` give the torus upper bound unconditionally. Count violated equations on each tile and recompute a score after deleting one count bit to obtain every required complement. The $`O(P^{9/2})`$ bound pays for the lists, tests, score, selector, consistency and final decision. The [row-edit controls](boundary.md#narrow-graph-and-retrospective-controls) are retrospective. One addition per positive row or three deletions per negative row separately allow one NOT at cubic cost on the split graph. Each changes a closure.
* [Independent squares](squares.md) at `711c9130d6feb686c020e61f5e6f57f0207956e9` meet the prediction frozen before comparison. A single positive substitution places $`\Omega(P/\ell^2)`$ hard copies. Their failures admit one common host cover, even under arbitrary completions of the other copies. The count is sharp for disjoint placements where local coherence separates each task. The two external inputs are McGuire's fixed-alphabet Index lifting and connected rational Tseitin degree exclusion at the [specified revision](squares.md#hard-source-and-the-direction-of-every-answer). Neither is applied at alphabet two.
* [Shallow prefixes](shallow.md) at `cc9daa01fe879849a3e0b81b2c2e53fba6016e33` use balanced recursive majorities and field-valued permissions. The descriptions have polynomial total size across **all** earlier settings. On any connected four-regular host with odd charge, $M$ disjoint grid minors of side $`C\ell^{(H-1)/2}(\log_2\ell)^{3/2}`$ give $`2^{k-j}\ge1+M-O(j\ell)`$ under these assumptions. Arbitrary later producers are allowed.

## A limit on the proposed counting test

Apply the [partial agreement inequality](../../../../CONTROL.md) to the particular tile separator of [the upper proof](boundary.md#tiling-and-the-exponent). For **every** valid hard product for this implementation, every selected sequence of $m+1$ distinct positive NOT-input transcripts and every nonnegative score with uniform mean $`W\gt0`$ and selected average $`\alpha`$, one has

```math
 \frac{\alpha(m+1)}{W}\le2^k\le 2(D+1)=O(P/\ell).
```

Here $D$ counts crossing incidences of the upper proof's small tiles, even if the product uses unrelated regions or nonlocal substitutions. In particular for $`m\ge cP/\ell^2`$, a set of prefixes of length $j$ covering fraction $`\delta`$ must have at least $`\Omega_c(\delta\,2^j/\ell)`$ members, by scoring its indicator. This conclusion also holds after removing gates or minimizing NOTs within the cap, using the products valid for the resulting circuit. It gives a complete separator escaping every attempted universal gain above $`P/\ell`$ from this test on general hosts. It bounds neither the best gain on the ordered family nor the number of possible product layouts.

**Next decision.** Test an expansion-dependent hypothesis on the ordered family. The torus partition has $D=o(P)$ while every partition of a fixed expander into groups each of size at most half the order has $`D=\Omega(P)`$. The open step is to force a charge on the actual decision when it can avoid reporting every prescribed boundary rank. A different question suitable for replication is whether the field-valued voter and square layout preserve every negative after restriction. No result here changes the fixed-family bounds or addresses unrestricted complexity classes.

The three evidence files include the finite replay commands, source comparisons and limits. Lean covers local score decoding, the field-symbol equivalence and the count given an injection. The graph placements, injection, circuit sizes and asymptotics remain hand proofs. No independent verdict or priority claim is made.
