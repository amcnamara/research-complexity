# Integer mass stays exponential up to a degree factor of five thirds

**Yes for growing additive slack.** One family has a short binary integer proof and a small rational proof on the same clauses at degree $3b$. Every integer replacement of degree below $5b$ has exponential mass in the number of stages. At degree $5b$ there is an explicit polynomial-mass integer proof. Thus the factor $5/3$ is an endpoint for this family. This is a candidate for the `binary` obligation, with no claim about simulation allowing arbitrary polynomial degree overhead.

## Parameters and costs

Take $t$ stages and block length $`b\ge 1`$, put $`B=2^b`$, and use $`b=\lceil\log_2 t\rceil`$ for the asymptotic statement with $`t\ge 2`$. The CNF has $(19t+3)b$ Boolean variables and $`\Theta(tB^3)`$ clauses, each of width exactly $3b$. All variables below are in this CNF in every comparison. Work pointwise on all assignments with twin literals. Charge the width of each violation **including** its extra fixed bits. Allow all consistent weakenings, either sign, any repetitions, and any alternative support. Count mass as the sum of absolute coefficients, and charge binary coefficients by their individual signed bit lengths. All targets are exactly one.

| Proof | Degree budget | Guarantee for the violation terms |
|---|---|---|
| Integer, supplied in binary | $3b$ | $`O(tB^3)`$ terms, maximum magnitude $`O(2^t)`$ and $`O(t^2B^3)`$ coefficient bits |
| Rational | $3b$ | Denominators dividing three, mass $`\Theta(tB^3)`$ |
| Any integer proof | $3b+s$, $`0\le s\lt 2b`$ | $`3\cdot 2^s`$ times mass at least $`B(2^t-2^{2b-1+s})`$ |
| Explicit signed unit list | $5b$ | $`O(tB^5)`$ copies |

In particular the lower bound at $5b-1$ is $`\Omega(2^t/B)`$ for the stated logarithmic choice, compared to polynomial binary input length and polynomial rational mass. At fixed $b=1$ this gives 3-CNFs with exponential integer mass through degree four and linear mass at degree five. Finite parameters for which the displayed lower bound is nonpositive give no such estimate.

## The row equations

Reuse the incidence pattern of [ge-unary](../ge-unary/degree.md) at `687def1de032af7963a4922f810d037e20fb9f50`. The $m=3t$ rows have index sets $`S_i`$ given, in order for $`0\le k\lt t`$, by

```math
\{a_k,c_k\},\qquad \{b_k,c_k\},\qquad \{a_k,b_k,a_{k+1}\}.
```

There are $3t+1$ indices $j$. Put $`I_j=\{i:j\in S_i\}`$. Each index has one to three occurrences. Each row contains at least one index with **two** occurrences, namely $`c_k`$ in the first two rows and $`b_k`$ in the third. Weights $w$ giving row sums one satisfy

```math
w_{b_k}=w_{a_k},\qquad w_{c_k}=1-w_{a_k},\qquad
w_{a_{k+1}}=1-2w_{a_k},\qquad
3w_{a_t}-1=(-2)^t(3w_{a_0}-1).
```

The integer choice $`w_{a_0}=2`$ needs $O(t)$ bits per weight. The rational choice $`w_{a_0}=1/3`$ stays bounded by $2/3$. The aim is to make **every** low-degree replacement project to these equations with only powers of two as denominators.

## Clause construction

Each sign is the parity sign of its own disjoint block of $b$ bits, taking values in $`\{-1,1\}`$. An indicated pattern on $d$ signs denotes the disjoint list of all $`(B/2)^d`$ raw assignments realizing it on those blocks. Include one clause falsified by each such raw assignment whenever the pattern is designated below. Its violation is an ordinary conjunction of $db$ literals. All initial patterns have $d=3$. A free pad sign means to list both values, so a cube on two signs gets all $B$ completions on its pad block. Repeated clauses may be merged.

Use a reference sign $M$. For any node with sign $p$, write its hidden Boolean value as $`P=[p\ne M]`$. For four signed entries let $`U_i`$ be the indicator that the three entries **other than** entry $i$ agree. It is the sum of two opposite triple patterns. Negating an entry just exchanges its sign labels. In each use of $U$ include all four such pairs of patterns as clause violations.

1. For two children $P,Q$ and parent $R$ with signs $p,q,r$, use $(M,-p,-q,r)$. Their exact addition error is
```math
P+Q-R=-U_1+U_2+U_3+U_4.
```
2. For each $j$ give the exposed bit $`X_j=[A_j\ne B_j]`$ two fresh signs and a private pad block. Include $`X_j`$ itself as a padded violation. For a hidden bit $`Z_j`$ with sign $c$, use $`(A_j,B_j,-M,-c)`$. The copy error is
```math
X_j-Z_j=U_1+U_2-U_3-U_4.
```

For the first identity the left side is $M$ times half the sum of its four signed entries. In a two-against-two split all terms vanish. At a three-against-one split only the indicator omitting the minority fires, and at unanimity all four fire. The second identity follows in the same cases by comparing the products of the first pair and last pair. Importantly, when the signed entries balance two against two, **every individual violation** is zero.

Use $m$ hidden leaves $`Y_i`$ and a binary addition tree on all leaves with root $`R_*`$. Include the padded violation $`1-R_*`$ with its own fresh pad. For each $j$ use a separate binary addition tree on the same leaves indexed by $`I_j`$, with output $`Z_j`$. A one-leaf output is that leaf. Every internal node gets a fresh sign. No dynamic addition rule is used. These trees specify only the triples just described. Use left-associated sums for definiteness.

There are $3t$ leaves, $3t-1$ internal nodes of the first tree and $`\sum_j(|I_j|-1)=4t-1`$ further internal nodes. With $M$, two exposed signs and one pad per $j$, and the root pad this gives $19t+3$ blocks. Each addition or copy contributes $`B^3`$ listed clauses. Each exposed bit and the root test contribute $`B^3/2`$ each. Before removing duplicates the count is $`(23t/2)B^3`$, and the exposed clauses alone give the matching order.

## Two base proofs

Sum the addition errors in the all-leaf tree to obtain $`\sum_i Y_i-R_*`$. Put $`K=(1-R_*)-(\sum_iY_i-R_*)`$. For the tree of $j$, let $`T_j`$ denote the sum of its addition errors, equal to $`\sum_{i\in I_j}Y_i-Z_j`$. For either choice of row weights above, the following is a signed sum of bare violations.

```math
K+\sum_j w_j\left[X_j-(X_j-Z_j)+T_j\right]
=1-\sum_iY_i+\sum_iY_i\sum_{j\in S_i}w_j=1.
```

This proves unsatisfiability and both upper bounds on the very same CNF. Each copy or addition error contributes a constant number of sign patterns. Their expansions have the stated coefficient bounds even on merging, since the sum of all $`|w_j|`$ is $`O(2^t)`$ for the binary proof. Its mass is $`\Theta(B^3 2^t)`$ since the exposed clauses of $`a_t`$ each carry its final weight. The rational proof has mass $`O(tB^3)`$ and $`O(tB^3)`$ coefficient bits after reduction, since every nonzero multiple of $1/3$ costs at most a constant times its magnitude in bits.

## Projection against every allowed replacement

Fix one raw word $u$ of length $b$ and use it in **all pad blocks**. For each row $i$ impose $`Y_i=1`$ and all other leaves zero. Give every hidden node its true subtree sum, which is zero or one. Draw $M$ uniformly and set each hidden node sign accordingly. For inactive $`j\notin S_i`$ set $`A_j=B_j=M`$. For active $`j\in S_i`$ use an independent uniform sign $`A_j`$ and $`B_j=-A_j`$. Having fixed signs, sample all nonpad words independently and uniformly in their parity classes.

* All addition tuples balance. In a copy tuple an inactive pair gives $(M,M,-M,-M)$ and an active pair gives two opposite pairs. The root violation is zero. Thus every nonexposed clause and every refinement of it vanishes on every row distribution.
* A particular exposed clause of $j$ has zero probability unless $`j\in S_i`$ and its pad word is $u$. Otherwise its probability is $`2/B^2`$. Indeed the word of the first sign is uniform and the second is uniform of opposite parity.
* Condition on such an active clause. Its two sign words disclose an orientation independent of $M$ and of the other active orientations. **Every remaining nonpad sign is individually uniform.** Several can be perfectly correlated. In a uniform parity class a prescribed pattern on $`q\lt b`$ bits has probability $`2^{-q}`$ because there are $`2^{b-q-1}`$ completions for each sign. With fewer than $2b$ new bits at most one further nonpad block is completely specified. Conditional on all signs the partial blocks contribute independent factors that do not depend on the signs. The one possible full block is marginally uniform as a raw word. Thus any consistent extra pattern with $r$ new nonpad bits and any number of matching pad bits, within the budget, has conditional probability $`2^{-r}`$. Conflicting pad bits give zero.

These cases include additions on unrelated variables, on other exposed bits, on the reference, and on all hidden or pad blocks. Remove repetitions and discard contradictory products first. A surviving refinement contains its whole source. Charge a term with several possible sources to just one. If it can be charged to an inactive clause, it has zero row value.

Fix $`s\lt 2b`$ extra literals and set $`D=2^{2b-1+s}`$. For each $j$ sum the signed integer weights of all refinements of its exposed clauses with pad $u$ and no other pad conflict, multiplying each weight by $`2^{s-r}`$. Call this integer $`N_j`$. The expected contribution on row $i$ is $`N_j/D`$ if active, zero otherwise. Averaging the pointwise identity yields

```math
\sum_{j\in S_i} N_j=D,\qquad
3N_{a_t}-D=(-2)^t(3N_{a_0}-D).
```

Because $D$ is a power of two, $`3N_{a_0}-D`$ is a nonzero integer. Let $`L_u`$ count the absolute mass charged to exposed clauses with pad $u$. Then

```math
2^t\le 3|N_{a_t}|+D\le 3\cdot2^s L_u+D.
```

Sum over the $B$ choices of $u$. Each exposed term has exactly one source pad word, so $`\sum_u L_u`$ is bounded by the proof mass. This proves the stated lower bound. The argument uses integrality after projection, with no real dual separation. In fact even without a degree bound, summing the absolute expectation bounds over all $3t$ rows and $B$ pad words forces mass at least $`tB^3/2`$ for real proofs. Each exposed refinement has probability at most $`2/B^2`$ on at most three rows for just one pad word. This also certifies the order of the rational upper bound.

## First inexpensive integer escape

Choose for each row $i$ an incident $j$ with $`|I_j|=2`$. The corresponding addition has $`Y_i`$ as a direct child of $`Z_j`$. Use

```math
Y_i=Y_i X_j+Y_i(1-Z_j)-Y_i(X_j-Z_j).
```

The middle term is already a pair of bare triple patterns. For a first child with sign $p$ and parent sign $c$ it is unanimity on $(M,-p,c)$, and for a second child use its analogous triple. The other two terms are exposed or copy violations refined by the two signs of $`Y_i`$. List the two orientations realizing $`Y_i=1`$, drop conflicts, and use any shared sign only once. At most five blocks occur. Sum over $i$ and add $K$ to obtain one using $`O(tB^5)`$ signed copies. This includes the actual extra literals, with no division. In the projection a fully read pair consisting of the reference and a leaf sign can now identify the selected row. For example, refine an exposed clause of $`c_0`$ by a fixed pair of opposite-sign words for $M$ and the first leaf. Its mean is positive on the first row and zero on the second although $`c_0`$ occurs on both. This shows precisely where the identical conditional means fail.

This is the first degree admitting polynomial mass for the logarithmic choice of $b$. We do not assert the optimal mass at that degree. The same construction and lower bound imply a restriction even at larger degrees. If each nonzero exposed refinement completely specifies **at most one** additional nonpad block, its probability formula still holds. In that case the denominator exponent must use the actual maximum number of extra nonpad bits. In particular at degree $5b$ an inexpensive proof must use terms fixing two entire additional nonpad blocks.

## Costs, checks and boundaries

Clause generation, tree traversals, the integer recurrence and expansion are deterministic. Generate each required parity word by choosing its first $b-1$ bits and computing the last. Each printed term needs $`O(b\log(2+tb))`$ bits for indexed literals and its source, in addition to coefficient bits. For $`b=O(\log t)`$ this gives polynomial time in $t$ to construct the input and both base proofs and the unary escape at degree $5b$. Generation takes polynomial time in the respective printed list bounds for general $t,b$. The large binary coefficients require $O(t)$ bits each, without repeated addition proportional to their magnitudes.

In the formal twin ring, remove barred factors from the expanded violation list one at a time using the complement axiom, with at most $`2^d-1`$ signed side terms per original weight at degree $d$ and no degree increase. The remaining multilinear equality is formal by uniqueness. This costs at most a factor $`2^d`$ in unmerged mass or coefficient bits, still polynomial here. The lower bound applies to the violation portion because Boolean side terms vanish on all row assignments.

[Slack.lean](Slack.lean) checks `addition`, `copy` and `escape` for all sign values without axioms. `UnarySlack.perPad` checks the integer inequality for arbitrary stages given the scaled row equations and last-coordinate cap, with `propext`, `Classical.choice` and `Quot.sound`. The marginal calculation, clause construction, assembly and sizes are hand proofs. Run in this directory with the pinned Lean 4.19.0 sibling environment.

```sh
python3 -B check.py
file="$PWD/Slack.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```

[check.py](check.py) enumerates every bare clause and one-bit refinement with its source for $b=1$ and $t=1,2$, checking 3,510 and 14,014 conditional-mean cases across the row distributions. It checks all proper marginal patterns of two parity blocks with either relative sign for $`b\le 5`$. It verifies the full assembled identities by exact multilinear expansion in sign variables at the listed samples through $t=64$, counting raw parity copies symbolically. Two reversed tree signs in an early test draft failed expansion and were corrected. At $t=64,b=6$ the rational mass is 111,673,344, the degree-29 integer lower bound rounded up is 192,153,584,101,097,472 and the degree-30 escape costs 78,580,154,368 after merging. The tests do not enumerate all raw clauses at this scale.

## Comparison and provenance

* The comparator is [Göös et al., v3, §2.5 question 3 and Appendix A Theorem 16](https://arxiv.org/pdf/2205.02168v3). The window here rules out small unary replacements under every fixed degree factor strictly below $5/3$. The cheap endpoint prevents inferring failure of their unrestricted simulation from this family.
* [ge-unary](../ge-unary/degree.md) supplies the row pattern and odd denominator, with one extra literal sufficient for escape. [ge-synth](../ge-synth/modular.md) at `ed26680a21ba3e934504adf667f4a8c3116521d6` supplies a comparison with averaging over small marginals. Its forced initial condition makes even real mass large. Here a free initial value permits a small rational identity. A direct block-parity substitution in the old degree-three proof would give a $3b$ to $4b$ window by using uniform parities on the missing block. The two-sign encoding and the three-sign unanimity identities delay escape to $5b$.
* [Braulov, Filmus and Smal, v1, December 22, 2026, Definition 2.4 and Lemma 2.5](https://arxiv.org/pdf/2612.37676v1#page=7) give the two-bit XOR substitution and the forward weighted expansion. Their Theorem 4.1 cites an unrestricted separation by Cavalar, Göös, Riazanov, Sofronova and Sokolov as personal communication. No part of the argument relies on that report. The degree window and the two-sign construction are independent deductions with priority unresolved.
* Searches covered the shared program and historical indices, semantic retrieval with fallback on stale local vectors, the academic snapshot (CS citations through the 2026-11-10 S2AG release, arXiv metadata updated through 2026-12-23), and primary web versions. Terms included XOR lifting, parity substitution, unary Nullstellensatz, Signed and Weighted Hitting, and coefficient lower bounds. The previous search checked references and citations under the FOCS, JACM and arXiv identifiers. The newest preprint has incomplete citation coverage. A public proof of the reported edge was not located.
