# One face uses deletions and the other uses insertions

**Necessity fails for the proposed price.** There are positive guards on $n$ independent bits with [optimized price](price.md) $`2^{n-o(n)}`$ for which every compatible circuit of size $s$ with one NOT has a positive circuit of size $`O(n^2s)`$. This holds at every sufficiently large length. The same guard uses both directions of a known boundary identity after just one input split.

## Model

Use a Boolean DAG of size $s$ counting binary AND, binary OR and the one unary NOT, including all gates computing the positive guard $G$. Wires, inputs, the two constants and unrestricted fan-out are free. Complement $G$ once, with arbitrarily many consumers. Freeze the NOT output simultaneously at zero and one to get positive branches $`A\le B`$, each of size at most $`s-1`$. Write

```math
F=A\lor(B\land\neg G).
```

Require the **total** output $F$ to be increasing in all original inputs. The replacement must compute $F$ on every word using only positive gates. No constraint is placed on how it may share or redesign the DAG.

## Guard

Reserve one bit $w$. Split the remaining $`N=n-1`$ bits $x$ into $`r\ge2`$ disjoint blocks $`X_i`$ of sizes $`k_i=2b_i+1\ge3`$. Use the local strict majority $`T_i=[|X_i|\ge b_i+1]`$. Set

```math
C=\bigwedge_i T_i,\qquad J=\bigvee_i T_i,\qquad
G(w,x)=C(x)\lor(w\land J(x)).
```

Thus $`G(0,x)=C(x)`$ and $`G(1,x)=J(x)`$ since $`C\le J`$. Complementing all inputs swaps the two conditions and complements their answers. This gives self-duality. Every data bit is essential on **both** faces. Make it pivotal in its block with every other block passing for $`w=0`$, or failing for $`w=1`$. The bit $w$ matters on every mixed pattern of block outcomes.

Write

```math
m_i=\binom{k_i}{b_i}=\binom{k_i}{b_i+1},\quad
S=\sum_i m_i,\quad M=\prod_i m_i,\quad
a=\sum_i(b_i+1),\quad d=\sum_i b_i .
```

These symbols refer to the guard, independently of the frozen branches. A prefix threshold table for $k$ bits uses at most $`k(k+1)`$ binary gates for all thresholds. At prefix $j$ update each of the $j$ nontrivial thresholds by OR of the old answer and the AND of the new bit with the preceding threshold on the shorter prefix. Thus a supplied guard can cost at most $`\sum_i k_i(k_i+1)+2r`$ gates, using the two conjunction and disjunction trees and the last two gates. The elimination works with any supplied implementation of the same function.

## A single positive circuit for arbitrary branches

On the zero face $C$ has $S$ maximal zeros $D$. In exactly one block put $`b_i`$ ones and fill all other blocks. On the one face $J$ has $S$ minimal ones $U$. Put $`b_i+1`$ ones in exactly one block and leave all others empty. Apply the [two SHARE identities](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/masks.md#two-exact-ways-to-combine-restrictions) on the respective faces.

```math
\begin{aligned}
L(x)&=A(0,x)\lor\bigvee_D B(0,x\cap D),\\[0pt]
R(x)&=B(1,x)\land\bigwedge_U A(1,x\cup U),\\[0pt]
F(w,x)&=L(x)\lor(w\land R(x)).
\end{aligned}
```

Every masked word for the first line is low, and acceptance there forces acceptance at $`(0,x)`$. At a low $x$ one maximal zero contains $x$, so some mask leaves it unchanged. At a high $x$ the $A$ term is exact. Thus $`L=F(0,\cdot)`$, using $`A\le B`$. Dually every masked word on the second line is high. A true input on that face forces all these answers and $B$ to be true. If $x$ is high, a minimal one inside it leaves the input unchanged. If $x$ is low, $B$ is exact. Thus $`R=F(1,\cdot)`$. Total monotonicity gives $`L\le R`$, which proves the third line.

No entire truth table is used. Each mask just fixes input wires. Charge $`S+1`$ independent frozen copies per face with at most $`s-1`$ gates each, $S$ binary gates per face to combine their answers and two gates for the last line. This gives the explicit bound

```math
2\big((S+1)(s-1)+S\big)+2=2(S+1)s .
```

Within any one copy the original shared gates stay shared. The construction also preserves polynomial formula size for formula sources by using separate copies. For arbitrary supplied positive branches $`A,B`$ without pointwise order, interpreted as a case split, one may first replace $A$ by $`A\land G`$ and $B$ by $`B\lor G`$. This keeps the selected values, gives ordered branches, and costs two extra positive gates besides one shared copy of $G$ and the three gates for the displayed one-NOT form.

## Lengths and exponents

Take $r$ to be the least integer at least $`N/\log_2 N`$ with the parity of $N$. Use the largest odd integer at most $`N/r`$ as the smaller block size. Increase exactly enough blocks by two to reach total $N$. All bits are used. For large $n$ the minimum block size is at least three and $`K=\max_i k_i\le\log_2 N+2`$, with $`r\ge8K+2`$. Therefore $`S\le r2^K\le4N^2`$. In particular one fixed source exponent $`s\le n^c`$ gives positive size at most $`2(4N^2+1)n^c`$. There is no padding by irrelevant bits.

## Both consumers can matter

Here is an ordered source with one NOT feeding two arms, using no target computation in the branches. Set $`q=\neg G`$, $`E_j=[|x|\ge j]`$ and use

```math
F=(E_{a+1}\lor(w\land E_{d+1}))
   \lor(q\land E_a)\lor(q\land(w\land E_d)).
```

Including the guard, all data thresholds, the NOT and all output gates costs at most

```math
\sum_i k_i(k_i+1)+2r+N(N+1)+8 .
```

On the zero face only weight $a$ needs the switch. Below it the answer is zero, above it one, and there the answer is $`\neg C`$. On the one face the same description holds at weight $d$ with $`\neg J`$. Each face is increasing and $`a\ge d+1`$ makes the two faces ordered. This proves global monotonicity.

On the zero face, with exactly $`b_i+1`$ ones per block, the output is zero. Move one bit from a block to an unoccupied position in another block. The weight stays $a$, and now **only the first consumer** accepts. The complementary examples on the one face have weight $d$. With exactly $`b_i`$ ones in each block **only the second consumer** accepts, and a move as above gives rejection. Thus replacing either consumer's copy of $q$ by either constant can change the result. Neither global freezing works. The branches alone see just $w$ and weight. Every data bit can be present in a zero-face accepting word at weight $a$ by permuting positions within its block, and deleting it forces rejection. The selector matters at the all-passing word of weight $a$.

## Dropping a premise

Facewise monotonicity alone is insufficient. Keep **the same guard** and take $`A=C,\ B=J`$. The resulting faces are $J$ at zero and $C$ at one. Both are increasing, but on every mixed word the output drops when $w$ is raised. No positive circuit of any size works on this input cube. This isolates the cross-face comparison used in the last line of the construction.
