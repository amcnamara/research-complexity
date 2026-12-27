# A superlinear lower bound on physical gates

In the [two-rail model](kernel.md) use arbitrary $K$-wise uniform rows. Let $g$ count just the binary AND/OR gates. Let $D$ be the maximum number of gates on a path to the output. For a random mask independent of the uniform signs, let $`\beta`$ be the rejection probability. If the circuit accepts all the rows, then for $`\ell=\lceil\log_2(D+1)\rceil\ge1`$ and every integer $`0\le t\le\ell`$,

```math
\boxed{\displaystyle
\beta \ \le\ \Delta^2\, 2^{\,2gt/\ell+2^{\ell-t}} .}
\qquad (8)
```

Use (1) of the partition bound for $`\Delta`$. In particular for uniform masks of size $h$ with $`\beta\gt0`$,

```math
\log_2(2\beta)+(d+1)\frac{h}{N\ln 2}
\le \min_{0\le t\le\ell}
\left(\frac{2gt}{\ell}+2^{\ell-t}\right),
\qquad d=\lfloor K/2\rfloor .
\qquad (9)
```

For linear uniformity and a linear number of uniformly placed stars, even constant rejection probability requires

```math
g=\Omega\left(\frac{N\log N}{\log\log N}\right) .
\qquad (10)
```

This counts each gate once with no bound on fan-out, alternations, or the complexity of individual proofs. It also holds if acceptance is bounded away from one even with a word-dependent choice of at most $h$ erasures. Only the average over size $h$ was used. In this regime $`D=\Omega(N)`$ already follows from the formula argument. A zero-gate circuit is excluded directly by the one-leaf bound.

## Cutting wires

Here is the general tradeoff behind (8). If removing $u$ wires leaves paths with at most $v$ vertices each, then $`\beta\le\Delta^2 2^{u+v}`$. Assume here that the output has no outgoing wires, discarding unused gates. Mark every vertex supplying a removed wire, plus the output. There are $`m\le u+1`$ marked vertices. Order them from inputs to output with the output last.

For each pair of inputs take the first marked vertex true for Alice and false for Bob. It exists by the output condition. For a given first vertex of index $j$, split by Alice's values on **just the preceding** $j-1$ marked vertices. Each class is a rectangle. Alice must have the given prefix and a one at $j$. Bob must have a zero at $j$ and a one at every earlier position with a one in the prefix. This partitions the whole domain with at most

```math
\sum_{j=1}^m 2^{j-1}=2^m-1
```

rectangles. There is no extra cost for naming the first vertex in a partition of this form.

In each rectangle descend from the selected vertex by the usual OR and AND choices, maintaining a directional discrepancy. A removed wire could only take the descent to an earlier marked discrepancy, impossible on this rectangle. Thus all steps are in the remaining graph. At most $v-1$ binary choices suffice to reach an input. Each resulting rectangle certifies a rail, so the final partition size is at most $`(2^m-1)2^{v-1}\le2^{u+v}`$. Apply (2) from the partition bound with all rows. The stronger form with $m$ counts only **distinct suppliers**, even if many of their wires are removed.

## Choosing the wires

Use [Valiant's depth reduction as in Jukna, Lemma 1.4](https://web.vu.lt/mif/s.jukna/boolean/chapter1.pdf#page=10). Label each vertex by its depth in edges from inputs or constants, starting at zero. These $`\ell`$-bit labels increase strictly on every wire. Classify each wire by the most significant differing bit of its endpoint labels. Delete the $t$ smallest classes by number of wires. There are at most $2g$ wires, so $`u\le2gt/\ell`$. Drop the corresponding bits of every label. The first difference of any surviving wire remains with the same order. Hence the remaining paths have at most $`v=2^{\ell-t}`$ vertices. This proves (8). Combining with (3) proves (9).

For (10) it suffices to consider $`g\le N^2`$ since the larger case is immediate. Then $`\ell=\Theta(\log N)`$ by $`D=\Omega(N)`$ and $`D\le g`$. Choose $`t=\lceil\log_2\ell\rceil`$. Since $`2^\ell\le 2(D+1)\le 2(g+1)`$, the right side of (9) is $`O(g\log\log N/\log N)`$ for this choice. The left side is linear. This proves (10).

More precisely, for a constant lower bound on $`\beta`$ and fixed positive linear rates, any wire deletion leaving paths of fewer than a sufficiently small constant times $N$ vertices must touch $`\Omega(N)`$ distinct suppliers. Depth close to linear can be costly even at larger sizes. For example, when $D=O(N)$, choose a sufficiently large **constant** $t$ in (9) to get $`g=\Omega(N\log N)`$.

## Reuse and the original domain

The graph lemma is classical. The deduction here uses its cuts in the partial-word disagreement partition. Unfolding the entire circuit would only give the depth test. The partition above pays once per cut supplier, takes a single residual path and never treats general overlapping rectangles as disjoint. It gives a bound on the size of any purported robust circuit, including ones that compute no parity systems and have no prescribed graph structure. The bound is compatible with polynomial size.

Under the [earlier mask reduction](https://github.com/amcnamara/research-complexity/blob/e641e4d04916179b8d32497e0cf31eded25a1612/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-linear/masks.md) a binary rectangle DAG with $`s_0`$ physical vertices for arity $k$ gives at most $`(2k+1)s_0`$ binary gates, plus inputs and constants. If a comparison domain needs exponential size and the easy law has linear uniformity, then for bounded arity $`s_0=\Omega(N\log N/\log\log N)`$. Indeed, either $`s_0\gt N^2`$ or the return bound forces exponentially small acceptance at a sufficiently small linear erasure budget. No sparsity assumption or lower bound on the formula's refutation width enters the circuit argument.
