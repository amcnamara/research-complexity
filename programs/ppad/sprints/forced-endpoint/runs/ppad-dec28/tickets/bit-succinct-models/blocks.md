# A sharp ceiling from the number of rows needed by gate operations

A gate rule may have a short specification and unrestricted VC dimension. The following additional condition gives a polynomial ceiling even for **all models obeying it at once**. The power of the polynomial is sharp, already for a single model if we maximize over labellings. The [companion construction](permute.md) gives a different consequence on the actual endpoint colours when the allowed number of rows grows.

## Closed groups

Keep the [printed domain, exact terminals, physical gates and directed cost](replay.md#domain-witness-and-price). Say a model is **closed on a group** $`B\subseteq D`$ when the restriction of each gate result to $B$ depends only on the restrictions of its operands to $B$. In particular it must be well-defined on these projected states. For every model and row $x$, require such a $B$ containing $x$ with $`|B|\le r`$. The group may depend on the row and model but must work for every gate and every input to that gate. A bound on the number of queries by a single invocation does not by itself give this closure.

Call a row immune in a model if no DAG generated from the given terminals ever produces a local violation there. Let $I$ be the **union** of the immune sets. For $`r\ge2`$ define

```math
d=\begin{cases}
2^{r-1} & \text{arbitrary approximate NOT},\\[0pt]
2^{r-2} & \text{exact NOT in every model}.
\end{cases}
```

Then

```math
C_I(f)\le H\le \min\{C_D(f), C_I(f)+9A_r(N+1)^d+4\},
\quad A_r=L(L+1)\big[3(L+d+2)^2\big]^L,\quad L=3\cdot 2^r. \qquad (9)
```

The lower bound follows because one immune model suffices to require a correct answer on that row. When $I$ is empty, as in every lower example below, take a free constant on the empty restriction. For $r=1$ a constant suffices in place of the whole polynomial overhead. Ten single gates on constants try both unary inputs and every ordered pair for AND and OR. They hit every nonimmune row in every pointwise model, since all terminals are exact. The argument also covers repeated inputs and circuits with no internal gates.

### Why a first violation needs few distinct input bits

Fix a model and a nonimmune row. Project to a closed group for it. With arbitrary approximate negation there are at most $`2^r`$ projected states including two constants. Take a smallest physical DAG witnessing a violation on the chosen row at its last gate. Every earlier gate is needed and is locally correct at that row. Its projected state is different from every state supplied by a terminal or earlier gate. Otherwise redirect its consumers to the earlier wire, preserving all subsequent projected states and the final violation by closure. The same redirection permits just one raw variable per distinct nonconstant terminal state, replacing constant terminal patterns by free constants.

Let $g$ be the number of gates including the last, and $a$ the number of distinct raw positions used after these identifications. Connectivity gives $`g\ge a-1`$. The projected states of the $a$ positions and the first $`g-1`$ gates are distinct and nonconstant. Thus

```math
2a-2\le a+g-1\le 2^r-2.
```

For exact NOT choose a witness minimizing the number of binary gates. Use signs on edges, identify complementary projected states and redirect with a sign if necessary. Exact negation cannot be the violating operation. There are at most $`2^{r-1}`$ complementary pairs, one of which contains the constants. Now $g$ counts only binary gates and $`2a-2\le2^{r-1}-1`$. Rounding down gives the second exponent. This argument needs no compatibility of the binary operations with complements, since each redirected operand has the very same projected value it had before. Restore at most two NOT gates per binary gate to realize signs with physical gates. In both cases $`a\le d`$ and at most $L$ physical gates suffice.

### One circuit covering every model

Take all subsets of at most $d$ raw positions and concatenate disjoint copies of all gate lists up to length $L$ on each subset and the constants. There are at most $`(N+1)^d`$ subsets and at most $`A_r`$ gate occurrences per subset. The argument above guarantees at least one violation on each nonimmune model-row pair. No operations from the tested models are built into the gate lists.

Apply [the two-cut construction](replay.md#the-two-cuts) to these generators, taking the alarm itself as the output. It costs at most nine gates per original gate including the originals. XOR this alarm with a separate circuit computing $f$ on $I$. The initial answer is correct on $I$. On each other row the alarm changes under each model, even with the two subcircuits interleaved. When it changes, the independent answer cannot change at that step. All four final XOR gates depend on both operands and are still unfrozen. If necessary use the last root change for the desired direction. This proves (9) and explains why neither the number of possible models nor the number of possible groups multiplies the price.

## A matching family with no immune rows

Here is a local rule that requires every one of $d$ distinct raw inputs to trigger a violation on a designated row. The [embedding and its cost](permute.md#padding-the-smaller-problem) supply disjoint groups on the full promise. We first give the rules on one such group. A projected Boolean column is an $r$-bit mask, with the target row as top bit and all other rows called auxiliary. Write $0$ and $F=2^r-1$ for the two constant masks.

Give each group distinct raw positions $`i_1,\ldots,i_d`$. On that group these have masks $`A_1,\ldots,A_d`$ respectively. **Every other raw position is constant throughout that group.** All binary rules are symmetric. The default result on a binary gate is the constant mask whose value is the ordinary operation on the two top bits. Use these exceptions.

**Arbitrary NOT.** Here $`d=2^{r-1}`$. Set $`A_1=d`$ and $`A_j=j-1`$ for $`2\le j\le d`$. Set $`B_j=d+j-1`$ for $`1\le j\lt d`$, so $`B_1=A_1`$. On OR of the unordered pair $`B_{j-1},A_j`$, for $`2\le j\le d`$, produce $`B_j`$ if $j\lt d$ and zero if $j=d$. Use the default on all other binary inputs. NOT produces the constant mask complementing the top bit. The intermediate top bits are correctly one, and the last step violates the target.

**Exact NOT.** Here $`d=2^{r-2}`$. Set $`A_1=2d-1`$, $`A_j=j-1`$ for $`2\le j\le d`$, $`B_1=A_1`$ and $`B_j=d+j-2`$ for $`2\le j\lt d`$. On AND of $`B_{j-1},A_j`$ for $`2\le j\le d`$ produce $`B_j`$ if $j\lt d$ and $F$ if $j=d$. If $d=1$ the sole exceptional input is AND of $`A_1,A_1`$, producing $F$. Negate masks exactly. The intermediate top bits are correctly zero. The final top bit should be zero and is one.

In either rule, the $r$ rows of the raw mask matrix are distinct. The first column distinguishes the target from every auxiliary. In the first rule the other columns include every lower singleton. In the second they include the lower singletons except possibly the highest one, which is distinguished from the others by their singletons. For $r=2$ there is just one auxiliary. Extend the model to all columns on $D$. On rows outside the groups, flip the ordinary binary result pointwise, with unary negation exact in the second rule or flipped in the first. This gives closed groups of size at most $r$.

**Every row is exposed.** Evaluating the indicated chain on raw positions reaches the violation at the target. Auxiliary rows are hit by applying AND with one to the first raw position in the first rule or OR with zero to it in the second. The result is constant across the group and wrong on each auxiliary. The same gate also hits every row outside the groups. For one fixed tuple shared by all groups these generators together use at most $`d+1`$ gates. No test of the promised answer occurs in the rules.

**What a violating physical gate must use.** The default gives only a constant mask. Each raw mask can originate only at the indicated raw input, and each longer intermediate mask can originate only at its designated pair. In the second rule all these masks have zero top bit and are distinct apart from the stated $`A_1=B_1`$. Their complements have top bit one, so allowing NOT can only transport a mask within its own pair. In the first rule NOT produces only constants. Following the two parents recursively from a violation at a target therefore shows that its cone has **exactly** the selected $d$ distinct raw positions. Constants and other raw positions cannot hide inside a productive step. This assertion is about the original physical gate even if the circuit uses arbitrary sharing.

### Sharpness for fixed group size

Use the [padding construction](permute.md#padding-the-smaller-problem) with a doubled vertex dimension. Set aside $d$ disjoint equal pools of $`\Theta_r(N)`$ dummy name positions each. For each choice of one position per pool form a tuple. There are $`q=\Theta_r(N^d)`$ distinct supports. Set the entire first pool to the top bit of $`A_1`$, the second to that of $`A_2`$, and so on. Print a tag for the tuple in separate dummy positions, costing $`O_r(\log N)`$ bits. Any unused dummy positions are fixed to zero. For each base word and each legal tag this gives one target. Its auxiliary rows differ only at the selected positions, where they realize the other rows of the mask matrix. Target groups are disjoint because the tag and base word never change inside one group. Invalid tags use the exterior rule. This is **one** model. For fixed $r$ its rule is uniform, computable at a row by polynomial work in $N$ and at most $r$ lookups per operand. In all asymptotic claims about this construction $r$ is held fixed.

A DAG of size less than $q$ misses an entire tuple of raw positions as a gate support. Every target with that tag has a clean trace. Fixing the tag and padding yields a circuit on the smaller input with no additional gates. Thus for any label function $g$ on the smaller promise repeated on all target copies, and arbitrary other labels, the directed cost is at least

```math
\min\{q,C_{D'}(g)\}. \qquad (10)
```

The smaller domain $`D'`$ contains the [printed parity subcube](shifts.md#printed-realizations) of dimension linear in $N$. Counting descriptions of polynomial-size circuits against all labellings on that cube gives labellings of cost greater than $q$. Hence the exponent of (9) is attained for arbitrary labellings in both conventions. These labellings are a test of a universal upper bound. The actual endpoint labels inherit (10) with $g$ the smaller forced bit. No superlinear lower bound for that bit is assumed or derived.

## Prior comparison and verification

The finite counting step has a close antecedent in [Dourado et al., Theoretical Computer Science 510 (2013), Theorem 2.3, equation (2)](https://doi.org/10.1016/j.tcs.2013.09.004). Their bound for finite binary interval convexities is half the ground-set size plus one half. Compare the [published statement](https://www.sciencedirect.com/science/article/pii/S0304397513006749) with the nonconstant projected states plus a final error symbol here. The proof above works directly with a minimal gate list, including constant, unary and signed operations. No priority is claimed for the abstract count. The proposed deductions concern simultaneous generated errors, the exponent for physical input positions, and its realization with prescribed raw columns. Semantic and academic searches included finite-algebra generation, subpower membership and Carathéodory numbers. The extra DOI search returned five incoming S2AG matches and no indexed references or arXiv title match under the [same coverage limits](replay.md#comparison-and-checks). The publisher's indexed statement was accessible, direct full-text retrieval was intermittent, and related results may be missing.

With `here` from [the replay instructions](replay.md#comparison-and-checks), run `python3 -B "$here/blocks.py"`. [The finite check](blocks.py) verifies all 87,360 ordered binary transition cases for both rules through $r=7$, all NOTs, the distinct raw patterns, the auxiliary violation and the local prerequisites for tracing the selected positions. The general closure bound and its fixed-size lower construction are hand proofs. See [the companion checks](permute.md#checks) for the formal padding and order argument.
