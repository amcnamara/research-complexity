# What transfers to another saving

Keep $P=16v$, $`\ell=\log_2 P`$ and $`L=\log_2\ell`$. Use the [full decision model](branches.md) and the actual one-sided guarantees there. The [cut lower bound](cuts.md) quantifies over all physical circuits at a fixed polynomial degree. The [communication refinement](mixing.md) has an extra hypothesis. This note explains why the unrestricted statement on the tested families stops at order $`P/\ell`$ even if a better full design becomes available.

## Pay for just the initial NOT inputs

Let $A,B$ be any two certificates as in [the full search](branches.md#one-physical-search-and-a-full-fallback). They must satisfy

```math
                 A|_V=0,\qquad B|_U=1.
```

Assume that given the exact flags of a common nondecreasing score $Y$ with $`M=\Theta(P/\ell)`$ slots they have a positive implementation, including positive unary cuts of $Y$, costing $W$ gates altogether. The present certificates have $`W=O(P^4)`$. We may include the [reviewed regional pair](https://github.com/amcnamara/research-complexity/blob/4d6eeef6a17b2bd96ff9665e43daf4701bfc5e5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md) using the same raw weight index, taking the smaller fixed shift width throughout. Take OR of the lower answer with $`F_-`$ and AND of the upper answer with $`F_+`$. The promise where $A=0,B=1$ is then contained in the old disagreement.

Take a raw decision $G$ of size $s$ with $`k\le\lceil\ell\rceil`$ physical NOTs. It need only be correct on the required signs where $A=0,B=1$. No monotonicity or layout assumption on $G$ is needed. Put
```math
 t=\lceil\log_2 M\rceil,\qquad j=\min(k,t),\qquad c=\lceil\log_2(t+1)\rceil.
```
Fix any topological NOT order of $G$. Let $`s_0`$ count the binary gates ancestral to the **inputs** of the first $j$ NOTs, excluding those with no NOT ancestors. Count a shared gate once. Then a full decision with the following bounds exists.
```math
 \begin{aligned}
 \text{NOTs}&\le\max(k,t)+3,\\[0pt]
 \text{gates}&\le s+(2c+2)s_0+O(W+P^3),\\[0pt]
 \text{joint changes on an agreement chain}&=O(P/\ell).
 \end{aligned} \qquad (10)
```
Here the change count includes every actual NOT input and output and the decision. A chain in this assertion consists of comparable promised words on which the two certificates agree. The tested union in [the construction](branches.md) is one such domain. The order, the past and the choice of active locations can vary at every step.

Apply [the reviewed interval search](https://github.com/amcnamara/research-complexity/blob/4d6eeef6a17b2bd96ff9665e43daf4701bfc5e5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-residual/review.md#why-equal-totals-are-safe) **only through the first $j$ NOTs**, with positive cuts of $Y$ in place of its raw quotient. The hypotheses are exactly an index in $M$ slots and an ordinary signed circuit with at most $t$ NOTs. Take the initial subcircuit consisting of these gates and their ancestors. Its last forced output can be a constant. The [layer construction](https://github.com/amcnamara/research-complexity/blob/4d6eeef6a17b2bd96ff9665e43daf4701bfc5e5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-residual/review.md#a-forward-scan-and-a-count-by-layer) permanently settles the entire input word of this subcircuit and supplies the actual replaced NOT outputs, in addition to all index flags, on every input. Thus every settled gate used again in the suffix has its correct value. Multiple external consumers of an early wire cost no additional replay. Specifically, the interval method uses $t+3$ rounds. A binary gate at layer $`i\ge1`$ is copied temporarily only in rounds $i-c+1$ through $i+c+2$. The permanent copy counts in $s$ and layer zero is built once. Lookups and permanent flags use $`O(2^{2t+3})`$ gates. Computing $A,B$ now needs the positive work assumed above.

Continue the original topological computation. At each remaining NOT replace its input $D$ by
```math
                          A\lor(B\land D).
```
Use the same form at the final output. Where the certificates disagree on the promise, every original value is recovered in order. Where they agree, each remaining NOT input and the output are their common answer. The prefix is feedforward and uses no later gates. This accounts for the NOTs and all extra gating in (10). On a comparable chain the prefix of actual NOT inputs is lexicographically nondecreasing, by the first difference rule. Its range is at most $`2^{t+3}=O(P/\ell)`$. On an agreement chain the suffix is constant until at most one answer change. This proves the actual variation bound, even with the output as the only ordinary cut tap. [The masking option](branches.md#what-counts-as-a-consistency-observation) preserves these bounds.

This combines two earlier conversions. The [previous general fallback calculation](https://github.com/amcnamara/research-complexity/blob/4d6eeef6a17b2bd96ff9665e43daf4701bfc5e5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dependent-switches/transcript.md#exact-slack-and-scales) used $`O(2^k s)`$ gates by generating unary cuts of the entire NOT word. The [earlier replay calculation](https://github.com/amcnamara/research-complexity/blob/4d6eeef6a17b2bd96ff9665e43daf4701bfc5e5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-residual/review.md) preserves even the original signed result throughout, with no suppression guarantee on the later actual inputs. Only one correct decision is needed here. In particular no statement about the worst replay requirement for a lossless conversion follows from (10).

## Quantifiers at the cap

For the explicit design in [the first proof](branches.md), the two certificates alone reach $`\ell-L+O(1)`$ NOTs on their agreement set with both one-sided guarantees elsewhere. With full fallback, $`O(P^6)`$ gates suffice for the original $`\lceil\ell\rceil-17`$ bound. Specifying any split of the cut costs $`O(P^7)`$ by the coding there. These work on all sufficiently large orders, hence every subsequence, at the literal eighth power and respectively at any fixed exponent greater than six or seven. For any **fixed** upper bound $`C\ell`$ on expanding piece size, enlarge the region constant before building the circuit. The gate exponents remain unchanged. Thus one may first fix the target gate degree and the corresponding hard-task constant and then produce one full decision for the whole resulting collection.

Conditionally, a full or residual saving $S$ with $`S\to\infty`$ and $S=O(L)$ transfers through (10) with a saving at least $`\min(S,L)-O(1)`$. This covers either proposed upper target and smaller improvements. At degree eight $`s=o(P^8/L)`$ suffices, as does enough room for the more selective overhead in (10). Without slack, $`s=P^8`$ gives every fixed degree $`8+\epsilon`$ for $`\epsilon\gt0`$ by this argument. At any fixed degree $a$, the same estimate gives every exponent greater than $`\max(a,4)`$. A premise only along a subsequence gives a result there. This is a way to remove a proposed source of compulsory changes under a hypothetical saving. It does not establish that saving.

For arbitrary physical cuts the unconditional order on the tested permissions is $`\Theta(P/\ell)`$ at the indicated full budgets. In particular demanding a rank of order $d$ or order $`P/\sqrt\ell`$ changes **on some chain of these tests** fails. Even order $`P L/\ell`$ changes would exceed the example. A bound using an arbitrary chain in the whole promise remains open. Giving the output itself as a tap with its true NOT ancestors would turn that stronger bound into a lower bound on the original decision.

There is a useful caution about the [mixed gate threshold](mixing.md#quantitative-consequences). For one group of $r$ ordinary taps and $u$ ancestor NOTs there are at most $`2^{r+u}`$ possible complete records, since the ordinary bits and ancestor inputs determine the rest. The same fooling set gives $`b+r+u\ge n`$ directly. Thus for bounded $r$ and logarithmic $u$ a large communication deficit is already impossible. The midpoint implication in (9) is conditional, and **is not an independent midpoint lower bound for such separators**. The entropy bound is informative about actual height even for many positive exports where cardinality alone gives no height estimate. It charges a circuit that can transmit almost all the data on a single layer but would like few ordered changes on every chain.

With the [three original lower premises](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) the unrestricted comparison stays
```math
                 \ell-L-O(1)\le K_8(P)\le\lceil\ell\rceil-17.
```
There is no new unrestricted unbounded improvement, even a smaller gain or one on a subsequence. The first missing implication is a way to force changes **outside** the joint agreement set or to control mixed information for a class that contains the optimizers, without assuming a small number of crossing raw signals.
