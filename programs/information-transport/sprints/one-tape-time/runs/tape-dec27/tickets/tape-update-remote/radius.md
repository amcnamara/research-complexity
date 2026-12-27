# How much free storage changes the answer

Here $`m=2^d`$, $`n=2d`$, $`H=2R+1`$, and $E$ counts distinct exterior sites changed, as in the [address theorem](remote.md) at `c7be5ac27b8fdf15b9d1036902391a9e5dc59975`. Keep the cap of $`2^{d^2}`$ work moves. Both lower bounds below allow unlimited independent fair coins during the query. They sharpen the **scale of the free center**.

| Initial preparation | Forced linear exterior changes on typical arrays | Sufficient center for zero exterior changes on every array |
|---|---|---|
| Any common distribution | $`H=o(m)`$ | $`H=\Theta(m)`$ |
| One fixed preparation | $`H=o(dm)`$ | $`H=\Theta(dm)`$ |

In the left column of bounds the precise conclusion is acceptance and $`E\gt\lfloor\beta_M d\rfloor`$ with probability at least $`1/3-o(1)`$ on all but a vanishing fraction of positive addresses. This holds for each fixed table and all its valid preparations outside a vanishing set of arrays. In the right column the sufficient constants may depend on the fixed alphabet chosen. There is no implication that every fixed table can use that space.

## Counting with a fixed preparation

Take $`\beta_M`$ from the [capped count](remote.md#counting-profiles-with-a-move-bound). The logarithm to base two of the family size is at most

```math
P=\left\lceil H\log_2 G+2^{d/2}\right\rceil
```

for large $d$. Each single preparation's vector of probabilities of accepting with $`E\le\lfloor\beta_M d\rfloor`$ is within $`1/n`$ everywhere of a member of this fixed family. For $`H=o(dm)`$ one has $`P=o(dm)`$. Declare a pair when the approximate probability exceeds $`1/3+1/n`$. For a valid preparation all declarations are correct and cover every positive whose acceptance within budget exceeds $`1/3+2/n`$. Take $`r=\lceil 2P/d+\sqrt m\rceil=o(m)`$. As a consistent set declaring $r$ or more addresses fixes at least $`dr`$ bits, the array exception is at most $`2^{P-dr}\le2^{-dr/2}`$.

## Random preparation without a long empirical list

When $`H=o(m)`$, $`P=o(m)`$. A long sample of preparations accurate on **all** queries can now cost too many bits. Instead test a short list for a difference between true pairs and uniform pairs. The selection of true pairs where acceptance is cheap may depend arbitrarily on the array.

Let $f$ be the mean actual profile under a valid law. Set

```math
\eta=(P/m)^{1/6}+8/n,\qquad
s=\lceil 8\eta^{-2}\ln(8/\eta)\rceil .
```

Suppose at least a fraction $`\eta`$ of the addresses have $`f(i,A[i])\gt 1/3+\eta`$. Sample $s$ preparations from this law independently and call their empirical mean profile $p$. For each of those positives the probability that $`p\le 1/3+3\eta/4`$ is at most $`\eta/8`$ by the [bounded-variable estimate](../tape-update-choice/sites.md#mixing-arbitrary-initial-tapes-including-erroneous-ones) at `85f852c1bf7aee3ae7ca392739aadeb13dc4058c`. For every wrong pair the probability that $`p\gt1/3+\eta/4`$ is at most $`\eta/8`$.

Replace the sampled preparations by any approximating vectors, and form the set $Y$ declared by their mean exceeding $`1/3+\eta/2`$. The error in this replacement is at most $`1/n\le\eta/8`$. Define

```math
D_A(Y)=\frac1m\sum_i{\bf1}_{(i,A[i])\in Y}-\frac{|Y|}{m^2}.
```

Some list has $`D_A(Y)\ge\eta/2`$. Indeed the first term dominates the empirical strong hits on the indicated positives. The second is at most the empirical weak hits on wrong pairs divided by $`m^2`$, plus $`1/m`$. The expected difference of those bounds is at least

```math
\eta(1-\eta/8)-\eta/8-1/m\ge\eta/2
```

eventually. The expectation here involves only actual preparations. We can first choose a realizing list and then replace its entries.

For any **fixed** list of the finite vectors, the first term of $`D_A(Y)`$ is the mean of $m$ independent indicators under the uniform array, with expectation $`|Y|/m^2`$. Thus the probability that any of these lists attains the indicated difference is at most

```math
2^{sP}\exp(-m\eta^2/2)\le \exp(-m\eta^2/4)
```

eventually. Indeed $`sP/m=O(\eta^4\log(8/\eta))=o(\eta^2)`$. This proves the claim with address exception less than $`\eta`$ and probability at least $`1/3-\eta`$ of acceptance above budget on the rest. The argument uses per-input soundness before selecting any sample. The declared set itself may include incorrect pairs.

## Realizations inside the free interval

**Random preparation.** Assign each possible $d$-bit string $x$ an independent color $`C(x)`$ uniform among four colors. In the slot indexed by $x$ store the pair

```math
(C(x),C(A[x])) .
```

Interpret $x$ both as a row number and as a possible row value. There are $m$ slots of constant size. For query $`i\,z`$ compare the second color at slot $i$ with the first at slot $z$. Equality is accepted surely. For each fixed mismatch the collision probability is $`1/4`$. The colors and slots are prepared once under a common distribution before the query. No random reader is needed during execution.

These are physical lookups. Use $`O(d)`$ extra central sites for delimited address storage and a binary countdown. Start a cursor at slot zero and shuttle a single head between the counter and the flagged cursor, decrementing and advancing the cursor by one until the counter is zero. Remember one color in control and restore the cursor by walking back before the second lookup. Only the flag at the current location must be found. The two searches and all arithmetic take $`O(m(m+d^2))`$ local steps, below the move cap eventually. The input can stay paused and is read only once. All changes are central.

**Deterministic preparation.** Store all literal rows instead and use the same cursor search for $i$ over rows of width $d$. Compare the chosen row with the second field in sequence. This takes $`O(dm)`$ central space and polynomially many moves in $m$, again below the cap for large $d$.

One can fit either layout into any prescribed positive constant times its stated order by packing a sufficiently large fixed number of symbols per cell, with the within-cell offset in finite control. Use just the right half if convenient. The construction fixes that alphabet and control before increasing $d$. In particular the exponent endpoint $`\gamma=1`$ in the randomized version already permits zero exterior edits. For each array one common distribution must work for all pairs. The construction uses no choice of the coloring after seeing the query.
