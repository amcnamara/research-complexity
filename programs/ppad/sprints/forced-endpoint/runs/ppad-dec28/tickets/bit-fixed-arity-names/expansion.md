# Removing the squared link hypothesis

This refinement is used in the final degree bound. Start with the [sparse setting](sparse.md#hypotheses), **dropping** the assumption on $`\sum_{C\ne\varnothing}u^{-|C|}L(C)^2`$. Keep the bounds

```math
\begin{aligned}
\lambda&=o(\sqrt u),\qquad
\delta=\max_r a_r+\max_j b_j+\max_{C\ne\varnothing}L(C)=O(u^{-\xi}),\\[0pt]
\sum_r a_r^2+\sum_j b_j^2&=O(1)
\end{aligned}
```

for some fixed $`\xi\gt0`$. Under just these assumptions all three conclusions there and the [unique-loop count](guards.md) hold. The single-event logarithmic approximation in the earlier proof is replaced by a finite signed sum over connected families. This allows the same small link threshold at every arity.

## First violated neighbor

Use any subset of the forbidden events and any independent record laws of bounded density as in [the avoidance calculation](sparse.md#logarithm-of-avoidance). Fix a total ordering of the events. For a literal set $D$ put $`w(D)=u^{-|D|}`$, let $p(D)$ be its probability, and let $`R(D)`$ be its participating records. Write $q(D,S)$ for its probability given avoidance of an event set $S$. We identify an event with its literal set. Stop with zero if $D$ is inconsistent or contains a member of $S$. Use the same stopping rule even under laws giving additional zero probabilities, so the expansion will depend only on the prescribed literals. All $D$ below have bounded size.

The initial local lemma induction in [the earlier proof](sparse.md#logarithm-of-avoidance) uses only the row maximum to give $`q(D,S)\le2p(D)=O(w(D))`$ for sufficiently large $u$. Indeed the sum of probabilities of events adjacent to a test on boundedly many records is $o(1)$. This proves the same fixed-slot marginal estimate. It also gives the lower bound $`\exp(-O(1+\lambda))`$ on the allowed fraction by multiplying conditional avoidance probabilities. Constants below may depend on the fixed size bound and density bound.

At a nonstopped node let $S_0$ be the events in $S$ disjoint in records from $D$. List the others as $`f_1,\ldots,f_l`$ in the total order. Put $`S_i=S_0\cup\{f_1,\ldots,f_i\}`$ and $`d_i=\Pr[\text{avoid } S_i\mid\text{avoid } S_0]`$. Conditional on avoiding $S_0$, the test $D$ still has probability $p(D)$. Subtract according to the first violated neighbor to obtain

```math
d_l q(D,S)=p(D)-\sum_{i=1}^l d_{i-1} q(D\cup f_i,S_{i-1}). \qquad (1)
```

Define $`a(D)=\sum_{r\in R(D)} a_r`$. The induction and a union bound give $`1\ge d_i\ge d_l\ge1-O(a(D))\ge1/2`$. All conditional probabilities in (1) are nonnegative. Thus their **unweighted** sum, including $q(D,S)$, is at most $2p(D)$. Replacing all coefficients by one gives

```math
q(D,S)=p(D)-\sum_i q(D\cup f_i,S_{i-1})+O(w(D)a(D)). \qquad (2)
```

The coefficient estimate is formalized in [Expansion.lean](Expansion.lean), with one lower bound on all the survival coefficients. [expand.py](expand.py) checks (1) and its error bound in finite ordered-record examples.

Each child incident with $D$ adds at least one literal because the parent did not stop. A child containing a forbidden event that still has to be avoided contributes zero, even if that event was not itself added as a step. This stopping rule prevents repetitions without dropping any positive conditional contribution.

## Summing the recursion

Use one root per event $e$ with $D=e$ and $S$ the earlier events. Fix an integer $`s\gt 1/\xi`$. Apply (2) at every nonstopped node of depths zero through $s-1$, leaving the conditional probabilities at depth $s$ as remainders. A history of depth $i$ has at most $h(i+1)$ literals. All size-dependent constants are fixed for this proof.

At each nonstopped node the sum of weights of its children is at most $`O_{h,s}(\delta)w(D)`$. Indeed if an adjacent event $f$ shares a record but no literal with $D$, summing its weights costs at most $a(D)$. Otherwise $`C=f\cap D`$ is nonempty and proper in $f$. For each such $C$ the sum of $`w(D\cup f)/w(D)`$ is at most $L(C)$. There are at most $`2^{h(s+1)}`$ possible intersections. This proves both a total weight bound $`O_{h,s}(\lambda)`$ and a bound at depth $s$ of $`O_{h,s}(\lambda\delta^s)=o(1)`$. The latter controls the conditional remainders.

For the local errors in (2) we need a more precise incidence bound. Let $`\mathcal T`$ denote the multiset of nonstopped histories of depth less than $s$, writing $`D_t`$ for the union of literals in history $t$. Then

```math
\begin{aligned}
\sum_{t:\ r\in R(D_t)}w(D_t)&\le C_{h,s}a_r,\\[0pt]
\sum_{t:\ j\text{ occurs as a label in }D_t}w(D_t)&\le C_{h,s}b_j,\\[0pt]
\sum_{t:\ B\subseteq D_t}w(D_t)&\le C_{h,s}w(B)
\quad(1\le |B|\le hs).
\end{aligned}\qquad (3)
```

Here the first two sums involve a fixed record or label, and the third a fixed prescribed set of literals. To prove them, observe that events in each history form a connected family for record intersection. An ordered sequence determines at most one history because all lists use a fixed order and (1) updates the conditioning set deterministically. Reorder the events starting with one involving the designated record or label, always adding an event adjacent to an earlier one. The number of original orders per reordered sequence is bounded by $s!$. The first event costs at most $a_r$ or $b_j$ after summing. At later steps allow also events entirely contained in the union so far. Each such step has bounded total relative weight, since there are only boundedly many subsets of that union and the other extensions have the preceding small-weight bound. For the third inequality begin with $B$ at cost $w(B)$ and then start with an event containing at least one of its literals. The entire sum may now allow any connected extensions, including redundant ones. At the desired histories the final weight has not changed, since $`B\subseteq D_t`$. All size bounds in this enlarged sum are at most $2hs$.

Consequently the errors sum to $`O_{h,s}(\sum_r a_r^2)=O(1)`$. Also $`\sum_e q(e,S_{\text{earlier}})^2=O(\sum_r a_r^2)`$, by the marginal bound and because each pattern uses a record. Expand the logarithm of the product of avoidance probabilities over the roots. We obtain

```math
\log\Pr[\text{avoid}]
=-\Phi+O(1),\qquad
\Phi=\sum_{t\in\mathcal T}(-1)^{\mathrm{depth}(t)}p(D_t). \qquad (4)
```

The same multiset and signs apply to each bounded change of the row laws for the same family. No convergence of an infinite series is needed. The number of terms in this analysis does not enter the printer clock.

## Applying the comparison to the output constraints

The [weight decomposition](sparse.md#weights-of-two-words) and distant-weight argument apply unchanged. We spell out both uses of (4).

**Small supports.** Ignore events touching rows prescribed to output one in the tilted numerator. In the original denominator remove exactly those events as well, paying at most $`\exp(O((i+j)\max_r a_r))`$ in the ratio. Indeed condition first on avoidance of the retained family and then impose each omitted event successively, using the marginal bound. The ignored rows need no tilt for the retained family. All relevant tilts to zero have bounded density.

For a retained history the change of its probability is in absolute value at most

```math
C_{h,s}w(D_t)
\left(\mathbf 1_{\{\text{some prescribed label in }I\cup J\}}+\frac{i+j}{u}\right).
```

Given its prescribed literals, the chance that any other slot of these records hits one of the two supports is $`O_{h,s}((i+j)/u)`$ before tilting. On triples missing the supports the density change after averaging the tables is $`O_{h,s}((i+j)/u)`$ as well, since the single-record output-one probabilities are at most $`1.52\max(i,j)/u`$. Use (3) and the total weight bound, even with the signs in (4). The log ratio is at most $`O(1)+O_{h,s}((i+j)(\max_r a_r+\max_c b_c+\lambda/u))`$. The same summable small-weight bound follows.

**Central supports.** Use the entire family. Write $`\Phi'`$ for the expression in (4) under the output tilts. The original and tilted laws here both have bounded density. The avoidance ratio is at most $`\exp(\Phi-\Phi'+O(1))`$. Use the [same Bernoulli and martingale comparisons](sparse.md#central-weights), now for the signed histories. To avoid notation conflict write $`D_{\rm err}=|y-b(x)|+|x-b(y)|`$ for the weight deviation.

* Expand each $`p'(D_t)`$ into the original probabilities of its possible triples multiplied by the corresponding output densities. The sum of absolute coefficients is $`O_{h,s}(\lambda)`$. Each product uses at most $hs$ records. On acyclic input dependencies, averaging the output absent from other inputs and continuing along the graph gives mean $`1+O_{h,s}(D_{\rm err}+1/u)`$. Coupling the bounded number of bits on the two fixed-weight slices to Bernoulli bits still costs $`O_{h,s}(1/u)`$.
* A cycle using an unspecified name has total absolute coefficient $`O_{h,s}(\lambda/u)`$. For a prescribed simple cycle of length $l\le hs$, even if its arrows belong to several different prohibitions, apply the **third** estimate of (3) to those literals. There are $`O_{h,s}(u^l)`$ possible cycles and each costs at most $`O_{h,s}(u^{-l})`$. Thus the cyclic part has bounded absolute weight.
* By the first two estimates of (3), each coordinate changes the sum by at most a constant times its corresponding row weight plus its label weight plus $`\lambda/u`$. These influence bounds have bounded squared sum. Revealing the fixed-weight bits in decreasing influence order again gives a bounded exponential moment for $`\mathbb E\Phi'-\Phi'`$.

This proves $`\mathbb E\exp(\Phi-\Phi')\le\exp(O_{h,s}(1+\lambda D_{\rm err}))`$. The two-dimensional Gaussian estimate finishes the bounded expectation. The [unread-position argument](guards.md#selecting-a-print) uses just this expectation, the allowed fraction, fixed-slot marginals and small individual label and link weights. Hence its unique-loop count also holds under the weakened assumptions.
