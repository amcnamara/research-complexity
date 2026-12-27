# Large subcubes from two addresses and a prescribed number of constant tables

**Candidate for the gadget obligation.** At any fixed fraction of constant tables strictly between zero and the desired codimension fraction, every rectangle of sufficiently large probability contains a full subcube in its decoded image. Both sides of the rectangle can impose arbitrary correlations across positions. A weighted inequality gives the statement on the exact layer and a bound for coverings of the unrestricted inputs.

## Statement

Alice has $`x\in\{0,1\}^n`$. Bob has $`C\subseteq[n]`$ and $`b\in\{0,1\}^n`$. His ordered pair of bits in position $i$ is constant with value $`b_i`$ for $`i\in C`$ and is $`(b_i,1-b_i)`$ otherwise. These are precisely all two-address Boolean Index inputs. The decoded word is

```math
z_i=\begin{cases}
b_i & i\in C,\\[0pt]
b_i\oplus x_i & i\notin C .
\end{cases}
```

For a nonempty rectangle $`R=A\times B`$, let $`k(R)`$ be the fewest coordinates fixed by any subcube **contained in** its image. A subcube fixes one pattern and allows every completion. The witnessing input pair may depend on the completion. Let $`\mu_t`$ be the probability under independent uniform $x$, uniform $b$ and a uniform $t$-element set $C$. For $`0\lt t\lt n`$,

```math
\mu_t(R)\le (n+1)\left(1-(t/n)^2\right)^{k(R)-t}. \qquad (1)
```

In fact one may intersect $R$ with the layer first and measure the minimum codimension using just those pairs, provided that intersection is nonempty.

For fixed $`0\lt\rho\lt\gamma\lt1`$, set $`t=\lfloor\rho n\rfloor`$. If $`k(R)\ge\gamma n`$, (1) has base-two logarithm at most

```math
-\left((\gamma-\rho)\log_2\frac{1}{1-\rho^2}-o(1)\right)n.
```

In particular $`\rho=\gamma/3`$ and $`c=\tfrac12(\gamma-\rho)\log_2(1/(1-\rho^2))`$ answer the question with strict codimension below $`\gamma n`$ for every rectangle of probability **at least** $`2^{-cn}`$ for all sufficiently large $n$.

## A weighted inequality

Temporarily include each position in $C$ independently with probability $`q\in(0,1)`$, keeping $x,b$ independent and uniform. Write $`s=1-q^2`$. Define a finite measure on Bob inputs and the corresponding product mass by

```math
W(B)=\mathbb E_q[\mathbf 1_B s^{|C|}],\qquad
P(R)=\Pr[x\in A]\, W(B).
```

The total mass on $n$ positions is $`(1-q+qs)^n=(1-q^3)^n`$. We claim

```math
P(R)\le s^{k(R)} . \qquad (2)
```

We prove this by induction on $n$. With no positions, the only nonempty rectangle has mass one and codimension zero. In the induction, a rectangle on the remaining positions will either free the first letter of each of its decoded words, or extend each word by one **common** fixed first letter. If $`P'`$ is its mass on the remaining positions and $`e=0,1`$ respectively, then

```math
s^e P'\le s^{k(R)}
```

by induction. Indeed $`k(R)\le k(R')+e`$. Empty choices contribute zero and require no codimension convention.

Split Alice by her first bit into subsets $`A_0,A_1`$ of the tail space. Write $`\alpha`$ for the original row density. Their densities average to $`\alpha`$, so the union and intersection have densities $`(1+a)\alpha`$ and $`(1-a)\alpha`$ for some $`0\le a\le1`$. This uses only inclusion-exclusion. Split Bob into four tail sets $`B_{c,0},B_{c,1},B_{m,0},B_{m,1}`$ by constant or mixed pair and by $`b_1`$. Put

```math
P_j=\alpha\frac{W(B_{j,0})+W(B_{j,1})}{2}\quad(j=c,m),\qquad
P(R)=qsP_c+(1-q)P_m .
```

All section measures use the remaining positions. Write $`M=s^{k(R)}`$.

**Constant pair.** Use the row union and the heavier constant Bob section. Any available row prefix works, as the first output is Bob's fixed bit. Thus

```math
s(1+a)P_c\le M. \qquad (3)
```

**Mixed pair, fixed output.** Take the larger row section and the heavier mixed Bob section. Their prefix bits have a fixed sum modulo two. This gives $`sP_m\le M`$.

**Mixed pair, free output.** Take either the row intersection with the mixed column union, or the row union with the mixed column intersection. For every pair of tails, one side admits both prefixes. Choose any available prefix on the other side, then use the flexible side to produce either desired bit. Neither choice changes any tail output.

When $`P_m\gt0`$, write the mixed column union and intersection masses as $`1+b'`$ and $`1-b'`$ times the average mixed mass, with $`0\le b'\le1`$. The two resulting rectangles have masses

```math
(1-a)(1+b')P_m,\qquad (1+a)(1-b')P_m .
```

If $`b'\ge a`$ the first is at least $`(1-a^2)P_m`$. If $`b'\le a`$ the second is at least that large. Including the fixed option and the trivial zero case,

```math
\max\{1-a^2,s\}\, P_m\le M. \qquad (4)
```

The gain in (3) pays for the loss in (4). Substitution gives

```math
\frac{P(R)}M
\le \frac{q}{1+a}+\frac{1-q}{\max\{1-a^2,1-q^2\}}
\le 1 . \qquad (5)
```

For $`a\le q`$ the middle expression equals $`(1-qa)/(1-a^2)\le1`$. For $`a\ge q`$ it is at most $`q/(1+q)+1/(1+q)=1`$. This finishes (2). In particular the proof requires no uniformity of the conditional distribution of the next mask bit inside Bob's set.

## The exact layer and the cost of terminals

Use $`q=t/n`$. The binomial probability of $`|C|=t`$ is at least $`1/(n+1)`$. Indeed successive probabilities at $`j+1`$ and $j$ have ratio $`(n-j)t/((j+1)(n-t))`$, at least one for $`j\lt t`$ and below one from $`j=t`$ onwards. Conditional on that layer the law is precisely $`\mu_t`$. Its contribution to $`P(R)`$ is at least $`s^t\mu_t(R)/(n+1)`$. This proves (1) with the floor handled by the actual $t$. Restricting to the layer changes Bob's set only.

Now let $S$ be a total Boolean-input search relation. Suppose every subcube on which **one answer is valid throughout** fixes at least $h$ letters. In a cover of the unrestricted product by rectangles with one valid label each, every nonempty rectangle has $`k(R)\ge h`$. Summing (2) gives a sharper bound without conditioning. For $L$ covering rectangles and every $`0\lt q\lt1`$,

```math
L\ \ge\ \frac{(1-q^3)^n}{(1-q^2)^h}
\ \ge\ (1-q^2)^{qn-h}. \qquad (6)
```

The last step uses $`1-q^3=(1-q)\cdot1+q(1-q^2)`$ and weighted arithmetic-geometric mean. Taking $`q=2h/(3n)`$ when $`0\lt h\le n`$ and using $`-\ln(1-q^2)\ge q^2`$ gives

```math
\ln L\ge \frac{4 h^3}{27 n^2}.
```

For $`h\ge\gamma n`$ this is exponential in $n$. A finite rectangle DAG with full root and children covering each internal rectangle sends every input pair to some sink. Its distinct physical sinks form such a cover, even with overlap, enlargement and arbitrary reuse. Every sink is charged once. Several sinks may have the same label. The input costs are $n$ and $`2n`$ bits on the unrestricted product. No routing or depth assumption beyond reaching terminals is used. There is also a matching exponential scale for linear $h$, since revealing the row and then the decoded word gives at most $`4^n`$ sinks for any total relation.

The hypothesis is the **minimum** cost of a valid subcube over all answers and inputs. A single answer valid on a short subcube breaks the hypothesis. In particular this does not establish a two-address lower bound from subcube DAG width alone, or a lower bound for bounded-arity clause search via (6).

## Boundaries and prior comparisons

* If $`t=0`$, take the even-parity rows and the even-parity orientations. For $`n\ge1`$ their rectangle has probability $`1/4`$ and image exactly the even words, so $`k(R)=n`$. This is an image obstruction under the all-mixed control. A cover of that control says nothing by itself about the full-product terminal cost.
* With **all** rows, one column on layer $t$ gives a subcube fixing its $t$ constants. If all columns are allowed on the layer, this upper bound need not be tight. The supervisor proposed the sparse mask law and the affine-row test. For an affine row space of deficiency $d$, at most $`2^d`$ dual words need checking. For $`1\le u\le n`$, a fixed dual word of weight at least $u$ avoids $C$ with probability at most $`(1-u/n)^t`$. If $`2^d(1-u/n)^t`$ is below Bob's density, one allowed mask eliminates all such words. The projected dual consists of dual words supported outside that mask. Its union of supports has size below $`2u`$, since a uniform dual word covers half that union in expectation. One column then gives a cube fixing fewer than $`t+2u`$ letters. The proof of (2) works for nonlinear rows as well and uses multiple columns.
* [Lovett, Meka, Mertz, Pitassi and Zhang, full version dated October 14, 2021, Conjecture 1](https://iuuk.mff.cuni.cz/~iwmertz/papers/lmmpz22.lifting_with_sunflowers.pdf#page=11) and [ITCS 2022, Conjecture 11](https://drops.dagstuhl.de/storage/00lipics/lipics-vol215-itcs2022/LIPIcs.ITCS.2022.104/LIPIcs.ITCS.2022.104.pdf#page=12) ask about codimension linear in the entropy deficiency of each side for all sufficiently large gadget sizes. [Beame and Koroth, December 20, 2022, v2, Theorem 1.2 and Corollary 1.3](https://arxiv.org/pdf/2211.17211v2#page=5) and [ITCS 2023, same numbers](https://drops.dagstuhl.de/storage/00lipics/lipics-vol251-itcs2023/LIPIcs.ITCS.2023.14/LIPIcs.ITCS.2023.14.pdf#page=4) use unrestricted rows and columns with many all-one blocks to exclude the zero word after small deletions. Their [v2 Section 3](https://arxiv.org/pdf/2211.17211v2#page=10) gives the polarity used here. With $`t\lt\gamma n`$ that obstruction alone cannot work at the target codimension. Our probability is relative to a prescribed layer. Under uniform independent two-bit tables, the constant count instead has binomial law with parameter $`1/2`$. A layer of smaller fixed fraction can have exponentially small mass there. The earlier conjecture remains refuted.
* The source comparison was flagged in [SYNTH's comparison](../lift-synth/comparison.md) at `412e90d8004438097c85b921a4df031c72dffaf4`. The [previous paired proof](../lift-certificates/proof.md) at `9d2a042ca014227960b6ca9a2b84ef120a6c7afb` treats growing address counts and a different width hypothesis. Here arbitrary row sets have their **full uniform** cost, including any restriction. A law uniform only on a sparse row family would need that density loss restored.

This is a hand derivation with elementary counting, independent of external lifting inequalities. Independent review and priority are open.
