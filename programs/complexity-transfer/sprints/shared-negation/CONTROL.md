# How many different NOT inputs can the proof tolerate?

[Brief](SPRINT.md) · [Reviewed counting argument](../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md) · [Finite controls](control.py)

This working deduction extends the counting step of the earlier argument. It is a target for testing. Finding a useful product for a general circuit remains open. No priority claim is made.

## What must be preserved

Use one allowed circuit of size $s$ with $k$ NOT gates on the fixed promise. In topological order record the actual **inputs** of its NOT gates, a $k$-bit word. Assume a single positive wire substitution realizes a conjunction of $m$ independent copies of a task with no monotone separator of size at most $s$. It must map every relevant completion into its correct closure. In each copy the all-ones point is positive.

Start at all ones. Vary one fresh copy, keeping earlier minimizing positives fixed and later copies at ones. Keep the positive with minimum transcript and continue. Under the [guard argument](../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md), the minimum on positives is strictly less than the maximum on negatives. Otherwise the monotone comparison at the minimum separates the copy within budget. That maximum cannot exceed the previous transcript. This gives $m+1$ distinct positive words. The negative words need not share a prefix.

## Test a fraction of the positive words

For each binary prefix $u$ of length at most $k$ choose a finite nonnegative weight $w_u$. Define the score of a word and the mean of the score on a uniform **word**, respectively, by

```math
 g(x)=\sum_{u\text{ prefix of }x}w_u,\qquad
 W=\sum_u w_u2^{-|u|}.
```

Suppose the average score on the $m+1$ retained positives is at least $\alpha\gt0$. Then

```math
 \alpha(m+1)\le\sum_{i=0}^m g(a_i)
 \le\sum_{x\in\{0,1\}^k}g(x)=2^k W.
```

The second inequality uses distinctness and nonnegativity. Each prefix has exactly $`2^{k-|u|}`$ completions. Overlapping prefixes are paid with their multiplicities. The same calculation works for any nonnegative score whose uniform mean can be bounded independently.

* **Full prefix agreement.** One prefix of length $j$ gives $W=2^{-j}$ and $\alpha=1$.
* **Partial coverage.** With $B$ prefixes of length $j$ and unit weights, it suffices that a fraction $\alpha$ of the sequence lies in their union. Prove $`\alpha(m+1)2^j/B\ge cP`$ for a fixed $c\gt0$ to get $`k\ge\log_2 P-O(1)`$.
* **Intermediate victory.** With $`\ell=\log_2 P`$, proving $`\alpha(m+1)/W\ge cP/\ell^\beta`$ for fixed $`0\le\beta\lt1`$ reduces the coefficient of the current loss to $\beta$. Report even a weaker unbounded gain over $P/\ell$ separately.

## When the test has no force

A score chosen after seeing the words can still satisfy the inequality, but selecting the observed complete words simply makes it an equality. A positive product with little transcript variation under a convenient input distribution need not concentrate on the retained sequence. An ordered list can visit each prefix uniformly while nearly every input outside the list gives just one word. Any averaging argument must give a bound on this sequence or produce another set of certified distinct words.

Here is a sharp control at limited observation depth. For $0\le r\le k$ take the $2^r$ words beginning with each possible $r$-bit string, followed by zeros, sorted in descending order. Every score supported on prefixes of length at most $r$ has average **exactly** $W$ on these words. This follows by counting prefixes, including the empty prefix. Their monotone order alone yields no concentration. The control is a list of integers. Realizing such a list on every admissible product of a correct cheap separator would be a much stronger result.

The [script](control.py) checks the weighted inequality including overlaps, the exact uniform counterexample and the full-word equality. It validates only this finite counting step.
