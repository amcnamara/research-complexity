# One distribution for every tested set up to size k

**Supervisor calculation · sn-dec26 · 27 December 2026.** [ELIMINATION's two ordered positions](https://github.com/amcnamara/research-complexity/blob/14a1dafc1a88b3780eca74770e930e922308b753/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-three-at-once/ordered.md) give the triple result and the two signs of the construction. Here the same method extends to all smaller tests simultaneously and to variable $k$. For $`k\le N/16`$ a single order per chosen set suffices. A matching requirement on the chosen sets holds within this method.

## Model and bound

Assume $`2\le k\le (N+2)/2`$. On the full Boolean cube let $`f(x)=H(x,\neg G(x))`$ be increasing, with positive guard and continuation. Count physical binary AND and OR gates, with free inputs, constants, wires, fan-out and depth. Let $h$ pay for the continuation with the guard reply as a leaf. Write $`A=H(\cdot,0)`$ and $`D=H(\cdot,1)`$. At a pivot $`A(x)=0,D(x)=1`$ the answer is the complement of the guard. Thus comparable pivots have the same guard.

Choose a joint positive vector $T$ independently of the pivot and of the tested coordinates $E$. Regard words as sets. On a test, form $`y=(x\setminus E)\cup\{i\in E:T_i(x)=0\}`$. This changes all tested bits simultaneously. Put $`M=\binom N{k-1}`$. A single law of price at most $Nh$ in every draw satisfies

```math
\Pr[G(y)=G(x)]\ \ge\ \frac12+\frac{k}{2M}
\qquad\text{for every pivot and every } |E|\le k. \qquad (1)
```

It uses at most $`2(k-1)!\,M`$ list positions, reducible to $`2M`$ in the range below. Even with unlimited fan-out this count concerns random choices, separate from the number of physical gates in a draw.

## Sufficient events

Choose an ordered list of $`k-1`$ distinct positions uniformly. Write $L$ for its set and $`L_j`$ for its first $j$ positions as a set. With half probability take

```math
T_{i_j}=A(x\cup L_j),\qquad T_i=D(x\setminus\{i\})\quad (i\notin L).
\qquad (2)
```

Each output freezes input wires in one copy of the continuation. An inserted position must belong to $L$ because an absent outside bit has reply one. At the last inserted position in the order, $`A(x\cup L_j)=0`$ and $`D(x\cup L_j)=1`$. The resulting pivot lies above $y$. Use $x$ itself if nothing is inserted. Thus (2) always preserves guard zero.

For guard one, it suffices that at most one present bit is deleted and that it is outside $L$. Indeed, deletion there requires $`D(x\setminus\{i\})=1`$, making that smaller word a pivot below $y$. With no deletion use $x$. Set $`R=x\cap E`$ and $`r=|R|`$.

* At $`r=0`$ this always works.
* At $`r=k`$, require $`L\subset R`$. All listed bits are retained since the prefixes are present. The probability is $`k/M`$.
* At $`1\le r\lt k`$, require the first $`r-1`$ positions to lie in $R$ and the remaining member of $R$ to be next or outside $L$. All tested present listed bits are then retained. The probability is

```math
\frac{r}{\binom N{r-1}}\cdot\frac{N-k+2}{N-r+1}
=\frac{N-k+2}{\binom Nr}\ \ge\ \frac{k}{M}.
\qquad (3)
```

The next position and the $`N-k+1`$ outside positions account for the numerator in the second factor. The inequality uses $`k-1\le N/2`$. No assumption on untested bits is needed.

For the other half use $`D(x\setminus L_j)`$ at the listed positions and $`A(x\cup\{i\})`$ elsewhere. Complementing the word and dualizing the functions exchanges the two signs. In detail, write $`P^*(v)=\neg P(\bar v)`$. The dual has cofactors $`D^*,A^*`$ and guard $`G^*`$. Its first rule at the complemented word gives exactly the complemented replies of the second rule. The images complement as well. Hence this half guarantees guard one and succeeds on guard zero with probability at least $`k/M`$. This proves (1) including the original triple constant.

## Keeping just one order per set

Independently choose one uniform order for each of the $M$ possible sets. At $`r=k`$ the event ignores the order. For each fixed $R$ of size $`1\le r\lt k`$, the number $X$ of chosen orders satisfying (3)'s event is a sum of independent indicators. By (3) its mean is $`\mu=M(N-k+2)/\binom Nr\ge N-k+2`$. Multiplying the factors $`1-p_i/2`$ for their separate probabilities $`p_i`$ gives $`\mathbb E[2^{-X}]\le e^{-\mu/2}`$. Thus $`\Pr[X\lt k]\le 2^{k-1}e^{-\mu/2}`$.

There is a single choice with at least $k$ successes for every such $R$ whenever

```math
2^{k-1}\exp(-(N-k+2)/2)\sum_{r=1}^{k-1}\binom Nr \lt  1.
\qquad (4)
```

For example, at $`k\le N/16`$ the sum is at most $`16^{k-1}(1+1/16)^N`$ by binomial expansion. The logarithm of the left side is below $`N(\log(32)/16+\log(17/16)-15/32)\lt 0`$ using natural logs. Fix these orders nonuniformly and choose just the set uniformly and the sign fairly. The same orders serve the dual because the count ranged over all $R$. This proves the smaller list bound without any dependence on the source.

## Sharpness within the two rules

Fix the fair mixture above, allowing arbitrary ordering laws in each half. Let $`G=D=[|x|\ge k-1]`$ and $`A=[|x|\ge k+1]`$, with $`H(x,z)=A(x)\lor(z\land D(x))`$. Every word $`x=E`$ of weight $k$ is a pivot with guard one. In (2) every tested position outside $L$ is deleted. If $`L\not\subset E`$ at least two are deleted and there are no insertions. The guard drops. If $`L\subset E`$, exactly one is deleted and the guard stays one. The second rule succeeds surely.

For any distribution of $L$ in (2), its containment probability averaged over uniform $k$-sets is $`(N-k+1)/\binom Nk=k/M`$. Hence (1) is best possible for this fair mixture. To attain it on every test, every $k$-set must have exactly that containment probability. Put $`g(L)=\Pr[L\mid\text{first rule}]-1/M`$. Then

```math
0=\sum_{|E|=k}\left(\sum_{L\subset E}g(L)\right)^2
=(N-2k+2)\sum_{|L|=k-1}g(L)^2+
\sum_{|J|=k-2}\left(\sum_{L\supset J}g(L)\right)^2 . \qquad (5)
```

Indeed, distinct sets occur together on either side exactly when they differ by exchanging one element, once each way. Diagonal multiplicities in the two outer sums are $`N-k+1`$ and $`k-1`$. For $`N\ge 2k-1`$ all deviations vanish. Every set must occur in the first rule. Distinct listed sets give distinct vectors here. For $`i\in L\setminus L'`$, take a word of weight $`k-1`$ containing $`L\setminus\{i\}`$ but omitting $i$. The listed reply is zero and the outside reply of $`L'`$ is one.

This forces at least $M$ vectors within the fair mixture, within a factor two of the compressed list under (4). The example itself computes $`f=A`$. Broadcasting $A$ keeps the guard on every pivot, since all pivots here have guard one and the reply inserts only ones. It therefore gives no obstruction to unrestricted redesign. For triples, the [larger gain sufficient for extraction](../tickets/sn-three-at-once/transfer.md) remains a separate question.

**Verification.** [ordered_sets.py](ordered_sets.py) checks (3), a signed integer instance of (5) per parameter pair, and 1,167,300 simultaneous threshold updates on 20 pairs through $`N=9`$. With one seeded order per set at $`N=64,k=4`$, the minimum count for the intermediate sizes was 37. The general arguments are by hand. No independent verdict or priority claim.
