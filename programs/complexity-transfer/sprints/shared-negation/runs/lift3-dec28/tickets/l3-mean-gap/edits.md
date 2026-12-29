# The first rejecting extension of a signed test

**PRODUCT · circuit · candidate.** A monotone circuit can charge a signed decision against the cost of reaching its nearest rejection by adding permissions. This works even for erroneous classifiers with arbitrary dependence on their complemented inputs. It strengthens [the single-layer bound (16)](../l3-linear-data/reads.md) at `01e2364de3979fae51ae160f183d0cf320a5706e` when most positives are stable under additions or nearby errors can be controlled in expectation.

## The score

Let $S$ be a set of $n$ inputs to a binary AND/OR circuit $T$ of size $b$ with both polarities available on $S$ and only positive inputs elsewhere. Count each complemented input as one physical gate in $b$ if needed. No promise on $T$ is required. Write $`r(x)`$ for the number present in $S$ and $`x\vee A`$ for setting all bits of $`A\subseteq S`$ high. Fix any positive integer $w$. On the chain from zero through $`n+w`$ we can compute

```math
 H(x)=\min\Big(\{r(x)+w\}\cup
   \{r(x\vee A):A\subseteq S,\ T(x\vee A)=0\}\Big) \qquad (1)
```

by a single monotone min/max DAG with endpoint inputs and integer constants. A sufficient gate count is

```math
 O\left((b+(n+1)^3+1)
        \sum_{j=0}^{\min(n,w-1)}2^j\binom nj\right). \qquad (2)
```

Positive inputs outside $S$ pass through as ordinary wires and do not contribute to $r$. Each integer threshold of this DAG is a monotone Boolean test of at most the same size, cutting the constants and using AND for min and OR for max. No signed inputs are provided to those tests.

Here is the change to [the cleared-set construction](../l3-linear-data/states.md) at `2c23d94f3a833c4a7a95e687c65ae2d1b9a9d047`, which uses [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) for a monotone target. Clearing a bit in an erroneous test could turn a rejection into an acceptance. **Universally quantify the cleared positions** before using the test.

At $`D\subseteq S`$ of size $`j\lt w`$, pin $D$ low in $z$ and take

```math
 T_D(z)=\bigwedge_{A\subseteq D} T(z\vee A).
```

Build this circuit with $`2^j`$ pinned copies. Its live signed inputs are on $`S\setminus D`$. Use endpoints for the raw positive inputs and min and max for its binary gates. Supply the negative rail for a live $i$ by

```math
 \begin{cases}
 H_{D\cup\{i\}}(z\setminus\{i\}) & j+1\lt w,\\[0pt]
 r(z\setminus\{i\})+w & j+1=w .
 \end{cases}
```

Clamp the resulting value to $`[r(z)+j,r(z)+w]`$ to get $`H_D(z)`$. Here deleting $i$ just pins that bit low. Every parent requesting the same child has exactly the same pinned input. The state is shared once. Shifted counts use positive count thresholds and the maximum of the shift and the minima of each threshold bit with its shifted index. Even separate triangular tables for all final missing positions cost $`O((n+1)^3)`$ per state. This gives (2).

### Correctness at every state

The value is exactly

```math
 H_D(z)=\min\Big(\{r(z)+w\}\cup
   \{r(z\vee A)+j:A\subseteq S\setminus D,\ T_D(z\vee A)=0\}\Big). \qquad (3)
```

Proceed backwards in $j$. If $`T_D(z)=0`$, at the cut $`r(z)+j+1`$ each false negative literal receives zero. Indeed for $`z_i=1`$ a rejecting assignment on $D$ still rejects after restoring $i$ to one in the child. Its score there is $`r(z)-1+(j+1)=r(z)+j`$ by induction. The last count has this same value when $`j+1=w`$. The rails at the cut are dominated by the correct Boolean rails, so the circuit rejects and the lower clamp is exact. By monotonicity of the constructed DAG, applying this observation to every rejecting extension proves the upper bound in (3), including the upper clamp.

For the reverse bound take any cut $t$ strictly above $`r(z)+j`$ and at most the right side of (3). In particular $`T_D(z)=1`$. For $`z_i=0`$ the last count is high enough. In a nonterminal state suppose a child rejection after adding a set $B$ gave

```math
 r(z\vee B)+j+1\lt t.
```

Some setting of $i$ and $D$ then rejects. Use that setting of $i$ in the parent extension, at cost at most one extra bit. This contradicts the proposed right side of (3) being at least $t$. The child's cap is also at least $t$. Thus every true negative literal receives one at this cut. The circuit accepts by monotonicity in the rails. This finishes the induction, including empty live sets, and proves (1) at the root.

## Distributional implication

Take any two laws $`\alpha,\beta`$ on the inputs, with $`\mathbb E_\alpha B-\mathbb E_\beta B\le\epsilon`$ for every monotone Boolean circuit $B$ up to a size budget covering each cut of (1). Write $`\Delta_S=\mathbb E_\beta r-\mathbb E_\alpha r`$. Then

```math
 \Pr_\beta[T=0]\le
 \Pr_\alpha[\exists A\subseteq S,\ |A|\lt w:\ T(x\vee A)=0]
 +\frac{\Delta_S+(n+w)\epsilon}{w}. \qquad (4)
```

Indeed $`H-r`$ is between zero and $w$, equal to zero at a rejection and equal to $w$ when no indicated edit rejects. Add the $`n+w`$ cut inequalities and rearrange. Edits may reach words outside a given promise. No answer there is assumed. For $`w=1`$ this recovers the elementary read charge. With $`n\le C\log_2 P`$ and fixed $C$, one can take $`w=\lfloor c\log_2 P\rfloor`$ with a sufficiently small fixed $`c\gt0`$ while the sum in (2) is less than $`P^{1/4}`$. Indeed increasing $n$ to $`\lceil C\log_2 P\rceil`$ and choosing $`c\lt C/2`$ with $`c\log_2(2eC/c)\lt1/4`$ suffices by the binomial bound. On arbitrary $`n=\Theta(P)`$ this enumeration still has growing degree for diverging logarithmic widths.

[The finite audit](edits.py) enumerates all 6,654 tables on up to three signed inputs and one positive input monotone in the latter, and widths one through two above the signed count. It compares the implemented min/max circuit with the minimum in (3) at every cleared set and checks monotonicity at root edges. The audit passed 1,422,192 state values and 1,053,762 edges. It makes no assertion of a general NOT lower bound.
