# A smaller exponent when labels of low frequency have short traces

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · centered upper bounds.** Work on the [actual mixtures and fixed centered addition](radial.md#domain-and-premises), using only the same V4 premise on the supplied zero-function comparisons. Keep $k=3r$, the zero word and every actual deficit. Each bound uses one dictionary at one positive dilation of $L$. No joint table is supplied.

## Two restrictions

Let $`1\le q\le b\le k`$. Put $`N(q,b)=\binom{k}{q}/\binom{b}{q}`$. The first restriction is on columns, the second on rows.

* On **every row**, keep mode $01$ words on at most $q$ labels, and every other mode. The joint width is at most

```math
                        N(q,b)\,k^{O(\sqrt b)}.                       \qquad (62)
```

* Fix integers $`4\le J_0\le k`$, $`0\le s\le k`$ and put $`q=\min(k,4J_0)`$. Keep all laws such that every positive mask has at most $s$ labels with singleton frequency $`p_i\lt1/J_0`$. Use **every column**. The joint and freely shifted radial widths on this union, including its segments from uniform, are at most

```math
                        N(q,b)\,k^{O(s+\sqrt b)}.                     \qquad (63)
```

For $`q=O(\sqrt k)`$ take $`b=\lceil k/\log^2 k\rceil`$ for sufficiently large $k$. Then $`N(q,b)\le(2k/b)^q`$ by the product formula. The bounds are $`\exp(O(\sqrt k\log\log k))`$ when $`s=O(\sqrt k/\log k)`$. This improves the [full exponent (58)](chain.md) on the indicated restrictions. For example (63) includes arbitrary mixtures with all positive singleton probabilities at least $`1/\lfloor\sqrt k\rfloor`$, irrespective of dependencies. The direct estimate [from averaging (26)](margins.md#an-average-with-nonnegative-terms) gives $`k^{O(J_0)}`$ for $s=0$. Take the better bound for each choice of parameters.

## A list of small sets and a modified charge

Use $`O(kN(q,b))`$ fixed $b$-sets $R$ containing between them every $q$-set and hence all smaller sets. Indeed a random $b$-set contains a given $q$-set with probability $`1/N(q,b)`$. Taking $`\lceil (k+1)N(q,b)\rceil`$ independent sets leaves expected uncovered count at most $`2^k\exp(-k-1)\lt1`$.

For one $R$, allow also a set $D_0$ of labels outside $R$. At a binary input to the [capped trace test (51)](cap.md#2-a-capped-trace-condition) let $D_0$ be fixed by that input. Require property 1 there for **all** mode $01$ words supported in $`R\cup D_0`$. For property 2 require acceptance when an admissible positive multiple of a law has at most $s$ hits of $D_0$ on each positive mask.

Put $`u=\lceil\sqrt b\rceil`$. In the [nested trace proof](../om-switch-outer/trace.md#4-nested-word-families) use only labels of $R$ as mandatory children or deletions. Keep $D_0$ optional throughout. At a node with mandatory set $U$ and remaining labels $D$ inside $R$, the [leaf inequalities (5)](../om-switch-outer/trace.md#2-a-certificate-for-one-family-of-words) use the whole optional set $`D\cup D_0`$ with size limit $`u+s`$ on its trace variables. All leaf arrays satisfy (51). Take depth $`\lceil7b/u\rceil`$. Following the first deleted label in a word, or using the final leaf if there is none, proves the stated property 1.

For property 2 keep the admissible multiple of the same law at every node. If a mask misses $U$, put $`m_A=|A\cap D|`$. Split its trace on $D$ into blocks of size at most $u$. Include its whole $D_0$ trace in just the first block, making a first block if needed. The blocks are disjoint and nonempty. Their number is at most

```math
                    1+\mathbf1_{\{m_A\gt u\}}\,m_A/u .
```

Give each block the mass of that mask. This meets every singleton demand and spends each pair at most once, as in the [split-block argument](../om-switch-outer/charges.md#extra-mass-pays-for-splitting-an-intersection). Thus a rejecting leaf implies
```math
       \sum_{A:A\cap U=\varnothing,\ m_A\gt u}w_A m_A
                         \gt u\sum_{A:|A\cap U|\ge3} w_A .            \qquad (64)
```
Here $w_A$ are law weights. This is exactly the [failed-path inequality](../om-switch-outer/charges.md#a-path-of-failed-children) on the $b$ positions of $R$. No hit in $D_0$ enters either count. At stability every remaining label in $D$ has a rejecting mandatory child if depth remains. Hence the [two counts](../om-switch-outer/charges.md#two-counts-on-the-same-path) apply with $b,u$ in place of $k,s$ and exclude a rejecting path of the indicated length. The proof there uses only incidences inside the counted positions. Their number on an individual mask can vary.

The bit and its alternative cost $`k^{O(s+u+\lceil b/u\rceil)}`$ inequalities. Indeed the leaf lists at most $`\sum_{j\le s+u}\binom{k}{j}`$ possible traces. Disable traces containing any excluded label and condition the corresponding demand inequalities on inclusion as in [the binary-input witnesses](../om-switch-outer/trace.md#3-why-the-bit-has-a-small-polyhedral-description-at-contact). These are linear systems at binary inputs, with the same finite witness bounds after taking the alternatives. There are at most $b$ passes of at most $b$ children per level.

For (62) take $`D_0=\varnothing`$, $s=0$ and put the tests for **every** $R$ in the same cone. Within each set use its own copies of the adjacent bounds and remainders in [equations (54)–(57)](cap.md#3-adjacent-bounds-with-polynomially-many-bits). At a graph contact every required mode $01$ word lies inside some $R$, so its sign follows there. At a true row all the tests accept whenever (53) requires acceptance. The other modes need only nonnegative pairs. The [contact test](../om-dual-losers/contact.md#1-an-exact-contact-condition) applies with exactly the indicated column restriction at every vertex. This proves (62).

## A reading at the first live digit

For (63) write $P_i$ for the linear singleton reading, $M$ for total pair mass divided by $`\binom r2`$ and $`C_i=P_i-M/3`$. Then $`C_i(e)=0`$ and $`\|C_i\|_1\le8`$ by the incident-sum formula. On a chart with least pair $j$, the first scale $`a_1=\max_l w_l-w_j`$ is the same in each copy. Split the finite rows additionally by

```math
           \rho=\lfloor 256k a_1\rfloor/(256k).
```

The finiteness convention is legitimate since the condition of (63) is a finite union of closed law polytopes as in [the earlier cutoff argument](margins.md). Intersect with each closed cell and chart, take vertices and only then split the rows. No claim is made that $\rho$ is constant on the whole cell.

At any clean live first step of (50) use the binary flag

```math
       h_i=\mathbf1_{\{\widehat p_i\ge 3/(4J_0)\}},\qquad
       \widehat p_i=1/3+\rho\, C_i(E v_1)/q_1 .                       \qquad (65)
```

Here $E$ inserts the omitted zero. The flag uses only the represented first digits. After clearing denominators it tests an integral linear expression in bits against zero, including equality on the high side. Two conditional inequalities with the integer gap one and finite bounds force the flag even if originally allowed anywhere in the unit interval. Use a fixed default for invalid data. These flags are repeated at the local scale of each prefix by [the same rescaling as for (56)](cap.md#4-one-homogeneous-lift-across-scales). In particular the same set $`H=\{i:h_i=1\}`$ applies at every clean live prefix of a copy.

At a true vertex of this part with $`a_1\gt0`$ we have $`q_1 z_0=a_1v_1+R_1`$, $`\|R_1\|_\infty\le a_1/C`$ and $`\|z_0\|_\infty=a_1`$. Hence
```math
 \begin{aligned}
 |\widehat p_i-p_i|
   &\le 8\left(|\rho-a_1|+\rho/C\right)
    \le8/(256k)+8/C\lt1/(8J_0),\\[0pt]
 i\in H &\Longrightarrow p_i\ge 1/(2J_0),\qquad
 i\notin H \Longrightarrow p_i\lt 1/J_0 .
 \end{aligned}                                                       \qquad (66)
```

Use $`D_0=[k]\setminus(R\cup H)`$ for each member of the list. The second implication gives the required support restriction for the true witness $`Y=(P_i^{\rm prod}/a_i)w`$ in (53), where $`P_i^{\rm prod}`$ denotes the product of the first $i$ digit denominators. In particular this works even on a clean prefix of a copy that will fail later.

At the first step add, for each label,
```math
       P_i(y)\ \ge\ M(y)/(2J_0)-8(a_1-b_i)-K D_1^* ,                \qquad (67)
```
where $b_i$ is the first flag at scale $a_1$ and $`D_1^*`$ is the original comparison-error allowance. For true vertices with clean data and a high flag use (66). With a low flag use $`P_i(w)\ge1/3-8a_1`$. At a clean zero scale the uniform reading suffices and all local variables are zero. For positive allowance increase the common $K$ on the finite list just as for (56). Thus the additional conditions preserve feasibility. No later bit is multiplied by a variable of earlier scale.

## Soundness for every word

At any graph contact of this cone take a successful copy in the least-pair chart, unless all coordinates agree, in which case nonnegative pairs suffice. The flags of that copy determine one $H$. They need not describe the frequencies of a law at an arbitrary contact. Equation (67) alone implies $`P_i(y)\ge M(y)/(2J_0)`$ on $H$.

For each mode $01$ word $V$ meeting $H$ at most $q$ times choose a list member $R$ containing $`V\cap H`$. Then $`V\subseteq R\cup D_0`$. Apply property 1 above at every live prefix to this **same word and list member**. The strict-digit or terminal argument (57) gives its sign. Each word with more than $q$ such labels has singleton sum at least $`2M(y)`$ by (67) and nonnegativity of pair entries. Now use the [homogeneous deletion identity (36)](thresholds.md#one-dictionary-and-one-scale) by induction on word size. This proves every required sign simultaneously.

The original cone argument pays every actual losing deficit at one dilation after combining the polynomially many charts and parts. Interpolate the finite rows on each closed cell and apply [equations (2)–(3)](radial.md#equality-of-orders). The number of list members times the modified trace cost is (63). This proof permits arbitrary behavior of the flags away from graph contact. In particular it never takes the support of a difference of two lifted bodies for free.

## Checks and remaining case

[Restricted.lean](Restricted.lean) verifies the block count, excess implication in (64), digit estimate from a bounded residual, flags and deletion sign. The five declarations passed Lean 4.19.0 with trust zero and warnings as errors. Axiom reports use only `propext`, `Classical.choice` and `Quot.sound` or a subset. [restricted.py](restricted.py) checks 19,683 mandatory and optional patterns on nine positions with two outside positions. There were 2,017 excess costs and 2,511 splits with an outside label and multiple blocks. It also checks 2,214 singleton flags on fixed laws through $r=33$ at exact rational first digits. The digit fixtures do not evaluate the supplied comparison geometry. The cone transfer, coverage and charge interpretation are hand arguments.

These are extensions of [the previous depth transfer](chain.md) and [the small exceptional set argument](margins.md). Independent review and priority remain open. Neither estimate controls long words on arbitrary laws whose positive masks may include many labels of very low marginal probability. In (64) it is important that the extra block trace fit **on each missed mask**. A small sum of marginal probabilities alone does not imply this.
