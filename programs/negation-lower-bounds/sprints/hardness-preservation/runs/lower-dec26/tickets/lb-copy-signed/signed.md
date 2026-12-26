# Eliminating the reader's NOTs on a single component

Use $`F_h`$ from [the fixed cube](projection.md) and [the full-copy restriction (8)](seeds.md). Write $q$ for the number of genuine reader NOTs allowed and $s$ for the total number of gates including them. The gates besides NOT are increasing Boolean functions on finite input lists, with a gate-specific integer $a$, zero below list weight $a$ and one above $`a+d`$. Count positions with multiplicity. Binary AND and OR and ordinary threshold tests fit with span zero. The [weighted variant](#weighted-readers) uses a separate definition of $d$. There is no limit on depth, fan-out, finite arity or repetitions. Constants, wires and descriptions are free. Charge each gate once in the DAG, including nested gates and complementation of any input.

Allow exact circuits, or input-independent finite mixtures with pointwise success at least $`2/3`$ on the entire cube and caps on each draw. A sampled circuit need not be increasing or individually correct. Define

```math
H=\frac{h}{2^q(q+1)^{17/16}}.
```

**Implication.** Assuming the placement and restriction above, there exist absolute $`H_0,c,\epsilon\gt0`$ such that

```math
H\ge H_0,\quad d\le\epsilon H
\quad\Longrightarrow\quad
\log_2(s+2)\ge cH .
\qquad (9)
```

The only positive hardness premise used for ordinary lists is [equation (18)](https://github.com/amcnamara/research-complexity/blob/eee7aa28dc27d37e6f90f2fbe83a5ec84920aa05/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-arity/result.md#the-quantifiers), independently [reviewed at the stated pin](https://github.com/amcnamara/research-complexity/blob/ce90c4963949c0cfc1a4a567bc6e05d23b1236ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-arity/review.md). We use just its deterministic case on the same sequence at a smaller shore size. That review gives no verdict on (8) or (9).

## Decreasing ranks on winning inputs

Take $`t=12\cdot 2^q`$ in (8). Then $`R\ge\ell`$ for sufficiently large $`H_0`$, and $`b=\Theta(H)`$ with absolute constants. In a draw $C$ take the inputs to its NOTs in topological order as the successive bits, most significant first, of a number $`A(X)`$ in $`[0,2^q-1]`$. Pad on the right with zeros if necessary. At the first difference of two transcripts the earlier NOT outputs agree. The differing input is then an increasing function of the raw inputs with those outputs fixed. Thus $A$ is nondecreasing.

Start with all free blocks at all ones. Every block accepts since any blueprint color is a perfect matching before splitting. Before trying a fresh block let $X$ be the current input, and let $`X[z]`$ replace that block by $z$. If there is any **winning** $z$ with

```math
\Pr_C[A(X[z])\lt A(X)]\gt 1/12 ,
```

fix that $z$ permanently. It is one common assignment for all draws. The answer stays one, and the expectation of the nonnegative integer rank drops by more than $`1/12`$ since $`X[z]\le X`$. Thus some block is reached where every winning $z$ has drop probability at most $`1/12`$. This choice precedes the sampling below. In the exact deterministic case each successful change drops the rank by at least one, so even $`2^q`$ blocks suffice.

For each draw at this block form the single test

```math
[\,2A(X[z])+C(X[z])\ge 2A(X)+1\,].
\qquad (10)
```

As the rank cannot rise, the answer of (10) is the draw's answer on equality and zero on a drop. On a losing $z$ the target is zero, so the success probability is at least $`2/3`$. On a winning $z$ only an incorrect answer or a rank drop can lose, giving at least $`7/12`$ success. This reverses the [rising argument on an OR](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/signed.md#choosing-a-block-before-sampling). Using losing inputs for this AND could permanently turn off all the remaining tests.

## One positive circuit per draw

Replace each NOT output by its value at the fixed $X$ for this draw. Retain all the signals entering the NOTs, even when an input wire itself is such a signal. With the other blocks fixed, evaluate the resulting positive DAG on $z$. Starting at its output, process the retained signals backwards, taking AND with the signal for a one in the baseline record and OR with it for a zero.

Before the first difference the actual and frozen signals agree with the record, so those fold operations act as identities. At the first difference the actual and frozen inputs still agree with each other. A drop from one to zero forces a zero in the fold regardless of later signals. On full equality the frozen output is the original output. This proves (10). It uses at most one positive gate per removed NOT and preserves all shared positive subcircuits. Nested NOTs pose no additional assumption on later frozen signals.

Take $`144(m+1)+1`$ independent votes for $`m=3b`$ free bits, fixing any extra ignored inputs. The independent bounded-trials inequality makes the probability of a majority error on one word at most $`\exp(-(144(m+1)+1)/72)`$. The union bound over $`2^m`$ words leaves one fixed list correct throughout the block cube. Add one span-zero majority. The resulting exact positive circuit has size $`O((b+1)(s+1))`$ for ordinary lists.

## Weighted readers

Use [SYNTH's conversion at fbe807bb](https://github.com/amcnamara/research-complexity/blob/fbe807bb0cca92af35dda7b51bfdf63688ed751e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-arity/span.md) on the **frozen, restricted** DAG. The original weighted gate must be increasing on formal Boolean inputs and clipped outside the real weight interval $`[a,a+D]`$, $`D\ge0`$. Merge repeated occurrences by summing nonnegative weights and deduct hardwired constants from the endpoints. Charge

```math
d_g=\max\left\{|I|:\sum_{i\in I} w_i\le D\right\},\qquad
d=\max_g d_g .
\qquad (11)
```

Use zero as the maximum for an empty gate set. With strictly positive weights normalized to minimum one, $`d_g\le\lfloor D\rfloor`$ for the correspondingly normalized span. Low weights and all zero-weight inputs count in (11). An all-zero list at base and span zero permits an arbitrary increasing table. Ignoring those positions would allow the entire target for one gate.

Fixing positions cannot increase (11). If signals become identified, choosing one original representative per chosen merged signal witnesses the same cardinality at no greater weight. The conversion depends only on the formal gate. Its input signals may previously have been outputs of signed subcircuits. In particular the original gates need no promise about which patterns are reached by those subcircuits.

For clarity, with $p$ remaining signals and $`k=d_g\lt p`$, raise the $k$ cheapest weights to the next weight $`u\gt0`$, then divide all weights and endpoints by $u$, allowing for the whole increase at the top endpoint. The new minimum is at least one, the base is $`a'=a/u`$, and the span is strictly below $`k+1`$ by the definition of $k$. For the new weights $`v_i`$ add the positive tests

```math
\left[\sum_i(v_i-1)x_i\ge a'+j-p\right],\qquad 0\le j\le p+k+1 .
```

Count the original bits and all these test results together. A true word gives count at least $`p+1`$, a false word at most $`p+1+k`$. Clip the original gate's table on this enlarged list at those endpoints. It is increasing even on inconsistent test bits. Each auxiliary threshold can use integer repetitions since finitely many strict misses stay strict after sufficiently fine upward rounding of nonnegative coefficients and cutoff. At $`k=p`$ just use the original table on its whole cube. This is exactly the free-list implementation in the cited transfer.

The frozen circuit uses at most $`3b+s+O(1)`$ distinct signals as inputs to any one original gate. Compiling once per gate and sharing adds no NOT and costs $`O((s+1)(b+s+1))`$ per draw. Compiling after restriction prices the surviving block alone. In either version the exact amplified circuit has logarithmic size $`O(\log(s+2)+\log(b+2))`$. Choose $`\epsilon`$ so that $`d\le\delta b`$ in the positive theorem. Its lower bound is $`\Omega(b)`$, which absorbs $`O(\log(b+2))`$ for large enough $`H_0`$. This proves (9), conditional in the weighted case also on the stated conversion.

As another consequence of (8), for binary increasing real gates, Boolean threshold readouts and NOTs on such readouts, the same deduction uses [the reviewed binary real bound](https://github.com/amcnamara/research-complexity/blob/01f6f80267d0ba1bcd032cc0aaf2542df618e51e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-matching/review.md) directly, without a multislice premise. Count any threshold at a NOT as one extra positive unary gate. Majority can use binary addition followed by a threshold. This separate implication does not authorize arbitrary sign changes of real numbers.
