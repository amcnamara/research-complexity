# Checking the exact chain under a fractional rectangle budget

**Verdict.** Confirmed for the isolated statement of `sb-check-weight`. A single deterministic chain has fixed lengths

```math
p=a+bk,\qquad q=a+38bk\le a+76b\sqrt w,\qquad k=\lceil\sqrt w\rceil.
```

The maps satisfy $`D(B(A(x),y),z)=f(x,y,z)`$ on every legal triple. The supplier sends $`A(x)`$ in $p$ bits. The observer includes that entire message in its $q$ bits, so the reader uses only those bits and $z$. The argument below fits the second message in $`a+15bk`$ bits before padding. This slack is a check on the stated budget. The verdict covers no lower bound, priority claim or change to the communication model.

I read the [proof](../sb-weight/proof.md), the rest of the [parent ticket](../sb-weight/result.md) and its [result record](../../results/sb-weight.json) with `git show` at `ffc59b865a02e3e4ae3c8f6e8fe86808e992e9b0`. All seven digests matched the pin.

**Independence.** This session had reviewed the opening, public coins, fractional lower example and noisy allocation. It had seen the sprint, program records and earlier searches. The freeze records this exposure. Before opening the parent proof I recorded a test by conflicts, public probes, grouped labels, weight loss and a proposed random label per block. The split idea overlaps the parent. My proposed sampling step had a gap. After reading the proof I replaced it with the integer levels and discrete table entries below. The separate tree count uses ordered legal pairs.

## Contract and adverse test

The finite sets $`X,Y,Z`$ are nonempty, and the nonempty legal domain is exactly $`P(x,z)\land Q(y,z)`$. On that domain the required bit satisfies

```math
f(x,y,z)=D_1(\alpha(x),y,z)=D_2(\beta(x,y),z).
```

All maps are public and deterministic, local computation is free, and the fixed binary lengths are integers $`a\ge0`$ and $`b\ge1`$ for $`\alpha`$ and $`\beta`$. Let $`K=2^b`$ and identify the second separate labels with $`[K]`$. A complete rectangle lies inside $P$. Its nonnegative real weight counts toward every pair in it. Each pair must receive at least one. A minimum total $w$ exists by restricting this finite closed optimization to total weight at most the cost of the singleton cover. Nonemptiness implies $`w\ge1`$.

Work inside one fibre $`\alpha(x)=c`$. If the first message groups a nonempty set $F$ of suppliers, put $`C=\{z:\exists x\in F,\ P(x,z)\}`$. Join two observer inputs if some $`z\in C`$ is allowed by both and $`D_1(c,y,z)`$ differs between them. A fixed cell must use a proper coloring of this graph. Conversely, each color gives one partial answer table on $C$, since all its requirements agree pointwise. Different cells may safely use separate palettes if the report pays for the cell identifier.

A color need only define a consistent table. Requiring a single cheap label that explains a whole block of questions is stronger. For example, number four labels from zero. Two questions can admit respectively $`\{0,2\}`$ and $`\{1,2\}`$. Each has an answer among the first two labels. Only label $2$ works on both. This invalidates the inference from cheap answers per question to a cheap common label. The common label can be used selectively when cheap labels disagree.

## First message

### Count ordered pairs

Let $`n(F)`$ be the maximum length of a sequence $`(x_i,z_i)`$ with $`x_i\in F`$, $`P(x_i,z_i)`$ and $`\neg P(x_i,z_j)`$ whenever $`i\lt j`$. Repetitions of either coordinate are impossible. Each rectangle contains at most one of these pairs, so summing coverage gives $`n(F)\le w`$.

Order representatives in $F$ by repeatedly choosing one that admits a previously missed question until all of $C$ is reached. Assign each question to its first representative. The resulting nonempty blocks $`C_1,\ldots,C_m`$ have $`m\le n(F)\le k^2`$ by taking one question per block. Empty $C$ is terminal with a constant answer.

For a public test input $y$ and nonempty set $S$ of labels, mark every $`z\in C`$ allowed by $`Q(y,z)`$ at which **all** labels of $S$ disagree with $`D_1(c,y,z)`$. Let $`d(S)`$ count blocks with at least one marked question. The child $`G=\{x\in F:\beta(x,y)\in S\}`$ misses every marked question by the two separate decoding identities. Consequently

```math
n(G)+d(S)\le n(F).
```

Start with a longest sequence in $G$, then append a marked question and its representative from each touched block in block order. The cross conditions hold because every row of $G$ misses each appended question. This proves the decrement without updating any fractional weights.

### Choose the probes

At a node use a public probe $y$ and partition $`\mathcal S`$ of the label alphabet into at least two parts only when

```math
\sum_{S\in\mathcal S}2^{-b d(S)/k}\le1.
```

Discard empty children and rebuild the blocks in each child. Every part has positive loss since all other terms are positive. The height strictly decreases and the child potentials sum to at most the parent potential $`2^{b n(F)/k}`$. Every leaf contributes at least one. Therefore there are at most $`2^{bw/k}\le2^{bk}`$ leaves per fibre. The first map sends $c$ and a padded leaf number. The probe is fixed at the node when defining the maps. Traversing the tree only needs $x$.

For the independent construction perform just these two tests, using public tie breaking over all probes. Write $`d_l=d(\{l\})`$.

1. Split into singletons if every $`d_l\ge k`$. The sum is at most $`K2^{-b}=1`$.
2. Otherwise, for integers $`2\le h\le k`$ put $`H_h=\{l:d_l\le hk\}`$. Split into $`H_h`$ and all outside singletons if $`d(H_h)\ge k2^{2-h}`$. The group is nonempty. It cannot be the full alphabet, since the representative's label works throughout its block. With $`u=2^{2-h}\in(0,1]`$, convexity gives $`2^{-u}\le1-u/2`$. The sum is at most

```math
2^{-u}+K2^{-bh}\le 1-2^{1-h}+2^{-b(h-1)}\le1.
```

Stop when neither test is possible for any probe. The resulting inequalities hold for the actual observer input at the leaf.

## Second message

At the leaf use the actual $y$. Call a question required if $`Q(y,z)`$ holds. For every block some label works for all its required questions, namely $`\beta(x_j,y)`$ for its representative. This relies on the same $c$ and on $Q$ staying unchanged when the supplier changes. Put

```math
t_l=\max(1,\lceil d_l/k\rceil),\qquad H_h=\{l:t_l\le h\}\quad(1\le h\le k).
```

These levels lie in $`[k]`$ because $`m\le k^2`$. The first label at level one exists by the singleton test. Use it as the default. It fails somewhere in at most $k$ blocks.

**Large alphabet, $`K\ge k`$.** Send the default label and $k$ slots, each giving a block number and a working label. Use index zero to pad. This requires at most

```math
b+k\big(b+\lceil\log_2(m+1)\rceil\big)\le b+k(3b+1)\le5bk
```

bits after the header because $`m\le2^{2b}`$. This includes $`k=1`$.

**Small alphabet, $`K\lt k`$.** Send all $K$ levels using $`K\lceil\log_2 k\rceil\le3bk`$ bits after the header. Indeed $`\lceil\log_2 k\rceil\le b+\lceil k/K\rceil`$ since $`2^{\lceil k/K\rceil}\ge k/K`$. The levels determine the default and every $`H_h`$.

Consider a random vector of records, one per block, independent between blocks. A record is inactive with probability $`1-1/K`$. Otherwise draw a level $`R\in[k]`$ with $`\Pr(R\ge h)=2^{1-h}`$ and an independent uniform backup label. The level can be generated by tossing fair coins until the first head or the cap. These draws will be fixed in advance.

* An inactive record gives the default answer.
* For an active record, if all labels in $`H_R`$ give the same bit at $z$, return it. Otherwise use the backup label's bit. The reader can do this without $y$ or a test of $Q$.

### One record per block, shared by its questions

Partition blocks into $`\mathcal G`$, where the default works on every required question, and $`\mathcal B`$, where it fails. Thus $`|\mathcal B|\le k`$. A sufficient condition for success on each block uses only one of the following two records of requirements.

**Default correct.** Let $`g_j`$ be the largest level through which all labels work on every required question in block $j$, or zero if none. Require inactivity or $`R\le g_j`$. Failure of this sufficient event has probability $`\Delta_j\le 1/K\le 1/2`$. By a union bound over failing labels,

```math
\sum_{j\in\mathcal G}\Delta_j
\le \frac1K\sum_l d_l\,2^{1-t_l}
\le \frac{k}{K}\sum_l t_l\,2^{1-t_l}\le k.
```

The last step follows from $`t\le2^{t-1}`$ for positive integers. The same chord bound used in the split gives $`1-\Delta_j\ge2^{-2\Delta_j}`$. Thus all default-correct blocks succeed together with probability at least $`2^{-2k}`$.

**Default incorrect.** Fix a working backup for block $j$. Let $`h_j`$ be the least positive level such that **each** required question in this block has **some** correct label in $`H_{h_j}`$. The label may depend on the question. Require activation, $`R\ge h_j`$ and the chosen backup. Every unanimous answer is now correct, and the backup handles every disagreement. The probability is $`2^{1-h_j}/K^2`$.

For $`2\le h\le k`$, a block with $`h_j\gt h`$ has a single required question missed by all of $`H_h`$. The group test therefore gives

```math
\begin{aligned}
\sum_{j\in\mathcal B}(h_j-1)
&\le |\mathcal B|+\sum_{h=2}^k \#\{j\in\mathcal B:h_j\gt h\}\\[0pt]
&\le k+\sum_{h=2}^k d(H_h)\le k+k\sum_{h=2}^\infty 2^{2-h}=3k .
\end{aligned}
```

All sufficient events together have probability at least $`2^{-2k-2bk-3k}\ge2^{-7bk}`$.

### Fix one list for every input

The events just specified describe a certificate. Each block requires either a safe level in $`\{0,\ldots,k\}`$ or a positive level and a backup label. For fixed dimensions their number is at most

```math
(k+1+kK)^m\le(2kK)^m\le2^{(1+k+b)m}\le 2^{2^{4bk}}.
```

Indeed $`1+k+b\le2^{k+b}`$ and $`m\le k^2\le2^{2k}`$ with $`3k+b\le4bk`$. Consider only certificates realized by some observer input. The record distribution is common to all of them. With $`N=2^{11bk}`$ independent record vectors the probability of missing any realized certificate is at most

```math
2^{2^{4bk}}\exp(-N2^{-7bk})=(2/\exp(1))^{2^{4bk}}\lt1 .
```

Fix a successful public list at the leaf. The observer knows the leaf and $y$, so it can select the first suitable index using $`11bk`$ bits. No coins are used on an actual input.

**Total.** In either format the observer repeats the $`a+bk`$ bits of the first message. Even in the small alphabet case the total is at most $`a+bk+3bk+11bk=a+15bk`$. Pad to $`a+38bk`$. Since $`k\le2\sqrt w`$, this meets the final bound. Given just the report and $z$, the reader finds the correct fibre, leaf and block and applies the public rule. Empty cells, unavailable indices and unused codewords can be completed arbitrarily off the promise.

## Audit of the pinned proof

The parent uses the same first-available representatives and a broader split test. I checked the following potential failure points in its argument.

* **Deleted weight.** For one marked question from each touched block, the indices covering those representative–question pairs are disjoint. Every such index is lost to the child by completeness. Different questions within a touched block may remain. Zero weights and multiple incidences cause no extra charge. A child retains all coverage for its own legal pairs.
* **Normalized label masses.** Write $`u_l=2^{-bd_l/k}`$, $`U=\sum_l u_l`$ and $`\pi_l=u_l/U`$. At a leaf $`1\lt U\le K`$ by the singleton partition. Thus $`\sum_l\pi_l d_l=(k/b)(\mathcal H(\pi)-\log_2 U)\le k`$, where entropy is in bits. For the minimum correct mass $`r_j`$ over required questions of a block, the error mass $`1-r_j`$ is bounded by the mass of labels failing somewhere in the block. An empty requirement has $`r_j=1`$.
* **Tail.** At $`s=2^{-2b-h}`$ for $`h\ge1`$, the labels with mass greater than $s$ form a nonempty group. Every block with $`r_j\le s`$ has a question excluding the group. If it is the whole alphabet no such block exists. Otherwise the complementary singleton terms sum to at most $`K^2s=2^{-h}`$. Failure of the grouped split gives the parent's bound $`(4k/b)2^{-h}`$ on the number of these blocks.
* **One threshold per block.** When $`1-r_j\le1/4`$, a threshold above $`1-r_j`$ forces all required bits at once. Otherwise a threshold below $`r_j`$ rules out a wrong forced bit everywhere. A working fallback label then suffices. This second event has probability at least $`r_j/K`$. At most $`4k`$ blocks use this estimate. The total negative log probability in bits is bounded by $`6k+4k(3b+1)+4k/b\le26bk`$ as claimed. No independence between questions was assumed.
* **Profile counting and bit lengths.** For a fixed leaf and count vector a question's block and binary decoder column determine the table response. A working label ensures consistency on required questions of the same type. Thus the ternary profile count is at most $`3^{m2^K}`$. The [formal list calculation](Tables.lean) gives the $`31bk`$ index bits from this count and the success bound when $`K\lt k`$. The count vector itself fits $`6bk`$ bits since $`K\lceil\log_2(m+1)\rceil\le2K\log_2 k+2K\le 2Kb+2k+2K`$ using $`\log_2(k/K)\le k/K`$. Adding the repeated header gives $`a+38bk`$. The other format uses the padded exception list checked above.

## Verification and replay

The [exact audit](audit.py) checks all 31 nonempty cells on five single-site suppliers and 243 partial binary words. Complete assignments on a cell give a clique and filling unspecified entries with zero gives the matching coloring. The ordered-pair calculation passes 714,984 checks over all four-by-three relations, supplier orders and deleted question subsets, including empty supports. Additional examples check two different cheap answers within a block, a required level of four and a split into one group and two singleton labels.

For the full chain, take disjoint copies of point versus $t$-subset incidence on $n$ points. Duplicating rows and columns leaves the fractional optimum unchanged by restriction and extension. Before duplication each copy has weight

```math
\frac{t\binom{n}{t}}{\max_{1\le r\le t} r\binom{n-r}{t-r}}.
```

The denominator is the largest rectangle area. Uniform weight on all maximizing $r$-set rectangles attains the area bound by equal coverage. The case $`t=n-1`$ is the off-diagonal relation. For seven points the fractional weight is $`7/2`$. Four integral rectangles cannot suffice because the seven left membership patterns must be incomparable and four positions allow at most six incomparable patterns by counting maximal chains. Each pattern lies on at least one sixth of the chains, and each chain contains at most one pattern.

The seven instances include $`w=1,28/5,9,28`$, $`a=0,1`$ and $`b=1,2,3`$. Across 1,299,808 legal triples, the packed second message and the question alone recover both separate answers. The finite examples store one successful record per distinct choice made by the test. The general list size follows from the covering argument above.

**Formal scope.** Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, all nine dependency revisions matched. At trust level zero, all printed axiom sets were contained in `propext`, `Classical.choice` and `Quot.sound`.

* [Order](Order.lean) checks the root weight bound, ordered concatenation, the leaf count for any tree obeying the debit and split conditions, and the header size.
* [Levels](Levels.lean) checks both decoding implications, the tail step from the failed split and outside mass bound, and the certificate probability estimate from the individual event bounds. Its random level starts at zero, one less than in this note.
* [Tables](Tables.lean) proves simultaneous list existence by summing over finite lists of independent draws. Both the parent's ternary profile calculation and the discrete certificate calculation are specialized there.
* The parent's [Charge](../sb-weight/Charge.lean) and [Leaf](../sb-weight/Leaf.lean) replayed successfully. The pinned [Python checks](../sb-weight/check.py) reproduced the 20,244 deletion cases, 17 and 5,429 terminal profiles, rare examples and 10,752 legal triples at each tested label length.

The construction of ordered witnesses and the actual tree, specialization of the split tests, derivation of the event probabilities, links between formal statements, packing and final composition are hand proofs. There is no end-to-end Lean verification.

From the repository root with the pinned sibling libraries built, run

```sh
set -eo pipefail
tickets=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets
pin=ffc59b865a02e3e4ae3c8f6e8fe86808e992e9b0
parent=$tickets/sb-weight
review=$tickets/sb-check-weight
export LEAN_PATH="$(find ../math/.lake/packages -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
toolchain="$(cat lean/lean-toolchain)"
git show "$pin:$parent/check.py" | python3 -B -
python3 -B "$review/audit.py"
for f in Charge.lean Leaf.lean; do
    git show "$pin:$parent/$f" |
        "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -j 2 -DwarningAsError=true --stdin
done
for f in Order.lean Levels.lean Tables.lean; do
    "$HOME/.elan/bin/lean" +"$toolchain" --trust=0 -j 2 -DwarningAsError=true "$review/$f"
done
```

## Antecedents and decision

* [Watts, Theorem 2.2](https://www2.math.ethz.ch/EMIS/journals/EJC/Volume_13/PDF/v13i1r74.pdf#page=5) bounds the isolation number by fractional biclique cover weight. [Hajiabolhassan and Moazami, v2, Theorem 1](https://arxiv.org/pdf/1008.3691v2#page=3) relates cover-free families to integer covers of disjoint-set incidence. The communication argument also needs the child-specific loss forced by the answer rules.
* The ordered size used here is visible rank of the support matrix, up to reversing both orders. See [Alrabiah and Guruswami, Definition 8 and Lemma 10](https://drops.dagstuhl.de/storage/00lipics/lipics-vol207-approx-random2021/LIPIcs.APPROX-RANDOM.2021.57/LIPIcs.APPROX-RANDOM.2021.57.pdf#page=8). A triangular square with nonzero diagonal has a unique nonzero permutation. The lemma gives the converse after permutation. Only the elementary sequence property is needed here.
* [Koulgi and coauthors, introduction](https://scl.ece.ucsb.edu/sites/default/files/publications/d03_3_0.pdf#page=1) discuss the graph formulation for zero-error side information. [Sefidgaran and Tchamkerten, v2, Definition 5 and Theorem 3](https://arxiv.org/pdf/1312.3631v2#page=12) characterize rates under the tree Markov condition. On a path this asks for endpoint independence conditional on the middle source. Factored legality at the last input permits, for example, equal nonconstant endpoints with constant middle input. The present guarantee uses one exact execution with fixed lengths.

On 27 December 2026 UTC I searched the program, historical, public and academic indexes for fractional biclique covers, triangular submatrices, zero-error cascades and characteristic graph coloring. I checked primary statements and citation records, including the preprint and publication identifiers for the incidence, visible rank and tree papers. The local academic snapshot used S2AG CS of 10 November 2026 with citing years from 2020, arXiv 316 updated through 25 December and July Crossref links. Historical and DOI vectors were stale. The visible rank conference DOI had no local match and several records lacked references. Preprint locators above refer to those versions. Priority remains open.

**Handback on the cover obligation.** Accept the pinned universal upper bound for the promised order and free public maps. The first dependency to recheck under a changed domain is whether the representative's second label answers every required question in its block. The proof gives no bound on the computational or storage cost of the public maps.
