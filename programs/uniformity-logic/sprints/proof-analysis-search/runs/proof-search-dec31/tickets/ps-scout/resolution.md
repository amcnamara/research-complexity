# Where the Resolution length bound applies

**Specific obstruction.** Resolution has two roles in this comparison. The formula describes a bounded Resolution refutation. A separate, outer proof refutes that formula. Michal Garlík’s bound applies when **the outer proof is itself in Resolution**. The first mismatch for fixed-depth threshold Frege is the outer proof alphabet. Allowing threshold formulas in place of clauses already changes the quantified object. Fixing the depth or the size allowance does not repair this mismatch.

## Which statement to cite

Use [Garlík, MFCS 2019, Theorem 2, p. 37:2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol138-mfcs2019/LIPIcs.MFCS.2019.37/LIPIcs.MFCS.2019.37.pdf#page=2), [published 20 August 2019](https://doi.org/10.4230/LIPIcs.MFCS.2019.37). For the paper’s single-parameter $`\mathrm{REF}(F,\tilde s)`$, write

```math
u=\left\lfloor\frac{\tilde s}{n+1}\right\rfloor .
```

For every $`\epsilon\gt 0`$ there are $`\delta\gt 0`$ and an integer $`t_0`$ such that the following holds. Take an unsatisfiable CNF $F$ with $r$ clauses in $n$ variables and integers $`r\ge n\ge 2`$ and $`\tilde s`$ satisfying $`u\ge\max\{r^{3+\epsilon},t_0\}`$. Every Resolution refutation of that formula $`\mathrm{REF}(F,\tilde s)`$ has length strictly greater than $`2^{u^\delta}`$.

The universal quantifier ranges over individual refutations. It places no uniformity requirement on how a family of proofs is chosen. It measures outer length. The [brief](../../../../SPRINT.md) gives a unary bound inside the statement. A cap on the length of the supplied outer proof would be a separate hypothesis. For a comparison within Resolution, one must still identify the same encoding and parameter, the unsatisfiability premise and a relevant outer length cap. The theorem leaves other encodings, other systems and the use of a supplied proof outside its scope.

## Two checks on the range

These are arithmetic consequences of the printed hypotheses.

* Fix the theorem’s constants and let $`B=\max\{\lceil r^{3+\epsilon}\rceil,t_0\}`$. At $`\tilde s=(n+1)B-1`$ the floor is $`B-1`$, while rounding up would give $B$. Increasing $`\tilde s`$ by one reaches the exact threshold for those constants. This distinguishes eligibility under the theorem from a claim that the actual proof length changes at that point.
* Even $`\tilde s=(n+1)r^3`$ fails the range for **every** $`\epsilon\gt 0`$, since $`u=r^3\lt r^{3+\epsilon}`$ for $`r\ge2`$. Saying only that the unary bound is polynomial leaves this test undecided.

## Version check

The [29 May 2019 preprint, v1, Theorem 26, p. 21](https://arxiv.org/pdf/1905.12372v1#page=21) has the same floor in both hypotheses and the exponent. The preprint’s Theorem 2 on p. 3 instead concerns $`\mathrm{SAT}^{n,r}\wedge\mathrm{REF}^{n,r}_{s,t}`$, corresponding to [proceedings Theorem 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol138-mfcs2019/LIPIcs.MFCS.2019.37/LIPIcs.MFCS.2019.37.pdf#page=3). Proceedings Theorem 1 also has a different, two-parameter formula. This is a numbering change across editions.

Both displays of the single-parameter bound were checked visually against the PDFs on 31 December 2026. A web text rendering showed ceiling signs. The printed brackets open at the top in both PDFs. The [arXiv history](https://arxiv.org/abs/1905.12372) listed v1 only. The [ECCC record TR19-084](https://eccc.weizmann.ac.il/report/2019/084/) lists publication on 6 June 2019. Its PDF was unavailable for comparison. No correction was identified in these records or the publisher entry.

This is a statement and version audit. No independent proof check, formal verification or priority claim is attached.
