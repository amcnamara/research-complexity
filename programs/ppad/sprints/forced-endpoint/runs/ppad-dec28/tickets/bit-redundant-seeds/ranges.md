# A linear bound from the sets of labels that read each bit

[Sample comparison](sample.md) · [Check](check_ranges.py)

This condition allows arbitrary branching and adaptive revisits within a row. It measures the sets of **target labels** that can make a probe. Use the fixed target locality, comparison experiment and notation of [the sampled bound](sample.md#parameters-and-what-is-given). In particular $a=\lfloor w/4\rfloor$, $`r=2^{K'+1}-1`$ and $`\delta=1/(2r)`$. Choose an integer $`0\le v\le\ln(2k)`$, and now take

```math
t=2^{20}\delta^{-4}(v+1),\qquad l=\lfloor a/t\rfloor.
```

Again $l\ge1$ for sufficiently large $k$. For each ordered choice, control side, seed, exterior and good setup leaf, consider all words $u$ on the remaining sites in the six monitored rows. Include even assignments off the fibre. Use the **same** capped evaluation algorithms on every word. Form the family

```math
\mathcal R=\left\{
\{z:\text{the clipped pair at }u\text{ is heavy or probes }i\}
\ \middle|\ u\text{ any remaining word},\ i\text{ any remaining site}
\right\}.
```

A set of labels is shattered when the restrictions of this family to that set realize all its subsets. Assume no set of $v+1$ labels is shattered, meaning the VC dimension is at most $v$. It suffices that this holds at the **specified** clipping threshold $l$ for some common extension of the algorithms. Then

```math
p+(1+v)q+e=\Omega_{K'}(N).
```

In particular bounded dimension gives linear cost on the actual printed inputs, with unrestricted multiplicity on failures. The [general result](sample.md) applies when this condition yields no improvement.

## Simultaneous sampling

Fix the exterior and leaf. Sample $t$ independent uniform labels. With probability at least $47/48$, every member of $\mathcal R$ of uniform measure at least $\delta$ occupies **more** than a fraction $\delta/4$ of this sample.

For completeness use the two-sample argument of [Haussler and Welzl, Theorem 3.2 and Lemmas 3.4–3.5](https://link.springer.com/content/pdf/10.1007/BF02187876.pdf#page=7) with a positive first-sample threshold. If the assertion fails, choose one offending member. A fresh sample of the same size has fraction at least $\delta/2$ in that member with conditional probability at least $\delta/2$, by its mean. Thus the failure probability is at most $2/\delta$ times the probability that some member has second fraction minus first at least $\delta/4$.

After drawing both samples we may swap the two entries of each corresponding pair by independent fair coins. This preserves their joint law. On the fixed list of $2t$ labels before the swaps there are at most $`\sum_{j=0}^v\binom{2t}{j}`$ different membership patterns. Indeed when adding a position, the patterns on the preceding positions admitting both continuations have dimension at most $v-1$. Otherwise adjoining the new position gives a shattered set of size $v+1$. Induction by Pascal's identity gives the sum, with dimension zero allowing at most one pattern. Repetitions cannot increase the bound.

For a fixed pattern the swapped difference is an average of independent variables taking either zero or equiprobable signs. The [exponential moment estimate](sample.md#why-a-second-sample-suffices) gives probability at most $`\exp(-t\delta^2/32)`$ of reaching $\delta/4$. Summing over patterns and multiplying by $2/\delta$ gives the claimed failure bound. In detail, when $v\gt0$ put $X=t/v$. Weighting the binomial sum by powers of $1/(2X)$ bounds it by $`(2X)^v(1+1/(2X))^{2t}\le (2\exp(1)X)^v`$. Its logarithm is at most $`2v\sqrt X\le t\delta^2/512`$, using $`\ln(2\exp(1)X)\le2\sqrt X`$ for $X\ge1$. The latter holds at one and the derivative of the right side dominates. For $v=0$ the sum is one. In either case the error is at most $`(2/\delta)\exp(-t\delta^2/64)\lt1/48`$.

## Apply to the predictor

Use the [same prediction rule](sample.md#the-prediction-rule) with these parameters. For every intermediate word between the two completions, **all sampled transcripts are unchanged** because their actual queried bits were preserved. At every bit that changes, the corresponding member of $\mathcal R$ thus occupies at most the observed fraction of heavy labels. On trials continuing past step 1, this fraction is at most $\delta/4$. On the simultaneous sampling event every such member has measure less than $\delta$, even though the intermediate words depend on the sample. [The one-bit agreement rule](sample.md#a-local-rule-for-agreement) therefore preserves the completed function. Here the whole family was fixed before sampling, so no additional transfer of a fresh transcript is needed.

Replace the last error term per side in [the prediction calculation](sample.md#consequence) by $1/48$. Thus

```math
\frac7{24}\le\frac{32p+4(4q+e)}{a(n-2)}
+\frac{128q}{\delta l(n-2)}.
```

This is the asserted bound. For example the condition with $v=2$ holds if there is an ordering of labels in which every member of the family is an interval. Among three labels no interval contains only the first and last of them.

## Which range family matters?

The condition need not follow even from fixed probes per label. In the [mask control](sample.md#a-limit-on-predicting-from-uniform-replies-alone) with $h\lt l$, the $h$ ranges of labels on which a specified suffix bit is zero shatter $`\lfloor\log_2 h\rfloor`$ labels. For the suffix columns of those labels use all patterns. The unused positions in the row can also give empty ranges.

Taking the dimension separately at each word is weaker. For $M$ distinguished labels, let a procedure read $M$ common bits and read one additional bit exactly when the common bit indexed by the label is one. Other labels read only the common bits. Use $M+1\lt l$. At a fixed word the only possible ranges are the full set, the empty set and one other set. These have dimension at most one. Across words the range of that additional probe shatters the $M$ labels. This tests probe sets only. For instance the procedure can include these as redundant observations of a constant answer. It leaves open whether a different argument can use a dimension bound at each individual word.

[check_ranges.py](check_ranges.py) exhausts 65,536 families on four points for the pattern-count inequality and checks 510 conditional cases and eight mask widths. The sampling and cost estimates are hand proofs using the previously documented prediction and one-bit agreement arguments.

```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-redundant-seeds/check_ranges.py
```
