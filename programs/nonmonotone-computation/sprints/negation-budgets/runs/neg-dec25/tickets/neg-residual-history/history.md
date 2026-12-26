# Charging a shared history once along the whole decoder

**Candidate for reuse.** Suppose every message has to be increasing only on comparable inputs with the same vector of positive observations. Let $C$ count the maximum number of **strict changes** of that vector along an increasing chain of boards, counting a simultaneous change of many bits once. On both [assigned scales](https://github.com/amcnamara/research-complexity/blob/38a541e1a396e5333806aa8996eca30b150e023b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-decode/stages.md#a-scale-where-the-board-itself-fits), a polynomial-size decoder of $H$ stages at $b$ NOTs per block must satisfy

```math
Hb+\log_2(1+C)=\Omega(\log_2 n).                                   \qquad (1)
```

The logarithmic cost of the history enters only once. There is no dependence on the number of possible vectors beyond the cost of their wires and gates. No cheap thresholds of a shortest history rank are assumed.

## Model and necessary answers

Set $`L=\lfloor\log_2 N\rfloor`$, $`p=d=\lfloor\log_2 L\rfloor`$. Use either $`n=L^{32}, k=L^2`$ or $`n=N, k=\lfloor n^{1/16}\rfloor`$. There are $`n^2`$ independent edge inputs. Use nonuniform circuits, free constants, inputs, wires and arbitrary sharing. Charge all binary AND and OR and unary NOT gates including on inputs. Total size must be polynomial in $`nN`$. Gate depth inside a block is unrestricted.

A common positive AND/OR DAG supplies a vector $`F(x)`$ on the raw board. Count its gates once and its output ports in the size. For every bit $f$ passed from an earlier block to a later one require

```math
x\le y,\quad F(x)=F(y)\quad\Longrightarrow\quad f(x)\le f(y).        \qquad (2)
```

This concerns the actual functions of the board. No inequality on formal independent answers is required. Blocks may read all raw bits, observations and earlier answers. Inside each block unrestricted signals are allowed. Crossing wires must satisfy (2) or be counted inside the receiving implementation. The last block has one output, with no monotonicity assumption for the two-closure test below.

Count $H$ as the maximum number of successive decoder blocks, including the last, along a dependency path. Each has at most $b$ NOTs. Permit an initial parallel layer of polynomially many source calls outside this count. In particular this includes the original increasing $N$-bit sources essential on all $N$ inputs with $`N^2`$ gates, $`2p`$ NOTs and polynomial positive preprocessing. The proof allows even these replies to satisfy only (2), provided their actual local implementations have polynomial size and at most $`2p`$ NOTs apiece. This enlarges the model and does not assert essentiality after restricting inputs. The observation DAG is computed before these calls.

Require acceptance on every board containing a permutation and rejection on every subboard of a full board in which a prescribed $k$-set of rows can reach only a prescribed $`k-1`$ columns, for **all** choices of those sets. A total increasing separator of the two original Hall layers must meet both requirements. This is the same orientation as the [reviewed separator](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md). Equation (1) holds even for a finite input-independent law with success $`2/3`$ on every required board. Use common bounds on size, stages, NOTs and changes across draws. Each draw may have its own observation DAG, shared by all its messages. The actual messages must obey (2) within each draw.

## The local equality test

Fix a current board $B$. Restrict attention to boards $`x\le B`$. The following is a positive circuit, with the empty conjunction equal to one.

```math
M_B(x)=\bigwedge_{i:F_i(B)=1} F_i(x).
```

On the restricted cube it is exactly $`[F(x)=F(B)]`$. Every coordinate zero at $B$ stays zero. This uses just the paid observation DAG and at most one additional binary gate per port. The choice of ports may depend on the fixed board and the fixed draw.

Rebuild the nonfinal part on this cube in topological order. Use each old local circuit on its raw wires and the rebuilt inputs, and AND its output with $`M_B`$. At every port the new value is exactly $`M_B(x)\land f(x)`$. For marker one this follows by induction through the original circuit. For marker zero it follows immediately from the added gate even if the old internal wires now have arbitrary values. The new message is increasing on the entire restricted cube. Indeed a one at $x$ forces marker one throughout $`[x,B]`$, where (2) applies. In particular it is increasing on all assignments to any panel of cells that were one at $B$, with all other cells fixed at their current values.

Each block keeps its syntactic NOT count. One marker serves the whole DAG. If separate block descriptions need copies of the observation computation, at most polynomially many copies of a polynomial-size positive DAG suffice. Earlier block implementations are still shared across callers. We use **syntactic caps** after the transformation, since the set of attained words away from the marker can change.

## The loss from changing observations

For the final block record its NOT inputs in a fixed topological order, padded with zeros to $b$ bits. Interpret the word as an integer $r$ with $`0\le r\lt R=2^b`$. On any comparable pair of boards with unchanged observations it is nondecreasing in the board. At the first different bit the preceding NOT outputs agree and the final block's raw and supplied inputs are ordered by (2).

At $B$ let $`c=r(B)`$. Make the final block into its positive odd comparison at $c$, using rebuilt messages and finally conjoining $`M_B`$. To obtain the comparison freeze every NOT output to the complement of its corresponding bit of $c$, start at the frozen output and sweep the word backwards. Use OR with the corresponding frozen NOT input at a zero bit and AND at a one bit. The first difference decides, and agreement passes the answer. This is [Fathi's transcript comparison, Lemma 7](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8). The resulting positive outer circuit $A$ on the restricted cube satisfies, for the actual output $y$,

```math
A(x)=M_B(x)\land[2r(x)+y(x)\ge 2c+1].                              \qquad (3)
```

When the marker is zero both sides vanish. When it is one the unfrozen circuit would see precisely the actual inputs. The sweep costs at most the number of removed NOTs. All uses of one complemented signal are frozen consistently. The outer circuit is positive in raw inputs and increasing rebuilt answers, hence increasing as a function of the panel.

On a decreasing sequence of boards mark a step when the history changes or, with the same history, the final word strictly falls. If the history changes $j$ times, its constant stretches number $`j+1`$. Within each there can be at most $`R-1`$ strict falls. Thus the number of marked steps is at most

```math
j+(j+1)(R-1)\le (C+1)R-1 .                                         \qquad (4)
```

Equivalently one can use $`(C-j_i)R+r_i`$ along the sequence after $`j_i`$ changes. This is a proof counter for the realized sequence. The circuit never has to evaluate it.

## Apply the positive comparison to each panel

Here is the precise dependency on the previous candidate. Use only [the rectangular positive comparison (13)–(14)](https://github.com/amcnamara/research-complexity/blob/38a541e1a396e5333806aa8996eca30b150e023b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-decode/induction.md#induction-statement), with its ordinary **globally increasing** supplied answers on the restricted cube. That argument uses the Hall closure method, including a new spread estimate beyond the reviewed one-shape theorem. No bounded-degree host lower bound is used.

For $`b=0`$ collapse all decoder gates into one positive decoder, keeping the optional initial layer, and set $`H'=1`$. Otherwise put $`H'=H`$. Let $D$ bound the number of nonfinal blocks on any path, including an optional source, so $`D\le H'`$. Allow a final identity block if needed. Define

```math
P=4\cdot 2^{2p}(4\cdot 2^b)^{H'-1},\qquad
s=\lceil n^{33/64}\rceil P,\qquad t=4(C+1)2^b .
```

The factor $P$ bounds the largest product of four times the word counts below the final comparison along any one path. Grant the initial source factor even when it is absent. Let $S$ be the maximum transformed description size with the [parent's factor of 20](https://github.com/amcnamara/research-complexity/blob/38a541e1a396e5333806aa8996eca30b150e023b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-decode/induction.md#circuits-and-the-charge), including observation and marker implementations and input ports. Sufficient inequalities for a contradiction are

```math
S\le n^{10^{-7-5D}k},\qquad
4(C+1)2^b P\le n^{19/50},\qquad D=O(\log n).                       \qquad (5)
```

By $`33/64+19/50\lt9/10`$ we have $`ts=o(n^{9/10})`$. Starting at the complete board, fix $t$ disjoint panels of $s$ rows in advance. At each step keep a uniform injection of the current panel into the available columns, deleting all other edges there and deleting the newly occupied columns from later rows. Every actual next board contains a permutation. The sequence is chosen independently of the circuit draw.

At a fixed step condition on the earlier assignments and a draw. Let $B$ be the current board. The remaining square has side $`m=n-is`$ after $i$ assignments, so $`m\ge n/2+D n^{91/100}`$ eventually. Vary only the current panel into all remaining columns. Every such board is below $B$. Compare a uniform injection on the panel with a negative restricting $k$ uniform panel rows to $`k-1`$ uniform remaining columns, leaving other panel rows full. The other actual rows are fixed as at $B$. These choices meet (13) at level $D$, with $`h=k`$ and the full inherited charge bounded by $P$. Thus

```math
\Pr[A(\text{injection})=1]-\Pr[A(\text{negative})=1]\lt1/12.         \qquad (6)
```

On an unmarked step with correct next answer, (3) accepts the actual next board when defined on the full ideal of $B$. The injection test leaves the later rows as at $B$, so it dominates that next board and is also accepted. On the test negative a one in (3) requires unchanged observations. There the rank is at most $c$, so the actual answer is one. This is an error, since the tested board is a subboard of an original Hall negative. The distinction between the full ideal for the domination argument and the single panel for (6) matters.

Average over draws and histories. The boards requiring correctness were chosen independently of the draw, even though the marker and comparison word were not. The chance of a marked step is greater than $`2/3-1/3-1/12=1/4`$ at each position. Summation contradicts (4). This proves (5) is impossible.

## The two prescribed scales

Suppose $`Hb+\log_2(1+C)\le(\log_2 n)/1000`$. The log of the second expression on the left of (5) is

```math
\log_2(1+C)+H'(b+2)+2p+2
\le 3(\log_2 n)/1000+2p+4.
```

For $`b\ge1`$ use $`b+2\le3b`$, and for $`b=0`$ use the collapse above. At $`n=L^{32}`$ we have $`2p\le(\log_2 n)/16`$. At $`n=N`$ we have $`2p=o(\log n)`$. Both give the required product inequality.

Also $`D\le1+(\log_2 n)/1000`$, so $`10^{-7-5D}k\ge10^{-12} k n^{-(\log_2 10)/200}`$. At the first scale this dominates $`\log_n S=O(L/\log_2 L)`$ because $`2-(32/200)\log_2 10\gt1`$. At the second it grows as a positive power of $n$ while $`\log_n S=O(1)`$. All of (5) follows, proving (1).

The new operation is the single local equality test on the **current ideal**, common to all levels. Charging a new history label at every boundary would multiply the observation cost by the number of stages. Counting all realized histories could cost much more still.

## Consequences and checks

[The bin construction and dropped hypotheses](controls.md) give the upper and adverse tests. [Rank compression](rank.md) separates the shortest possible width from width with polynomial-size positive thresholds. [One output](one.md) detects the price with one fall per chain. [Redesigning the history](observe.md) gives exact optima even when the observation circuit can be replaced entirely. [Checks](checks.md) record the proof dependencies, review targets, prior work and replay commands.
