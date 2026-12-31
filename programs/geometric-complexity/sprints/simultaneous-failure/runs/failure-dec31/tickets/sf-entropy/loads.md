# What survives counting the labels of one fixed factorization?

**Structural lower bounds · [slack](../../../../../../OBLIGATIONS.md) · ENTROPY.** The [mutual information reduction](capacity.md) at `aaad3ebaa2093434e2de64d256f37c24597ee20d` mixed decompositions of arbitrary lengths. Here the factor list stays fixed, with an optional width cap. I get an integral rectangle bound from a single law on cells. I also find that **any extra entropy required from the negative block and from changes of translation beyond a positive facet and vertex can be made arbitrarily small** in the [padding comparison](../sf-cert/pullback.md) at `3324fb7bf48fa2039365502fc37fd705236f1232`. This holds simultaneously over joint laws, including ones chosen after seeing all the factors. The missing step is a cubic charge on positive facets and vertices themselves.

## Pay for the whole index

Take any finite nonzero table with an exact list of $r$ nonnegative products. Discard identically zero products. At positive cell $e$ let $`z_i(e)`$ be the share of term $i$. Choose $e$ jointly by any law $p$, then sample the term $K$ from these shares. The reciprocal of the smallest attainable largest label mass is

```math
 L=\max_p\frac{1}{\max_i\sum_e p_e z_i(e)}
   =\min_{c\ge0}\left\{\sum_i c_i:\sum_i c_i z_i(e)\ge1\ \text{at every positive cell}\right\}.
 \qquad (6)
```

Indeed maximize $`\sum_e t_e`$ over nonnegative masses with $`\sum_e t_e z_i(e)\le1`$ for each $i$. Summing the constraints bounds this objective by $r$. Normalizing the masses proves the first expression, and finite LP duality gives the second. A maximizing law can use at most $r$ cells by taking a basic optimum. Its min-entropy $`-\log_2\max_i\Pr(K=i)`$ equals $`\log_2 L`$. In particular a lower estimate on $L$ also lower bounds the largest attainable Shannon entropy in bits by its logarithm.

The dual has an integral consequence. In each positive cell some paying term must have $`c_i\ge1`$, since the shares sum to one. Thus the supports of **just those terms** cover the positive cells, with no rounding loss.

```math
 \mathrm{rc}(M)\le L\le r .                                         \qquad (7)
```

Here $`\mathrm{rc}`$ counts rectangles contained in the support. This is a statement for each actual list. The fractional cover bound on the matrix alone does not give the same conclusion about this law. For example, on the off-diagonal ones of an $N$ by $N$ matrix with zero diagonal the row patterns imply $`L\ge\log_2 N`$. Yet any signed test on dominated products has value at most four. Its value on the rectangle from a random subset to its complement is at most one, and for independent fair inclusions the expected rectangle is one quarter of the matrix. This demonstrates why the mutual information ceiling cannot simply be applied to the whole entropy.

## A law that works on the unrestricted sum

As in the [brief](../../../../SPRINT.md), fix any $`Q,R=C_n+Q`$ in dimension $`D=n(n+1)/2`$, before the prices. Let $A$ be the facet-by-vertex slack matrix of $R$. Put $`t_0=\lfloor n/2\rfloor`$ and $`m=n-t_0`$. For **every** decomposition of $A$, there is one law on positive facet-vertex cells with

```math
 \max_i\Pr(K=i)\le\frac{1}{t_0\log_2(m!)}                            \qquad (8)
```

when the denominator is positive. Those cells are available also on the positive block $T$ of any full matrix. A generating list contains all vertices and all facet rows are required.

To see (8), in any rectangle cover record the rectangles with a row among the facets containing a given nonempty face of $R$. The union of their column sets consists of precisely the vertices outside the face, since the intersection of the containing facets is the face itself. This includes the whole polytope by the empty record. Thus $`2^{\mathrm{rc}(A)}`$ bounds its number of nonempty faces. Each maximizing face of the target can be recovered from the corresponding sum face by testing which translates $`p(x)+Q`$ meet it. By the [reviewed prefix count, parts 1 and 2](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` the target has at least $`(m!)^{t_0}`$ faces. Apply (7). This places the known counting order in **one term distribution**, without improving the unrestricted order of the inequality count.

## Why a width cap still permits the adverse test

Let the original positive facet table have **any** fixed list of $b$ terms. Take a negative lift with $a$ inequalities. For the geometric cost comparison one may take $b$ from a positive lift and use that lift's list. In either lift free equations and unbounded fibers cause no extra terms by support duality. Use the published padding test of CERT cited above, with $`Q_t=Q+tR`$, $`R_t=(1+t)R`$ and $`s=1/(1+t)`$ for $`t\ge1`$. Its geometric charge is at most $a+2b$ for the two supplied lifts. We study which lower bounds survive this test.

Index the vertices of $R$ by $v$, with $`v=p(x_v)+q_v`$. Every price maximizing at $v$ maximizes at the two components. The vertices $`q_v+tv`$ generate $`Q_t`$ since these points attain every support. In fact for $`t\gt0`$ each is a vertex by a price uniquely maximizing at $v$. Use the facets of $R$ and let $B$ be the negative slacks at $`q_v`$. Then $`0\le B\le A`$. After division by $`1+t`$ the paired table of that comparison and its splitting into the two existing lists read

```math
 [\,(1-s)A+sB\mid A\,]
   =[\,(1-s)A\mid A\,]+[\,sB\mid0\,].                               \qquad (9)
```

The first summand uses the original positive product labels, the second the negative labels. The common matrix comparison therefore has at most $a+b$ labels. If the two physical copies of the positive lift must be distinguished, retain the block bit too, at most $a+2b$ labels in total.

**All sampling choices.** Each additional price row is a nonnegative combination of facet rows tight at one maximizing vertex $v$ of $R$. The same coefficients apply to $B$ since $`q_v`$ maximizes each of those prices. The negative generating points and all the translated positive points are convex combinations within their respective lists. Use the same combination on both summands. These facts are [the paired vertex argument](../sf-cert/pullback.md) and apply also at ties. Such choices give admissible fixed row and column factors before any law is selected. For physical lifts take the corresponding mixtures of dual optima and column preimages. A universal lower proof must handle these choices even if it could get more entropy with different ones.

At **each** positive cell $e$ the conditional probability $`\rho_e`$ of a negative label is at most $s$. On the left block this follows from $`sB\le s((1-s)A+sB)`$ term by term **in the cells** and preservation by nonnegative combinations. On the right it is zero. Conditional on a positive-list draw, its label law is a mixture of the original facet-vertex label laws. Indeed weight each contributing source entry by its expansion coefficient times its positive slack and normalize. Zero entries have zero weight. This gives a Markov description through a single positive facet-vertex cell $F$ on this event, even if the input law concentrates on a rare winner. The distribution of $F$ can depend on the entire input. It need not be a product.

### Consequences for counting

Denote by $`L_A`$ the value (6) for the chosen positive list and by $`L_t`$ its counterpart in the common-label comparison. Then for **every** menu of full prices and generators,

```math
 L_A\le L_t\le \frac{L_A}{1-s}.                                     \qquad (10)
```

Use the original vertices on the positive block for the lower inequality, choosing their trivial expansions. For the upper inequality take the optimal weights in (6) on $A$, divide by $`1-s`$, and put zero on the negative labels. Their weighted average at every cell is at least $`(1-\rho_e)/(1-s)\ge1`$. For separate physical copies assigning these same weights to both copies costs at most twice as much. In particular even the specified $t=1$ test loses at most a factor four for separate copies, irrespective of $a$.

If a universal $`L_t\ge cD^{3/2}`$ lower proof worked on common lists without a width cutoff, (10) would give $`b\ge L_A\ge cD^{3/2}`$ for every pair by letting $t$ grow at fixed $n$. With a promise $`a+b=o(D^{3/2})`$ the comparison remains inside that promise on the same sequence even for separate physical labels. A fixed numerical cutoff would have to allow the stated cost. Conversely, a cubic bound for (6) on **every** positive facet list transfers by restriction to the full table and costs nothing extra. The same comparison at support level is exact for rectangle covers. The paired table has two copies of the support of $A$, and nonnegative expansions carry a support rectangle cover to one of no greater size by replacing a row or column set by all new labels meeting it with positive coefficient.

### Consequences for other laws of the same index

For any fixed probability law on input cells, the term marginal is a mixture with mass $`1-\rho`$ on a law from $A$ and mass $`\rho\le s`$ on at most $a$ other labels. Padding the original alphabet by zeros, its distance in total variation from some law on $A$ is at most $s$. This estimate does not depend on which prices, columns or conditioning events were chosen **before** drawing the term.

Let $`H_A`$ be the largest Shannon entropy of a term marginal on the original list, and $`h_2`$ binary entropy. With common labels we have

```math
 H(K)\le H_A+h_2(s)+s\log_2\max(1,a).                               \qquad (11)
```

The same bound with $`H_A`$ replaced by the largest original $`I(F;K)`$ holds for the mutual information between the input and the sampled term. Reveal the list bit, then use data processing on the positive event and the alphabet size on the other. More precisely, let $F$ take a dummy value on the negative event. Given $F$, information about the input in the sampled term is at most $`s\log_2\max(1,a)`$. For separate physical copies each bound permits one further bit. Since the alphabet is finite for the fixed pair and lists, continuity gives the corresponding vanishing excess for every fixed positive order of Rényi entropy, including min-entropy, with the block bit merged. One may choose $t$ separately at each size before seeing any extra rows or laws. This conclusion excludes order zero. A positive but very rare term still counts toward the physical support. It also excludes conditioning retrospectively on a rare term without charging that event.

In particular the obstruction applies before minimizing over bounded lists. It does not rely on the convexity of their set. The paired-vertex identity by itself does not show that the positive law is inexpensive. The entropy in the facet-vertex sample might already carry the missing $`\tfrac12\log_2 D-O(\log\log D)`$ bits. Proving this for (6) would require excluding **all** subcubic dual weights on one positive table, or otherwise using the width promise. No such exclusion is established here.

## Comparison and checks

This is an integral extension of the [signed certificate comparison](../sf-cert/pullback.md) at the revision cited above. The [one-term rank test](../../../../../recovering-unique-disjointness/runs/udisj-dec31/reports/2026-12-31-003313-triples.md) at `7640c81f7cd1f9186b8feccc37c0f4814f85907b` can have a large profile for one term as the translation varies. All the weights in (6) remain attached to the original product labels. No rank is assigned to such a profile. A point addition gives $B=0$ and no negative event. A new lift gives a new list to test. A panel-only law is included, but panel-only exactness would not justify the facet restriction.

[Kumar, Li and El Gamal, v1, Section II](https://arxiv.org/pdf/1402.0062v1#page=2) minimize a common entropy for a given joint law under conditional independence. Here the label channel of an arbitrary exact decomposition stays fixed and the cell law is chosen afterwards. Finite LP duality, the entropy chain rule and data processing are standard. I have no independent review or priority verdict.

[Loads.lean](Loads.lean) checks coverage by heavy terms, weak duality, the negative mass bound under any common nonnegative expansion and transfer of dual weights. The order of choices, strong duality, polytope identities, Shannon estimates and limiting statements are hand proofs. Lean 4.19.0 with trust zero and warnings fatal reports only `propext`, `Classical.choice` and `Quot.sound` for all four declarations.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-entropy
(cd lean &&
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j1 --trust=0 -DwarningAsError=true "../$d/Loads.lean")
node graph/github_math.cjs "$d/loads.md"
```
