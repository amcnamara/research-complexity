# What cheap redesigns must compute on the marked exterior

For the exact edge labels used in [single-pair reduction (11)](https://github.com/amcnamara/research-complexity/blob/853d4be6a49018576e1a5166b0de816763069373/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-exterior/cost.md), the alternative between two positive restrictions can be quantified by counting **how many** restrictions work. Then one concrete seed shows why preserving even a few types of answers on this construction is too stringent. The [subsequent review of that reduction](https://github.com/amcnamara/research-complexity/blob/f790b3669636793439510e1fcb79a71b67c9a7f4/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-one-pair/review.md) confirmed the equivalence only. The following counts and example are new candidate deductions here.

## Many exact positive restrictions

Use the bank with edge reports as in [the proof of (23)](reports.md#the-bank-and-the-marked-exterior). Write $n$ for the raw width of the seed $h$, and $m$ for the number of graph vertices. Take the degree-four two-path graphs with at least $`m/20`$ crossings in every balanced cut. The full graph has carving width at least $`m/20`$. Define two statistics for **any** redesign.

* $`\alpha`$ is the fraction of orientations at which $`A'`$ errs somewhere on $h$ with $`t=M=1`$. Here $M$ is the AND of all bank inputs.
* $q$ counts unordered conflicting port pairs on which $`D'`$ computes **all** of $`h(a)`$. Use $`t=1`$, zero seed data, just those two ports on, and arbitrary bank $a$. Include pairs at one vertex.

If $`m/20-4q\gt 4`$, then

```math
\alpha\,2^{m/20-4q-n}\le B'w'. \qquad (26)
```

Indeed remove all edges for which a counted pair gives two disagreeing reports. There are at most $`4q`$ removed edges, since one pair at a single vertex can disagree on several incident edges. Every remaining disagreement pair has a false positive at some bank word and forces high guard with the bank full. The remaining graph has carving width at least $`m/20-4q`$ by the same balanced cuts. Apply (20) on this common graph.

For $`n=o(m)`$, $`\log_2(1+B'w')=o(m)`$, either $`q\gt m/160`$ or $`\alpha\le 2^{-m/40+o(m)}`$. In particular either linearly many distinct pairs give the **whole** seed from the high cofactor, or almost every orientation gives the whole seed from the low cofactor. In the former case even linearly many pairs with disjoint vertex locations can be used, since the conflict partners of ports at any fixed vertex lie there or at one of four neighbors, each with at most sixteen ports. Each successful restriction uses the same redesigned circuit. There is no size sum over the restrictions.

In the marked-exterior construction the original input parameter is $`N=B+w+1`$, $`n=O(N^2)`$ and $`m=\Theta(N^4)`$ with new source parameter $`N_*=\Theta(m)`$. The two small-cost premises of (26) hold for any family meeting the proposed stability bound on these instances. The recovery of $f$ from $h$ then uses the positive work in [(10) of that construction](https://github.com/amcnamara/research-complexity/blob/853d4be6a49018576e1a5166b0de816763069373/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-exterior/proof.md#restoring-the-child-columns). Finding one good restriction by an efficient procedure is not required for a nonuniform bound.

## Two fixed words suffice to obstruct preservation

Take as the original function $f$ the [tagged seed with a genuine exterior](exterior.md), using its specified syntax and the table choice with one miss. Use $k$ for the list threshold. Write $Z$ for the original data, including the two lists $X,Y$, the main tag $b$ and its probe alternatives. In the normalization write $`Z_1,Z_2`$ for the two copies, and $`E_{\rm mark}`$ for the marked exterior function, distinct from the original positive repair term.

With the main tag alone, the compiler before normalization has the following simple behavior.

1. The main product $`L_X L_Y`$ occurs through its AND with $b$ and the frozen NOT factor. Use columns along the main path and rows at the single-proof attachments. The branch containing a positive guard copy is private and always rejected. All enabled main proofs pass through the single failed query. Disabling that formal bit leaves no contribution from the main path. Probe products cannot contribute with their tags off. Thus $`C_0`$ there is just the original zero cofactor.
2. A proof using the formal bit has only the tag $b$ outside it, besides constants. Conversely the main path gives such a proof, since the main column is nonempty, the ORs inherit it and the two attachments each have one proof. Hence $`E_{\rm mark}(\{b\})=1`$. Sharing of a threshold with probes introduces no further path above the failed **product**.

For the new seed $h$ take $`Z_1`$ to consist of the two exact $k$-sets and no tags, set $`Z_2=\{b\}`$, both flags high, and all new probe inputs off. Write $`a^+`$ for one such word with distinct sets both containing the star and $`a^-`$ for one with the same star-containing set on both lists. They exist for all $`k\ge2`$. On both, the two thresholds and marked exterior hold, the original zero cofactor is zero, and $`C_0=0`$. The positive repair branch of (9) of the normalization vanishes. The high cofactor is one and the low cofactor zero. The actual guard on these supports reduces to the original test at the sole main tag. Thus

```math
h(a^+)=1,\qquad h(a^-)=0,\qquad |a^-|=2k+3. \qquad (27)
```

The $3$ counts the tag and the two flags. Lift this seed with the two selectors. By (12), the old low cofactor misses $`a^+`$ on **every** orientation with full bank, and the old high cofactor overaccepts $`a^-`$ as bank input on **every** conflict pair with zero data.

Let $`\alpha_+`$ measure only the orientations still missing that one positive point. Let $`q_-`$ count the pairs now answering that one negative point correctly, regardless of their other answers. The proof of (26) applies with the common marker set $`T=a^-`$, so if $`m/20-4q_-\gt 4`$,

```math
\alpha_+\,2^{m/20-4q_--(2k+3)}\le B'w'. \qquad (28)
```

This inequality uses no general lower bound on positive size. For example, keeping even an inverse-polynomial fraction of these low errors and correcting at most $`m/160`$ of these high errors costs exponentially many rectangles at polynomial size. It holds with arbitrary changes to other cofactor values, the positive producer and the guard.

## A cheap redesign of the same example

There is an explicit positive circuit for the original $f$. On the main tag alone use

```math
[|X|\ge k]\,[|Y|\ge k]\,(X_\star\lor Y_\star)\,[|X\cup Y|\ge k+1]. \qquad (29)
```

Necessity follows by taking two distinct choices. For sufficiency choose a star-containing set on a side offering the star. If the other list offers only that set, the union test gives the first list an extra position. Exchange a nonstar for that position, possible since $`k\ge2`$. Otherwise choose a different set on the other side.

AND (29) with the main tag, include each probe tag with its indicated bit and threshold, and OR in $`D_0`$ with the condition that at least two tags hold. All terms imply $`D_0`$, so this is exact on words with any number of tags. Direct binary thresholds suffice in $`O(k^3)`$ gates. Use this positive answer in the normalization identity $`h=P_*\lor M_{\rm norm} f(Z_1\lor Z_2)`$, where $`P_*`$ detects a new probe and $`M_{\rm norm}`$ requires the two flags, the data thresholds and the marked exterior. This costs $`O(N^4)`$ including the positive work of that construction. Substitution in (11) gives a positive circuit of size $`O(m)`$ with one rectangle per nonempty matrix. The separation from (28) concerns the specified error tests. It is fully compatible with cheap unrestricted redesign and with the local lower bound (10) on the earlier test method.

[marked.py](marked.py) compares the positive formula, the enabled good pairs and the two normalized cofactors on the whole main slice, with $`Z_2=\{b\}`$ and no other tags. It also checks the multiplicity of a disagreement pair in the complete four-vertex graph. This checks the specialized identities, leaving the compilation and normalization steps to the proof.

| $k$ | List words | True | Low misses | High errors |
|---|---:|---:|---:|---:|
| 2 | 256 | 102 | 36 | 19 |
| 3 | 4,096 | 1,498 | 590 | 266 |
| 4 | 65,536 | 22,438 | 9,100 | 4,131 |
