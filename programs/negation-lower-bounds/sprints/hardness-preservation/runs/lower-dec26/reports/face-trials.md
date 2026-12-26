# Recovering a rank saving on every draw at pointwise two thirds

**Supervisor candidate · [compare](../../../../../OBLIGATIONS.md).** Fix a sufficiently large K3 length and the conventions of [the graph restriction](face-runs.md#statement), including the constant $A$, the $Q$ independent edges and $`D=2d`$ defined there from the seed width. Suppose a finite input-independent law of single-output circuits of size at most $`n^A`$ and at most $q$ NOTs per draw succeeds with probability at least $`2/3`$ on every K3 word. Write $`K=2^q`$ and assume $K$ polynomial in $n$. Then

```math
W=3(K-1)-D\ \ge 0.
```

* The exact native graph bit $F$ at that length admits a rank $`0\le r\le W`$ with jointly polynomial positive cuts of $`2r+F`$ on the whole graph cube.
* **Three equally likely redesigned circuits** suffice for $F$ at pointwise success at least $`2/3`$. Each uses polynomial size and at most
$`\lceil\log_2(K-\lfloor D/3\rfloor)\rceil`$ NOTs. In particular, the number of ranks available to each draw falls by $`\lfloor D/3\rfloor`$. This need not decrease the rounded NOT count.

All costs use binary AND and OR, unary NOT including on inputs, free wires, constants and fan-out, and charge each gate once. Positive cuts use zero NOTs. The choices are external. The result pays for rebuilding the graph circuits. [Conditioning](face-runs.md#consequences-and-limits) alone can fail at this error. The proof uses the **mean of the actual restricted widths**, before replacing the law by a list. Taking the maximum first would lose the deduction.

## From a mean to one exact score

By [the fixed-face estimate](face-runs.md#statement), there is a single choice of tree words retaining all graph inputs on which the restricted circuits have occupied run counts $M$ satisfying

```math
\mathbb E(M-1)\le K-1-D/3+2d^2 n^{-3}\le W/3+1/100 .
```

Here $`2d=D\le n`$ and $`J\le K`$. Since the left side is nonnegative and $W$ is integral, we get $`W\ge0`$. Number the runs on each restricted draw from zero, starting a new run at every drop. For its rank $v$ and output $y$, all cuts of $`2v+y`$ are suffixes of the attained keys and hence positive at the original price by [the comparison argument](face-runs.md#truncate-at-the-step-number). In particular $`v\le M-1`$ even on incorrect draws. The label $F$ is ceiling HALF-CLIQUE since the tree answers differ.

Let $`\eta=1/(100K)`$. Take $`H=300K\lceil1000K(Q+2)\rceil`$ independent restricted draws. A single list exists such that

```math
\frac1H\sum_i(M_i-1)\le W/3+2/100,\qquad
\#\{i:y_i(x)\ne F(x)\}\le e=H(1/3+\eta)
\quad\text{for every }x.
```

Indeed apply the bounded-variable [Hoeffding bound used by GLOBAL](https://github.com/amcnamara/research-complexity/blob/0b321964a0b430080490a05f8013e5ac648bbc9e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-redesign/lift.md#taking-one-sample-for-every-graph-and-every-cut) to $`(M-1)/K`$ and to each error indicator. The probability of any upper deviation exceeding $`\eta`$ is at most $`(1+2^Q)\exp(-2H\eta^2)\lt1`$. The denominator makes $e$ integral.

Set $`b=H-2e`$, $`U=\sum_i v_i`$, $`Y=\sum_i y_i`$. The division below still works when the original success equals two thirds. Since $`W+1\le3K`$,

```math
(W+1)b/H-(W/3+2/100)=1/3-2\eta(W+1)-2/100\gt0.
```

Thus $`r=\lfloor U/b\rfloor\le W`$. This is the application of [the finite-list score argument, equation (3)](https://github.com/amcnamara/research-complexity/blob/bea3fcf518d57d427bd96a03868f0145422e1399/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/capacity.md#from-the-list-to-a-score) to different widths on different rows. Even cuts of $`2r+F`$ test $`U\ge jb`$. Odd cuts at $`2j+1`$ test

```math
[U\ge(j+1)b]\ \lor\ \big([U\ge jb]\land[U+Y\ge(j+1)b+e]\big).
```

Inside the cell $`jb\le U\lt(j+1)b`$, a no word has $`Y\le e`$ and a yes word has $`Y\ge b+e`$. All tests are positive because $U$ counts the even cuts on the list and $`U+Y`$ counts the odd cuts. For each array of at most $HK$ bits all thresholds cost at most $`2(HK)^2`$ gates by prefix counts. Buying every original cut separately and adding the selectors costs $`O(HK(n^A+1)+(HK)^2+W+1)`$. As $`Q=\Theta(n)`$, the cost is polynomial in the native input length.

## Back to three choices

For $`i=0,1,2`$ use

```math
r_i=\left\lfloor\frac{r+i}{3}\right\rfloor,\qquad
r_i+f_i=\left\lfloor\frac{r+1+F+i}{3}\right\rfloor.
```

Both right sides have positive cuts by thresholding $r$ or $`r+F`$. Their difference is a bit. The three differences sum to $`1+F`$ by summing over residues, giving exactly two correct rows on every word. This is the ternary case of [the earlier residue construction](https://github.com/amcnamara/research-complexity/blob/bea3fcf518d57d427bd96a03868f0145422e1399/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-dyadic/capacity.md#from-a-score-to-exactly-the-requested-denominator). Each row satisfies

```math
r_i\le\lceil W/3\rceil=K-1-\lfloor D/3\rfloor .
```

To decode a row, split its range into a padded binary tree. At each depth OR the active interval flags masked by their midpoint rank cuts, complement once, then route to the two children. At the leaf select the corresponding odd cut of $`2r_i+f_i`$. This spends one NOT per depth, with $`O(K)`$ additional gates. A single rank requires just the odd cut.

**All-length consequence.** Given such K3 laws at all sufficiently large lengths, take $`n=8v^2`$ at each graph order $v$. If [the invariant redesign claim](https://github.com/amcnamara/research-complexity/blob/0b321964a0b430080490a05f8013e5ac648bbc9e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-redesign/lift.md) holds, apply it to the exact schedule $`W+1`$ before the ternary split. Then all three ranks and all three output functions can be vertex-invariant at the same prices up to polynomial overhead. The family step requires other orders. The basic three-choice conclusion works at individual lengths.

[Five Lean lemmas](FaceTrials.lean) check the integer budget, odd cut, row range, vote count and saving. They leave the fixed-face estimate, sampling, gate construction and asymptotic claims as hand arguments. No independent verdict or priority claim on the combination. The K3 lower budget remains open beyond the earlier scale.
