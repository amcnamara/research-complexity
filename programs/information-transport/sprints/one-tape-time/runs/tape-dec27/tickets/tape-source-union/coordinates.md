# Another cubic regime from bounded independence

Take $`B=n^3`$ in the [same setting](union.md#setting). This condition handles strong dependencies within each branch when the directions involved in different branches admit a suitable common description. It does not require the [hit count moment bound](ranks.md#how-ranks-enter).

## Condition and transfer

For each schedule, partition $`V_t`$ into affine cells of codimension at most $`n/4`$. Allow a different family of at most $`n^5`$ binary linear forms on each cell's direction space, using any origin in the cell. Write

```math
r=\left\lfloor\frac{n}{100p}\right\rfloor,\qquad
s=\left\lfloor\frac{\sqrt n}{p}\right\rfloor.
```

Assume any at most $r$ distinct forms in this family are independent. Require each branch on the cell to be determined by at most $s$ of the forms. A form may be reused by arbitrarily many branches. The given equations can be rewritten as long as each resulting branch is unchanged. Global independence of the forms is unnecessary.

Then a single outside word has acceptance at least $`1/2-o(1)`$ for any common schedule law with half coverage on every donor.

**Proof.** Fix a cell $C$. Under $`Q_C`$ the form bits are exactly $r$-wise independent and fair. For a nonempty product of at most $r$ different signs, its expectation against $Q$ times $`1_C`$ vanishes. Extend the sign to the ambient space. Its expectation times $`1_C`$ under $D$ is at most $`\delta`$ in absolute value by the [twisted flat argument](../tape-source-span/affine.md#from-signed-tests-to-the-same-outside-word). Also $`D(C)\ge Q(C)-\delta\ge 2^{-n/4}-\delta`$. Thus under $D$ conditioned on $C$ each such sign has expectation bounded in magnitude by $`2^{-3n/4+O(p)}`$.

Here the error is small enough to enforce exact limited independence by adding a little mass. Let $P$ be the conditional law of the form bits, $`\mu`$ the uniform law on the entire bit cube and $`b_J=\mathbb E_P\chi_J`$ for the indicated nonempty sign products. With $`\tau=\sum_{1\le |J|\le r}|b_J|`$ the law

```math
\frac{P+(\tau-\sum_{1\le |J|\le r} b_J\chi_J)\mu}{1+\tau}
```

is nonnegative and has all those means zero by orthogonality. It is $r$-wise independent by expanding assignment indicators, and differs from $P$ in total variation by at most $`\tau`$. The bound is $`o(1)`$ uniformly because there are at most $`(r+1)n^{5r}`$ products. The auxiliary law need not be supported on consistent tuples of forms.

On this cube take the disjunction of the local truth tables, expanding each into at most $`2^s`$ conjunctions of literals. On consistent points this agrees with the original event. [Bazzi's theorem](https://doi.org/10.1137/070691954) in [Razborov's formulation, Theorem 1](https://people.cs.uchicago.edu/~razborov/files/bazzi.pdf#page=2) bounds the error against uniform for an $`m'`$-term DNF on $r$-wise independent bits by $`(m')^{O(1)}\exp(-\Omega(\sqrt r))`$. Apply it to the corrected law and to the bits under $`Q_C`$, comparing both to the same full cube. Since $`\log_2 m'\le 3p+s=o(\sqrt r)`$ both errors vanish. This is why we can allow arbitrary dependence on the selected $s$ bits. We compare the two laws only on the chosen extension.

There are at most $`2^{n/4}`$ cells. Their mass discrepancies sum in absolute value to at most $`2^{n/4}\delta`$. Thus unconditional event discrepancy is $`o(1)`$, and [the fixed-law average](union.md#overlap-estimate) proves the claim. This is a structural application of the cited DNF theorem. There is no claim that an input head computes these coordinates.

In the [slope example](ranks.md#pairwise-independence-does-not-suffice-for-the-moment-estimate) all the field bits themselves give a common independent family, with each branch depending on $`6p+6`$ bits. The uncorrected count fails the moment test there.

## A converse control

The following branches meet the rank test directly. They **cannot** satisfy the common description above, even locally on any affine cell of codimension at most $`n/4`$. This shows why the choice of a common family needs proof. We test representation of the specified branches, leaving open possible rewritings of the union with different branches.

Start with $n$ independent bit forms $`e_1,\ldots,e_n`$. In their span choose $`2n`$ further forms $`v_j`$ so every nonzero functional on that span takes value one on more than $`2n/16`$ of them. Such a list exists. For independent uniform choices and one functional, the number $Z$ of ones has the binomial distribution with $`2n`$ fair trials. By Markov applied to $`16^{-Z}`$,

```math
\Pr[Z\le 2n/16]\le
\left(16^{1/16}\frac{17}{32}\right)^{2n}\lt 2^{-n}.
```

Take the union bound over the nonzero functionals. Form a list containing the $`e_i`$ and every nonzero prefix sum for each $`v_j`$ expressed in increasing order of the $`e_i`$. Its length is at most $`n+2n^2`$. A zero target can be regarded as the empty sum.

For each list entry $u$ take $`n/4+1`$ branches. Each requires $`u=0`$ and $`3p`$ private independent bits zero. Use disjoint fresh bits for every branch, independent also of the initial $`e_i`$. The total number of branches is at most $`(n+2n^2)(n/4+1)\le n^3`$, and the [dimension margin](union.md#setting) allows all the bits. All the branches are distinct. A new branch always adds at least $`3p`$ equations beyond any prefix of other branches because of its private bits. Thus $`b(I)\le |I|+1`$ in [the rank test](ranks.md#how-ranks-enter), enough for the cubic conclusion.

Fix any cell of codimension at most $`n/4`$ and restrict the linear parts to its directions. For each $u$ with nonzero restricted part, some branch attached to it remains nonempty. Indeed an inconsistent branch gives a linear combination of its equations constant one on the cell. This combination has a nonzero private component since $u$ is nonconstant. Combinations from different copies would be linearly independent and lie in the annihilator of the cell directions, of dimension at most $`n/4`$. This rules out inconsistency of all its copies.

If a nonempty restricted affine branch is determined by at most $s$ of the common forms, its direction contains their common kernel. Every defining equation, in particular the restricted part of $u$, lies in their span by linear duality. Hence every list entry has a representation as a sum of at most $s$ of the forms. Use the empty sum for restricted zero. Record each representation as a binary vector of weight at most $s$ indexed by the common forms. It is unique among such vectors since $`2s\le r`$ eventually. All prefix additions must hold as **vector** additions since a violation would give a nonempty dependence of length at most $`3s\le r`$.

Extend the recorded vectors for the $`e_i`$ linearly to a map on their original span. Its rank is at least $`3n/4`$, since composing it with evaluation of the common forms gives the restriction map on that span. By the prefix identities it takes each $`v_j`$ to a vector of weight at most $s$. Yet at least $`3n/4`$ coordinate functionals of the map are nonzero. Each such row takes value one more than $`2n/16`$ times across the targets, so their total weight exceeds $`(3n/4)(2n/16)`$. This contradicts the upper bound $`2ns`$ for large $n$.

This control uses no conjectured circuit lower bound. Requiring a sparse description in locally independent bits and controlling joint rank increments are different hypotheses.
