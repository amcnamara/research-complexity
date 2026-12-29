# Four views cannot all preserve a choice

Give seven distinct words of a single width the names $`P,X,Q,R,Y,H_1,H_2`$. A test chooses exactly one member of each three-word set. The choice is identical across all descriptions of that set at this width. No other cardinality is constrained.

For a nonempty subset $S$ of at most three of the first five names, append the first $`3-\lvert S\rvert`$ fillers from $`H_1,H_2`$ to make its triple. We will only read this table for **nonempty** $S$. Write $f(S,u)$ for the pick bit at $`u\in S`$ in this completed triple. In particular $`f(\{P\},P)`$ is a response on a genuine triple. In lists of names below, juxtaposition denotes a set.

Say the table preserves a view $V$ if

```math
f(S,u)=f(S\cap V,u)\quad
\text{for every } 1\le\lvert S\rvert\le 3,\quad u\in S\cap V.
```

Thus deleting all names outside the view and refilling the vacancies cannot change any observed bit. The entire comparison is between triples. When $S$ and $T$ have the same nonempty intersection with $V$, preservation implies equal bits on that intersection, even if the responses on the remaining words differ.

**Lemma.** The following four views cannot all be preserved.

| Observer | Names visible |
|---|---|
| First | $PX$ |
| First with a parameter | $PXQR$ |
| Second | $QY$ |
| Second with a parameter | $PQRY$ |

**Proof.** Suppose all four are preserved. Write $`p=f(\{P\},P)`$ and $`q=f(\{Q\},Q)`$. The bit at $P$ in any row containing it is $p$. First intersect with $PX$, then with $PQRY$ to remove $X$. Similarly the bit at $Q$ is always $q$ by intersecting with $QY$ and then $PXQR$.

Put $x=f(PX,X)$, $`e=f(\{Y\},Y)`$ and $r=f(PR,R)$. Consider the following four rows.

| Actual triple | Bits in the indicated order | Total |
|---|---|---|
| $PXQ$ | $(p,x,q)$ | $1$ |
| $PXY$ | $(p,x,e)$ | $1$ |
| $PXR$ | $(p,x,r)$ | $1$ |
| $PRY$ | $(p,r,e)$ | $1$ |

The $X$ bits use the first view. The $Y$ bits use the third. The two $R$ bits coincide because $PXR$ meets the fourth view in $PR$, and $PRY$ meets the second view in exactly $PR$. Both refer to the **same completed triple** with the first filler.

The first three totals imply $q=e=r$, so the last gives $p+2q=1$. Interchanging $P,X$ with $Q,Y$ respectively and keeping $R$ fixed gives $q+2p=1$ from $QYP,QYX,QYR,QRX$. Hence $3p=1$, impossible for a bit. [Views.lean](Views.lean) checks the intersections and the eight rows directly with natural number entries.

## Using a failed comparison

Suppose an observer already knows the words in its view and can test membership in each hidden name and each filler. Additionally, from any such hidden word passing that test it can recover the **same** unknown word $b$ of length $m$. All tests here must be available as polynomial size printed predicates. This is an extra premise of the following observation, separate from the lemma.

For any $S,u$ in the preservation test, prepare two triples, the completions of $S$ and $`S\cap V`$. Both have exactly the same visible part. For coordinate $i$, include that part unconditionally. Include a candidate hidden word from the first completion if its recovered bit $`b_i`$ is zero, or from the second if its recovered bit is one. A hidden word present in both is included either way. The resulting predicate accepts exactly one of the two original triples. Probe $u$.

If the two responses differ, the $m$ probes spell either $b$ or its complement, with one polarity throughout. Check both words. There is no need to know whether the two responses differ before running the experiment. Test all eligible $S,u$ and keep only verified targets. Thus failure to recover the target implies preservation of this view, whenever the stated hidden-word tests exist.
