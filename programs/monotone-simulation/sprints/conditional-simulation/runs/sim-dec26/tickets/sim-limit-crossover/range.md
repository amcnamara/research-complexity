# Switching the suffix without paying for every earlier prefix

At the middle of an adaptive computation the earlier answers can determine **which** tests face a random restriction. Even when the circuit family at every node is fixed in advance, we cannot just apply a fixed-node estimate conditional on reaching that node. Here the earlier answers are monotone in lexicographic order. A short interval of possible answers permits a correction to the switching code.

## Experiment

Take a pool of $`L=\Theta(N)`$ bits. A draw has $`q=O(\log N)`$ ordered binary tests, padded with constant answers if necessary. With the earlier answers frozen at any bit string, the next test is a positive function of the pool bits with a positive depth-two description. The tests are the inputs of NOT gates, so freeze the earlier NOT outputs to the complements of the recorded answers. Fix the draw and all nonpool bits independently of the density $p$. Assume for now a fixed polynomial bound on total description size. Binary costs, truncation of a mean bound and the application to unrestricted continuations are in [the transfer](marked.md).

Use a uniform density on $`I=[5/32,7/32]`$, and a product input $X$ of that bias. Write

```math
\ell=\log_2 N,\quad
a=\min\{q,\lfloor\log_2\ell\rfloor\},\quad
M=2^a-1,\quad r=q-a .
```

Let $`P(X)`$ be the integer in $`[0,M]`$ encoded by the first $a$ answers in most-significant-bit order. If $`x\le y`$, the first different answer is computed at the same node and must go from zero to one. Hence $`P(x)\le P(y)`$ even though the separate answer bits need not be increasing.

Use the [two-stage product mask](../sim-limit-advantage/bias.md#switching-the-tests) at `28671e5f1665534ec0cc6654c357d9a27845a4c8`. Each bit is live after stage one independently with probability $`1/4096`$. Of these, retain each independently with probability $`1/(4096w)`$ in stage two, where $w$ is a sufficiently large fixed multiple of $`\lceil\ell\rceil`$. Fixed bits are revealed from $X$. Call the final restriction $`\rho`$. The total retention is

```math
\theta=\frac{1}{4096^2 w}=\Theta(1/\ell).
```

With failure probability $`O(N^{-6})`$ all the bottom gates after the first stage have decision trees of depth at most $w$. Indeed they are width-one DNFs or CNFs, so [the single-test case of (14)](../sim-limit-adaptive/influence.md#switching-along-the-path) gives at most $`8\cdot32^{-w}`$ per gate. A union bound suffices. Expand these trees into paths of the appropriate polarity, making every test a DNF or CNF of width at most $w$. Use these fixed representations throughout the second stage. On first-stage failure still sample the second mask and use the procedure reading all live positions if a suffix has to be evaluated.

## Spread of the prefix

Let $`\rho^-,\rho^+`$ fill the final live bits with zeros or ones. Define

```math
\mathcal T_\rho=[P(\rho^-),P(\rho^+)]\cap\mathbb Z,\qquad
D_\rho=P(\rho^+)-P(\rho^-).
```

This includes every attainable prefix and may include unattained indices. The mean spread obeys

```math
\mathbb E D_\rho\le
\frac{\theta M}{|I|(1-\theta)}=O(1). \qquad (1)
```

For $`F(p)=\mathbb E_p P(X)`$ the two endpoint means at fixed bias are $`F((1-\theta)p+\theta)`$ and $`F((1-\theta)p)`$. Indeed each mask is independent of all the initial bits. Integrate their difference and substitute $`u=(1-\theta)p`$. The integral over the translated interval minus that over the original interval is at most $`\theta M`$ since $`0\le F\le M`$. This proves (1) **before conditioning on any success or answer**. There is no requirement that (1) hold at every fixed $p$.

## A switching code with a signed offset

For each $`t\in\mathcal T_\rho`$ start a fresh canonical query procedure at that prefix, after the two stages. The suffix has $r$ tests. Carry learned bits from one suffix test to the next. For a CNF evaluate the complementary DNF and reverse the answer. Stop each DNF on any satisfied term or if no term is possible. Otherwise query all as yet unset positions of the first possible term, in a fixed order, then repeat. The procedure reads even the rest of a block that has already been falsified. Each path computes the whole suffix for that fixed prefix. Let $`H_t`$ denote the maximum path length in live queries and $`H=\max_{t\in\mathcal T_\rho} H_t`$. With $`r=0`$ take all lengths zero. Otherwise

```math
\mathbb E H=O(r). \qquad (2)
```

To prove this, fix a successful first stage and $p$. For every positive integer $j$ and integer $`B\ge0`$ we claim

```math
\Pr(H\ge j,\ D_\rho\le B\mid p,\text{first stage})
\le (2B+1)4^r\sum_{k=j}^{j+w-1}32^{-k}. \qquad (3)
```

Choose a witnessing $t$ and a path by fixed tie breaking. Stop at the end of the first block reaching $j$ queries. Make the usual [adaptive encoding](../sim-limit-adaptive/influence.md#switching-along-the-path) at `dc9018452b80c90e65647525126fa18dd97fe2f2` for the $k$ distinct queried bits. Its image $`\rho'`$ fixes just those live positions to satisfy the literals at their first query. **It is a refinement of the source restriction** regardless of the answers on the path. Attach the signed offset

```math
t-P((\rho')^-).
```

Both integers in this difference lie in $`\mathcal T_\rho`$ by monotonicity. There are at most $`2B+1`$ possible offsets. From the image and offset the decoder knows $t$ without knowing $`\rho`$, the interval or any earlier path. It evaluates the prefix at the lower completion of the image, then adds the offset. The branch $t$ need not be consistent with that completion.

For completeness, the remaining record consists of at most $r$ suffix answers padded to length $r$, block counts in unary with a stop per test padded to $`r+k`$ bits, and the queried positions in their terms with a block-end flag and the path answer at each. This gives at most $`4^r(8w)^k`$ records for fixed $k$. At each block the first fully satisfied term is the intended one. Earlier terms were falsified by old fixed bits or already restored path values. Every position of the intended term was fixed or has just been made satisfying. Restore the recorded path answers before the next block. Finally unset all recorded positions. This recovers the original restriction for fixed offset, image and record, including when earlier tests used overlapping terms.

Each new fixed bit has mass relative to a live bit at least $`1/(16\eta)`$ where $`\eta=1/(4096w)`$ is the second retention, since both bit probabilities are at least $`1/8`$. For every record and offset the images of distinct sources are distinct. Summing image probabilities proves (3) by $`128\eta w=1/32`$. This argument conditions on a first stage fixed in advance of the second mask. It never conditions the second-stage product measure on the selected prefix.

Take $`B=2^j`$. Average (3), use (1) and Markov for the removed spreads, and set aside first-stage failure. The result is

```math
\Pr(H\ge j)\le O(N^{-6})+O(2^{-j})+O(4^r16^{-j}).
```

Sum the trivial bound for $`j\le r`$, then the displayed bound through $`j=L`$. The failure term costs $`O(LN^{-6})`$. This proves (2). We will also need a high-probability bound at **fixed** $`p\in[1/8,1/4]`$. In (3) use $`B=M`$ and take $`j=C\ell`$ rounded up with $C$ sufficiently large. This gives $`\Pr_p(H\gt C\ell)=O(N^{-6})`$ including failure, uniformly in that larger density interval. Only (2) needs the averaging of the spread.

## Why record the offset?

Use the two-bit prefix $`(x_1,x_2)`$, followed by the frozen guards $`1,x_1,x_2,0`$ in that order of prefixes. These four guards come from the single positive expression

```math
(z_1\land z_2)\lor(z_1\land x_1)\lor(z_2\land x_2),
\qquad z_i=1-x_i
```

using the earlier NOT outputs. At restriction $`(*,1)`$ take prefix $01$ and path bit zero. At $`(1,*)`$ take $10$ and path bit zero. Both images are $`(1,1)`$ and both within-prefix records describe querying the first literal of a singleton with answer zero. The offsets $`-2,-1`$ distinguish them. Omitting this information when reusing that code would lose injectivity.

[Range.lean](Range.lean) checks the monotone prefix step, offset range, global injection from a within-prefix decoder and a discrete version of the translated integral. Four printed axiom sets are within propext, Classical.choice and Quot.sound at trust zero with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. [ranges.py](ranges.py) imports the [parent decoder](../sim-limit-adaptive/switching.py). It verifies the collision and 8,800 recoveries with 5,904 nonzero offsets, omits 66 large-spread restriction and threshold pairs and checks 24 integrated identities by exact fractions. The general encoding argument, product law, tail sums and circuit description estimates remain hand proofs.
