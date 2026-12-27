# What the joint physical signals cost

Keep the [exact problem and balanced branch theorem](branches.md). Let $C$ be a **fixed vector of actual wires** of width $D$ in one DAG. For every covered typical block $p$, a list from $C$ gives a message satisfying (1). More generally allow a fixed function of $C$, the exterior weight vector and that block's two affine observations to give its message. The function receives no other data. It is enough to require this on tables with all blocks balanced. The two affine forms can differ by block. Coverage can be selected after seeing the DAG. Let $c$ be the number of covered blocks and $`u=N-Bc`$ the number of other rows. The atypical prefixes cost at most $`2N\exp(-h/8)=o(N)`$ rows by the fair-coin tail bound. We allow $`o(N)`$ further uncovered rows.

Let $S$ count ordinary gates in the union of the ancestors of the wires in $C$. Every physical gate is counted once. Arbitrary binary gates, free constants and arbitrary depth suffice for the outer lower bound. Allow also $q$ arbitrary one-bit oracle gates of any arity in those ancestors. No gates are required to expose the affine observations, compute a count, or realize a decoder separately.

## One fixing on an arbitrary capped set

Take $`t=\lfloor n^2/32\rfloor`$. Let $I$ consist of any $P$ positions in covered blocks with $`a_p=|I\cap p|\le t`$ in each block. Use the [single fixing of CHARGE](../mag-charge-weight/balanced.md#fixing-the-other-rows-once) at `7b2cbf9854271d1232fcd9d66137f87698d3d3b1`. In block $p$ match the free positions to distinct off-face positions carrying the opposite literal value. There are enough since $`a_p\le B/2`$. Fix the partners to a word of weight $`a_p-\lfloor a_p/2\rfloor`$ and the rest outside $I$ to the literal, including all uncovered blocks. Denote the fixing by $v$.

Allow every free word of weight $`\lfloor a_p/2\rfloor`$ independently per block. The pairs originally contained $`a_p`$ ones in the literal and still contain that many. Thus every block is balanced and differs from the literal in at most $`2a_p\le T`$ places. All full tables in this product count, including rejected ones.

Given $C$ and the **actual** affine observations for all covered blocks but one, the messages and [branch separation (2)](branches.md) identify the local words in those blocks. All weights are known. Now the last exterior is known, so its actual observations and message can be obtained as well. This saves one pair. More precisely, an affine response of effective rank $`r_p`$ in (3) has only $`2^{r_p}`$ possibilities and we can omit a block of maximum rank. For $`c\ge1`$ put $`J=\sum_p r_p-\max_p r_p\le 2(c-1)`$ over covered blocks. Then

```math
 \begin{aligned}
 |C(\{0,1\}^I,v)| &\ge 2^{-J}\prod_{p}\binom{a_p}{\lfloor a_p/2\rfloor}\\[0pt]
 &\ge 2^{P-Lc_*-J},\qquad
 c_*=\max_{0\le a\le t}\left(a-\log_2\binom a{\lfloor a/2\rfloor}\right)
 \le\log_2(t+1).
 \end{aligned}
 \qquad (8)
```

This argument uses separation at every attainable affine value even when two inputs giving the same $C$ have different exteriors. The auxiliary data only bound the multiplicity. No private copies of a gate have been counted.

## The ordinary gate step

Use [CHARGE's capped cut (6)–(8)](../mag-charge-weight/cost.md#extracting-one-cut) at `a41a6cc458a42897779bd5652ada834bae574ec4`. This is a separate candidate input adapting [Zhang v1, proof of Theorem 4.6, p. 12](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=12) via the [eligible-source proof](../mag-charge-semantic/cost.md#one-batch-on-a-specified-set-of-eligible-inputs) at `6a77fd1c472b5dbd5d38664a2181e9cd90818d19`. For $`\ell\ge2`$ integral, put $`R=9\ell\le t`$ and $`K=1+q+J+\lfloor Lc_*\rfloor`$. The claimed conclusion is

```math
 S\gt 3(N-u)-4D-1-\frac{nN}{\ell-1}
              -\frac{3BR(K-1)}{t-R+1}.
 \qquad (9)
```

Indeed if (9) failed, keep the uncovered rows ineligible and cut the $q$ oracle gates into formal sources. The cited topology argument gives $K$ disjoint batches, losing at least one vertex per batch, together forming a capped set $I$ as above. The union of cuts has size at most $`P-K`$ in the same binary topology. These vertices and the true $q$ answers determine $C$ for every fixing outside $I$, including when answers are nested. The image for each fixing is at most $`2^{P-K+q}\lt 2^{P-Lc_*-J}`$, contradicting (8) on its one fixing. The cut precedes the fixing.

Take $`A=\log_2(t+1)+(q+J)/L`$ and $`\ell=1+\lceil\sqrt{nt/A}\rceil`$. For $`q=o(Ln)`$, we have $`A=o(n)`$, $`R=o(t)`$, $`K-1\le LA`$. Thus

```math
 S\ge 3(N-u)-4D-O\!\left(N\sqrt{\frac{nA}{t}}\right).
 \qquad (10)
```

In particular for ordinary circuits the error term is $`O(N\sqrt{\log n/n})`$. For $`D,u=o(N)`$ the price is at least $`(3-o(1))N`$ even with the stated small number of oracle answers. The [rank extension](branches.md#extension-in-the-rank) also works with $`\max_p r_p=o(n/\log n)`$, using each rank in $J$.

The ordinary step is the incoming-pin bound $`2S'+D`$ for a pruned binary graph of $`S'`$ ordinary gates with designated sinks in the cited proof. A high-arity gate at unit price destroys that estimate. Cutting out one-bit answers works only while the loss $q$ is affordable. The balanced separation proof itself does not depend on the fan-in of the message circuit.

## How sharp is the information loss?

For a prescribed face, even the saving of one pair in (8) is relevant. Fix $c$ typical blocks covering $`N-o(N)`$ rows. In each choose $`a=4\lfloor t/4\rfloor`$ free positions with half of each literal value. Put the literal on all other positions for the balanced product. Take $`H=\binom a{a/2}`$. We construct sufficient messages of total width $`o(N)`$ whose joint image on that product has logarithm

```math
 c\log_2 H-2(c-1)+o(1).
 \qquad (11)
```

This refines the count-and-rank construction of [CHARGE, (10)](../mag-charge-weight/limits.md#a-prescribed-face-can-lose-a-logarithmic-number-of-bits-per-block). The free positions are prescribed before constructing the messages. No small gate count is claimed.

Give each free string $f$ a two-bit linear value $`b(f)`$, using each of the four possible columns $`a/4`$ times. Let $`Z=\sum_p b(f_p)`$ over $`\mathbb F_2`$ and $W$ be the full table weight. Each block's two exterior affine forms are the sum excluding that block. Its message contains the following fields.

* The shared $W$ and $Z$.
* An index for the pattern on the rest of this block among projections of $Y$, with one failure index.
* The rank of $`f_p`$ among strings of its own weight and its own two-bit value, starting at zero. Within the class of the literal put the literal string first.

All fields use local data, exterior weights and the two permitted bits. The total width is $`O(L(n+\log_2(|Y|+1)+a))=o(N)`$ even counting the shared fields repeatedly. At fixed exterior, a failure implies rejection. Otherwise the projection index recovers the local bits outside the free positions, $W$ gives the free weight and $Z$ gives the local two-bit value. The rank then determines the whole block. This proves (1) on all inputs.

For each nonzero $`\theta\in\mathbb F_2^2`$, the character $`(-1)^{\theta\cdot b(f)}`$ uses half the free coordinates. Its sum on strings of weight $j$ is the coefficient of $`x^j`$ in $`(1-x)^{a/2}(1+x)^{a/2}=(1-x^2)^{a/2}`$, of absolute value at most $`2^{a/2}`$. Expanding the indicator of a two-bit value as a sum of the four characters divided by four bounds every class size at weight $j$ by $`(H+3\cdot2^{a/2})/4`$. At the middle weight all four classes are nonempty by the corresponding lower bound. On the balanced product $W$ and all the projection indices are fixed. The image has size at most

```math
 4\left(\frac{H+3\cdot 2^{a/2}}{4}\right)^c
 \le 2^{-2(c-1)} H^c\left(1+3(a+1)2^{-a/2}\right)^c .
```

Since $`c\le 2^n`$ and $`a=\Theta(n^2)`$, the final factor tends to one. Together with (8) on the product itself this gives (11). For every other fixing and the whole free cube, a further factor $`ca+1`$ covers the possible totals $W$. This tests the layer and two-bit losses on a prescribed face only. It does not rule out extracting a better face from a particular topology.

**The vector can fail to decide.** On the balanced product take rank zero in each block and keep the literal's $Z$. There are $`4^{c-1}\gt |Y|`$ such tables eventually, one the accepted literal. Their messages coincide. Thus even an exact sufficient message for every fixed exterior does not imply joint decision by the vector.
