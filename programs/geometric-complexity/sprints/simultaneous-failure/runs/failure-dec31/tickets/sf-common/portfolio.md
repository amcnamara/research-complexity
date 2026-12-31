# How much of the history must a shared reference reveal?

**SYNTH · structural lower test · author proof.** A lower bound on the *mean* rank of a change and an almost-everywhere payment obstruction could hold on different histories. Here is a way to put them on one path. On a hypothetical cheap sequence, for each fixed $`0\lt\delta\lt1`$ even a list of $`2^{(1-\delta)pt}`$ arbitrary reference matrices fails to approximate the actual differences at rank $`c_\delta tm/\log n`$ except on an exponentially small fraction of histories. The reference can be selected after the entire draw. The argument extends [PARTITION's fixed-reference proof](../sf-residual/reference.md) at `647679395e3a06f53597b9b57ec2cfb7db8360ec` to **arbitrary laws**, by isolating uncertain bits before disclosing the moving basis. It does not improve the [unrestricted physical bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`.

## 1. Statement with a shared index

Use the [same lifts and exposure tree](orders.md) at `af75f881c5ebe3983782bccea817ebe97cb6e00b`. The argument also works without the intermediate calibrated substeps. The positive lift has $b$ physical rows. At step $h$ take $`J_h`$ to be all positive rows first tight throughout the full lifted face by the end of that step, including its refinements. Let $`I_h`$ be all triples $`(j,x,k)`$ where control $x$ matches label $j$ through $h$ and $`1\le k\le m`$. At a single terminal negative vertex form the positive slack difference table $F$, taking payload $`e_k`$ minus payload zero. For each $`h,j`$, let $`O_{hj}`$ consist of all $m$ triples at the control matching through $h-1$, opposite at $h$ and zero afterwards.

Only the following three properties from [the parent equations](../sf-residual/proof.md#the-common-faces-and-the-parent-equations) at `f06d6b72acf956fde53a312a6ce743da235c142e` are needed.

1. The $`J_h`$ are disjoint on each path and determined by its prefix through $h$.
2. The table satisfies $`F[J_{\le h},I_h]=0`$ with the subscript denoting union.
3. Each $`F[J_h,O_{hj}]`$ has rank $m$.

The first two follow from full preimage tightness. For the third, the full-step child has exactly the prescribed target matches and the generic last refinement puts negative directions inside their direction space. The parent map for the mask therefore applies to the whole $`J_h`$, even when those rows tightened in stages. The [residual review](../sf-check-04/review.md) at `7e63df615b89560225d4c06254c3960198178753` covers the original parent only.

Let $`\Sigma`$ be the complete array of mask bits, under **any** probability law. Allow a jointly distributed finite index $W$. Each possible value fixes an arbitrary real reference matrix $`B=B_W`$ of the shape of $F$, with no zero requirement. The choice of $F$ may still depend on all of $`\Sigma,W`$. Even the tree may be specified by $W$ provided item 1 holds once $W$ is given. Define

```math
 r=\mathrm{rank}(F-B),\qquad L=1+\lceil\log_2(bt+1)\rceil .
```

Let $`g_h`$ be the rank gained by adjoining $`B[J_h,I_h]`$ to $`B[J_{\lt h},I_h]`$, and $`g=\sum_h g_h`$. For $`0\lt\alpha,\tau\lt1/2`$ and $`0\lt\lambda\le m`$, using entropy in bits and binary entropy $`h_2`$, I obtain

```math
 \begin{aligned}
 \mathcal H(\Sigma\mid W)
 &\le (2\alpha+h_2(\tau)+e^{-\lambda/2})pt
       +1+L\mathbb E g+\lambda b/m\\[0pt]
 &\qquad+\frac2m\left(p\mathbb E r+
      ((2+1/\alpha)p+t/\tau)\mathbb E g+b/\alpha\right),
 \qquad g\le r .                                                    \qquad (1)
 \end{aligned}
```

The index is shared by all physical rows. Its information is accounted for once in the conditional entropy. No independence of the mask bits given the index is assumed.

## 2. What is inherited path by path

Here are the details from [PARTITION's rank calculation](../sf-residual/reference.md#one-path-and-its-new-ranks), also using the increment from [MIX (3)](../sf-barycentres/directions.md) at `439aeace4d577706d65e561d24eeba784484f50d`. Choose a subset $`D_h`$ of $`J_h`$ witnessing the new basis of size $`g_h`$ on $`I_h`$, using a fixed tie rule. Those rows of $`B-F`$ over all times are independent. In a relation take the latest time present and restrict to its $`I_h`$, where all rows of $F$ in the relation vanish. The new basis is independent modulo earlier rows there. This proves $`g\le r`$.

Write $`K_h^-`$ for the span of the earlier rows of $B$ as functions on **all** triples. Adjoin the rows in $`D_h`$ to get $`K_h`$. Denote dimension on columns $A$ by $`d(K,A)`$. Restrictions to labels $U$ are indicated by a vertical bar. For every fixed $U$,

```math
 d(K_h^-,I_{h-1})\le\sum_{l\lt h} g_l,\qquad
 \sum_h\big(d(K_h,I_{h-1}|U)-d(K_h,I_h|U)\big)\le g.                 \qquad (2)
```

Indeed only $`g_h`$ generators are added before the restriction at $h$ and afterwards the span on the restricted columns agrees with that of all rows through $h$. This telescopes.

For each row $i$ in $`J_h`$ subtract a combination from $`K_h`$ agreeing with $`B_i`$ on $`I_h`$, giving a corrected row $`Z_i`$. Make the identical linear operations on the original $F$ to get $`F'`$. On each $`J_h`$ both tables vanish on $`I_h`$. The sum of the ranks of $`(Z-F')[J_h,I_{h-1}]`$ is at most $r$. Take the nonsingular minors on the first departing columns at each step. Their union gives one block triangular minor of the linearly transformed difference. On $`O_{hj}`$, the row operations lose at most $`g_h`$ rank from $F$ since all earlier rows vanish there. Pick a row basis of $`Z[J_h,O_{hj}]`$ for each cell and call these the pivots. The total shortfall from $m$ pivots per cell is at most $`p(g+r)`$. All these choices precede the training split.

## 3. Uncertain bits under a nonuniform law

Independently draw $`\theta`$ uniformly in $`[\alpha,2\alpha]`$ and include each label in a training set $T$ independently with probability $`\theta`$. A row is compatible on a column set at $h$ if its original $B$ row agrees there with an element of $`K_h`$. The training test on $`I_h|T`$ is monotone in time as the restriction shrinks and the spaces grow. A pivot at $h$ always passes at $h$.

For held-out pivots first discard those already compatible at $h$ on $`I_{h-1}|T`$. We need the following bounds conditional on the path, as in [PARTITION's split](../sf-residual/reference.md#learning-the-time-from-some-labels).

* When compatibility on these parent columns persists on adding label $j$, take $`U=T\cup\{j\}`$. The corrected rows at this cell are restrictions of elements of $`K_h`$ vanishing on $`I_h|U`$. Independence on $`O_{hj}`$ bounds the number by the dimension drop for $U$ in (2). For fixed $`\theta`$ the probability of $`T=U\setminus\{j\}`$ is at most $`1/\alpha`$ times that of $`T=U`$. Thus (2) bounds the expected total of these discards by $`pg/\alpha`$.
* Otherwise adding the held-out label breaks compatibility. For a fixed physical row at its one step, incompatibility on these columns is an increasing event of $T$. The derivative of its probability in $`\theta`$ is the sum of the probabilities that adding each label changes that event. This follows by differentiating the multilinear expectation in the individual inclusion probabilities first. Requiring the label to be absent can only lower the count. Integration on $`[\alpha,2\alpha]`$ gives at most $`1/\alpha`$ per row, hence at most $`b/\alpha`$ in total.

The remaining pivots are at first success on the training columns. Reveal the held-out bits in order of step, then label. For a held-out cell let the **prior** consist of $`W,T`$, all training words and the previously revealed bits. A bit is uncertain if both answers have conditional probability at least $`\tau`$. The definition does **not** include the current basis disclosure.

At a cell let $A$ be the current matching columns on training labels and held-out labels already revealed at this step. Let $`C_0,C_1`$ be this label's two candidate child blocks in its parent. Test compatibility in $`K_h`$ on $`A\cup C_v`$ for both answers $v$. For each remaining pivot the correct test passes. If both pass, subtracting the correcting function from the other witness gives an element of $`K_h`$ vanishing on $A$ and agreeing with the pivot's corrected row on the wrong block. By independence on $`O_{hj}`$, which lies in that block, the ambiguous count is at most $`g_h+a_{\rm wrong}`$ where

```math
             a_v=d(K_h^-,A\cup C_v)-d(K_h^-,A).
```

The two numbers $`a_0,a_1`$ are determined by the prior because all earlier row groups are known. At an uncertain bit,

```math
 \tau\,\mathbb E[a_{\rm wrong}\mid\mathrm{prior}]
        \le\mathbb E[a_{\rm correct}\mid\mathrm{prior}].             \qquad (3)
```

Indeed each wrong-answer probability times $`\tau`$ is at most the corresponding correct-answer probability. This replaces the equality of expectations for fair bits. The correct increments telescope within each step to at most $g$ by (2). Hence ambiguity at uncertain bits costs at most $`(p+t/\tau)\mathbb E g`$.

Let $`w_{hj}`$ count remaining pivots with unique prediction at a held-out uncertain cell. Combining all losses gives

```math
 \mathbb E\sum_{\rm held,\ uncertain}(m-w_{hj})
 \le p\mathbb E r+((2+1/\alpha)p+t/\tau)\mathbb E g+b/\alpha .          \qquad (4)
```

## 4. Entropy accounting

Sample each physical row independently with probability $`\lambda/m`$ to form $S$, independently of everything so far. Reveal the training words, costing at most $`2\alpha pt`$ bits of entropy on average. Give the following additional information.

* List the $g$ pairs $`(h,i)`$ for $`i\in D_h`$ in order, each with a leading one and $`L-1`$ bits for its name. End with a zero.
* For each sampled row give one flag saying whether it belongs to some $`J_h`$ at the time of its **first** successful training test.

Given $T,S$ this message has conditional entropy at most $`1+L\mathbb E g+\lambda b/m`$ on average. The descriptions form a prefix code. For completeness, disjoint extensions to maximum length give $`\sum 2^{-l}\le1`$ for lengths $l$. Concavity of log applied to $`2^{-l}/\Pr(\mathrm{description})`$ gives the entropy bound. The sampled set and training set are independent of the history and the index.

Now use the chain rule for the remaining bits given this message. At each held-out bit, its prior is known. On the event that the bit is not uncertain, its conditional entropy before the message is at most $`h_2(\tau)`$. Further information can only reduce this entropy **in expectation conditional on that prior**. At uncertain cells use the disclosed $`D_h`$ and earlier groups known from the prior. For each flagged row whose first successful training test is now, run the two compatibility tests. Any unique prediction must be correct, since this flag certifies membership in the current group. If such a prediction exists the conditional entropy is zero, otherwise it is at most one.

Whenever any of the $`w_{hj}`$ eligible pivots is sampled, such a prediction exists. These pivots were fixed before sampling. For $`w_{hj}\ge m/2`$ the chance of missing them all is at most $`e^{-\lambda/2}`$. For fewer pivots charge $`2(m-w_{hj})/m`$ instead. Combining the entropy chain with (4) proves (1). In particular no independence of a next bit from a message computed using that bit has been presumed.

## 5. Exponential exclusion on the full tree

Take $`p=t=m=\Theta(n)`$ equal and $`b=o(ptm)`$. Fix $`0\lt\delta\lt1`$ and a list of at most $`2^{(1-\delta)pt}`$ matrices before the draw. Call a history exceptional if **any** permitted choice of terminal table has rank distance at most $`\delta tm/(8L)`$ to any list entry. Then

```math
       \#\{\text{exceptional histories}\}\le 2^{(1-\delta/2)pt}
                         \qquad\text{for all sufficiently large sizes}.      \qquad (5)
```

If nonempty, put the uniform law on those histories and let $W$ select a witness for each. Here $W$ names only the reference. The corresponding terminal choice is free. Fix $`\alpha,\tau`$ small and $`\lambda`$ large so the first coefficient in (1) is below $`\delta/4`$. The $`L\mathbb E g`$ term is at most $`\delta pt/8`$. All remaining terms are $`o(pt)`$ by the rank cap, $`L\to\infty`$ and subcubic budget. Thus $`\mathcal H(\Sigma\mid W)\le\delta pt/2`$ eventually. Add $`\mathcal H(W)\le(1-\delta)pt`$ to obtain (5). Under a uniform full draw the probability is at most $`2^{-\delta pt/2}`$.

In particular $`\mathbb E r=o(tm/L)`$ implies $`\mathcal H(\Sigma\mid W)=o(pt)`$ for any law. If the reference at $W$ is the actual fixed table at a terminal vertex named by $W$, its rank error is zero. Almost the entire history is then determined in the sense of conditional entropy. The physical description of a negative vertex can still cost as much as $a$ bits. In this regime $a$ need not be small relative to $`pt`$. The theorem rules out a shared reference losing a fixed fraction of the history information. It gives no charge per repeated use of the recovered bits.

**Attribution and coverage.** The moving bases, two training discards, row sampling and first-success message are PARTITION's. The changes here are the arbitrary history law, uncertainty split, control of ambiguous cases before the disclosure and application to a portfolio chosen on the same histories as [the actual payments](orders.md). [WALL](../sf-alternative/corners.md) at `7aaae282c2e478c20d998702d4d56379bcb2670d` measures information on the individual orientations of price arrays. Here the conditional entropy concerns the full history of the reference table. The derivative identity is [Russo's formula, Grimmett, Theorem 3.1](https://arxiv.org/pdf/1604.04849#page=3), derived above. I checked program and paper semantic results for prediction with rank and conditional entropy, and the offline references and citations for that preprint, [its journal identifier](https://doi.org/10.1007/s10955-016-1497-9) and [McMillan](https://doi.org/10.1109/TIT.1956.1056818). The coverage limits in [orders](orders.md) apply here too. The first two lacked a resolved S2AG key, and the McMillan entry had 42 incoming and no outgoing S2AG records. No priority or independent verdict.

[Portfolio.lean](Portfolio.lean) checks five local estimates, including (3), the missing-pivot accounting, sampling and the last entropy subtraction, with standard axioms at trust zero. [Exact replay](portfolio.py) uses [the pinned rank helpers](../sf-residual/reference.py), three laws including one supported on a proper subset, two correlated references and 28,080 biased two-point comparisons. The weighted wrong and correct old increments in the second law are 2,006 and 2,048. The equality in the fair argument cannot simply be retained. The general linear algebra, entropy chain, geometric application and asymptotic exclusion are hand arguments.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-common
python3 -B "$t/portfolio.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Portfolio.lean")
node graph/github_math.cjs "$t/portfolio.md"
```
