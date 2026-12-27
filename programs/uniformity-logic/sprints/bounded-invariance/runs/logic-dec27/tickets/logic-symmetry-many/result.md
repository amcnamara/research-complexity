# Two names with counting and any finite list of successors

**Yes for three successors and for an arbitrary finite list per sentence.** This is a candidate for independent review under symmetry. Let $`\theta`$ use equality, two reusable variable names, ordinary counting quantifiers with fixed nonnegative integer bounds, and a finite unary and binary vocabulary. Among its binary predicates are $`S_1,\ldots,S_k`$, $`k\ge1`$, the directed immediate successors of independent linear orders on the same nonempty finite set. The order comparisons themselves are absent.

Let $`D_\theta(n)`$ mean that at size $n$ two evaluations disagree, changing **only** $`S_1`$. The domain, all ordinary relations and $`S_2,\ldots,S_k`$ must be identical. Those common data are existentially chosen. They are not an externally supplied table. Then the following hold.

* **Exact size.** One deterministic algorithm decides $`D_\theta(n)`$ at unary size $n$ in polynomial time for each fixed $`\theta`$, including bit costs and preprocessing. Its degree may depend on the whole sentence and on $k$. Run it at all smaller positive sizes as well for inclusive inspection.
* **Size-preserving translation.** For satisfiability one can eliminate counting and ordinary binary predicates with unary labels and one extra independent successor. For every positive finite size the original tuple of successors may be kept. Applied to a marked exchange, this also gives an ordinary two-variable disagreement test with the same disagreement sizes, changing only the original first successor.
* **Global existence.** Whether any finite disagreement exists is decidable via this translation and [Jeż, Michaliszyn and Witkowski, Theorem 1](https://arxiv.org/pdf/2610.19943v1#page=2). The exact algorithm does not rely on a termination bound for searching sizes. Global decidability alone would not provide the exact algorithm.

There is no asserted uniform polynomial in the varying description, no periodicity conclusion for the final spectra, and no count of all completions of the ordinary relations.

## Keep both evaluations in one structure

If two answers differ, start from a true traversal of $`S_1`$ and reach a false one by exchanging adjacent ranks. Such exchanges generate every permutation. At some step the answer changes from true to false. No other predicate is touched along this walk. Conversely a single such step suffices.

Write $`T=S_1`$. Introduce unary singletons $`A,B`$ at consecutive points $`a,b`$ with $`T(a,b)`$, checked by $`\exists x\exists y\,(A(x)\land B(y)\land T(x,y))`$. Introduce two unary predicates defined by

```math
P(x)\leftrightarrow\exists y\,(T(x,y)\land A(y)),\qquad
Q(x)\leftrightarrow\exists y\,(B(y)\land T(y,x)).
```

Universally close these definitions. With $`U=A\cup B`$ use the quantifier-free abbreviation

```math
\begin{aligned}
T'(x,y)\ \longleftrightarrow\ &
(T(x,y)\land\neg U(x)\land\neg U(y))\\[0pt]
&\lor(P(x)\land B(y))\lor(B(x)\land A(y))\lor(A(x)\land Q(y)).
\end{aligned}
```

This retains precisely the unaffected edges, reverses the central edge and reconnects the possible outside neighbors. Missing neighbors simply give empty predicates. The [earlier substitution lemma](https://github.com/amcnamara/research-complexity/blob/6aa4f69c10aae28283de9f2ed77721915c438a35/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-next/Swap.lean) checks the identity on all argument pairs. It works under counting and shadowing because no variable is captured in the atom replacement.

Take $`\Phi`$ to be the marker conditions conjoined with

```math
\theta(T,S_2,\ldots,S_k)\land\neg\theta(T',S_2,\ldots,S_k),
```

leaving all ordinary symbols unchanged. Thus $`\Phi`$ has an intended model of size $n$ exactly when $`D_\theta(n)`$ holds. It has no singleton model. If a bound of zero is allowed, answer no disagreement there.

## Why simultaneous cancellation now applies

The [earlier two-successor argument](https://github.com/amcnamara/research-complexity/blob/997cee91b988fc3a8ee34446caa61be7bdcaa3cb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-spectra/paths.md) repairs a cycle by finding a private edge or a whole shared cycle. With a third relation, two other successors can divide the edges of a cycle between them. Even exchanging the **whole** common edge diagram can merely transfer a cycle to another path. The [adverse example](evidence.md) exercises that failure.

[Jeż, Michaliszyn and Witkowski, pp. 3–5](https://arxiv.org/pdf/2610.19943v1#page=3) count configurations with signs so cycles cancel in all relations simultaneously. They handle ordinary two-variable logic and point out that redirecting distant witnesses can fail to preserve multiplicities. We use the following replacement for the witness step.

1. [Preserve counted witnesses](profiles.md). Record bounded selections for true lower bounds and every witness below a false threshold. Colour the graph so an active neighbor reserves its colour against all other outgoing selections of that vertex. Temporarily allow cycles. [Kopczyński and Tan, Corollary 9.1](https://arxiv.org/pdf/1304.0829v4#page=29) gives the joint feasible profile counts in this ordinary counting problem. Equal active diagrams define disjoint rectangles of potential pairs. Inside each rectangle only matched entries carry witness signals. Permuting entire columns realizes **any** requested matching with every outgoing witness count preserved. The two evaluations were combined before this step, so there is just one completion of their shared predicates to choose.
2. [Compute the exact signed sum](exact.md). A component mark is one bit per successor at each vertex. Refine each class only by bits of the relations on that pair. Odd marked multiplicity of relations causes sign reversal under a partner swap. Even multiplicity gives a full factorial. Sum the contributions with their signs over the allowed multiplicity vectors. The total counts configurations with no cycles, and positivity is exactly the required decision. Intermediate integers have $`O_\theta(n\log(n+1))`$ bits.
3. [Handle global existence separately](global.md). A semilinear set of allowed multiplicities is the set of letter counts of a regular language. One additional successor reads that language without adding points. Each requested slot is functional because it uses an actual named successor direction. This produces an ordinary two-variable instance for the cited finite satisfiability theorem.

[Evidence and replay](evidence.md) distinguish the new completion argument, the imported results and the scope of the Lean and finite checks.
