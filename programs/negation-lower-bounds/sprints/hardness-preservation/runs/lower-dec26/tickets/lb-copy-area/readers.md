# What changes for signed comparison circuits

Use binary logarithms. Write $s$ for total gate count and $q$ for the cap on genuine NOTs, including on raw inputs. Take a shared nonuniform DAG of unrestricted depth. Charge every gate once, including every nested comparison. Wires, fan-out, constants and descriptions are free. An ordinary positive gate is increasing on a finite list of Boolean positions, zero below weight $a$ and one above $`a+d`$ for an integer $a$ of its own. Positions count with multiplicity. Binary AND and OR are available. Require one correct answer $`F_h`$ on the entire slot cube. The same lower implications apply to finite input-independent mixtures with caps on each draw and pointwise success at least $`2/3`$.

## Reviewed baseline retained

[CHECK at d01d2589](https://github.com/amcnamara/research-complexity/blob/d01d25898d7fe809037b934fecd1343c11f7f01c/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-signed/review.md) confirms [the earlier packing (8)](https://github.com/amcnamara/research-complexity/blob/6cdd841b892771762b6a9fe07eafe85f7fbde3e1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-signed/seeds.md) and [signed implication (9)](https://github.com/amcnamara/research-complexity/blob/6cdd841b892771762b6a9fe07eafe85f7fbde3e1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-signed/signed.md) at `6cdd841b` for ordinary repeated lists under the deterministic case of [the exact positive bound (18)](https://github.com/amcnamara/research-complexity/blob/eee7aa28dc27d37e6f90f2fbe83a5ec84920aa05/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-arity/result.md#the-quantifiers). That premise applies to sufficiently large smaller sides $b$ of this same sequence, with $`\log(S+2)\ge\alpha b`$ for positive size $S$ and $`d\le\delta b`$. It has its own [review](https://github.com/amcnamara/research-complexity/blob/ce90c4963949c0cfc1a4a567bc6e05d23b1236ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-arity/review.md). The older packing gives $`b=\Theta(h/(t\log^{17/16}(t+2)))`$. Put

```math
x=h/2^q,\qquad H_{\rm old}=\frac{x}{(q+1)^{17/16}} .
```

The reviewed signed claim gives $`\log(s+2)=\Omega(H_{\rm old})`$ for $`H_{\rm old}`$ sufficiently large and $`d\le\epsilon H_{\rm old}`$. The verdict does not cover weighted gates, the new necessary or sufficient area bounds, or their applications below.

## New deduction conditional on the construction

Set

```math
H_{\rm area}=\frac{x}{\log(2+x)},\qquad
H=\max\{H_{\rm old},H_{\rm area}\}
=\frac{x}{\min\{(q+1)^{17/16},\log(2+x)\}} .
```

For suitably small $`\epsilon\gt0`$ and sufficiently large $H$ we obtain

```math
d\le\epsilon H\quad\Longrightarrow\quad
\log(s+2)=\Omega(H).
\qquad (16)
```

When $`H_{\rm old}`$ is larger, use the reviewed implication unchanged. Otherwise take $`t=12\cdot2^q`$ and $`b=\lfloor c_0 H_{\rm area}\rfloor`$ for a sufficiently small constant $`c_0\gt0`$. Indeed $`tb\log b\le12c_0 h`$, so [the new restriction (14)](upper.md) supplies all $t$ independent smaller **whole** cubes before circuits or coins are chosen. This is the only change to the signed argument. For clarity, its remaining steps are as follows.

1. For each draw, record the inputs to its NOTs in topological order as the digits of a binary rank, first digit most significant. The rank is monotone by the first differing input with all earlier NOTs fixed. Start the free blocks at all ones. Whenever a winning replacement in the next block decreases the rank with probability greater than $`1/12`$, make that same change for all draws. The answer stays one and expected rank drops by more than $`1/12`$. The initial rank is below $`2^q`$, so there is a block where no winning input has larger drop probability.
2. Vary just this block. For each draw freeze NOT outputs at the previous common input. Starting from the frozen output, fold backwards over the retained inputs to the NOTs, using AND for a recorded one and OR for a zero. On a rank drop the first changed digit forces zero, independently of later frozen signals. On equality the original output survives. There is no rise. Thus a losing word has success at least $`2/3`$, and a winning word has success at least $`7/12`$.
3. Each fold charges only the actual removed gates. A majority of $`O(b+1)`$ independent votes has error below $`2^{-3b}`$ at each word by the bounded independent trials inequality. Fixing the votes by a union bound gives a deterministic positive circuit on the smaller cube of size $`O((b+1)(s+1))`$, including a span-zero majority. Apply the exact positive premise and absorb $`O(\log(b+2))`$. This last factor depends on the surviving side alone.

The argument starts from an arbitrary redesigned circuit. No condition is placed on how NOTs depend on earlier NOTs.

## The two budgets

Use the [order-and-range experiment](https://github.com/amcnamara/research-complexity/blob/6cdd841b892771762b6a9fe07eafe85f7fbde3e1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-signed/recovery.md). Let $`N=\binom v2`$, $`h\le\lfloor v/24\rfloor`$, and use either native ceiling HALF-CLIQUE on $`M=N`$ bits or the fixed K3 on $`M=\Theta(N)`$ bits exposing this root. A supplied increasing rank $`R_0`$ has at most the range $`0,\ldots,2^Q-1`$. For the fixed ambient output $F$ the reader gets comparisons of $`2R_0+F`$ to integer thresholds on arbitrary previous Boolean signals. Design after seeing $`R_0`$. The reader's own budget $q$ remains separate from $Q$.

Take $`D=\lfloor M/2^Q\rfloor`$, $`R_0(X)=\lfloor |X|/(D+1)\rfloor`$. This fits because $`2^Q(D+1)\gt M`$. Each comparison is an increasing table of span at most $D$ on its formal input list. This statement remains valid when its incoming signals are signed. Consequently for $`H/\log N\to\infty`$,

```math
Q\ge\log(N/h)+q+
\log\min\{(q+1)^{17/16},\log(2+x)\}+C_1
\qquad (17)
```

for a large enough absolute $`C_1`$ defeats guaranteed polynomial recovery. It makes $`D\le\epsilon H`$ and (16) applies to the adverse rank. The [earlier sufficient region](https://github.com/amcnamara/research-complexity/blob/6cdd841b892771762b6a9fe07eafe85f7fbde3e1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-signed/recovery.md#a-rank-interval-sufficient-for-every-reader-design-problem) remains $`Q\le\log(N/h)+q-C_2`$ for a suitable constant $`C_2`$ and $`q=O(\log N)`$. It uses the selector and a binary search that charges one reader NOT per level. Those recovery statements are separate from the signed review.

For logarithmic span $`D=O(\log N)`$, an explicit new sufficient condition for failure is

```math
\frac{x}{\log N\log\log N}\longrightarrow\infty .
\qquad (18)
```

Indeed for $`L=\log N`$, $`x=L\log L\cdot y`$ with $`y\to\infty`$ gives $`x/(L\log(2+x))\to\infty`$, since $`\log(2+x)=O(\log L+\log y)`$. Equivalently one can take $`q\le\log(h/L)-\log\log L-\omega(1)`$ when nonnegative. For example at $`h=\lfloor v/24\rfloor`$ and $`q=\lfloor\log(h/(L(\log L)^2))\rfloor`$, $`H_{\rm area}/L=\Theta(\log L)`$ while $`H_{\rm old}/L`$ tends to zero. The earlier bound remains useful when the number of copies is small.

## Where this extraction stops

Suppose $`h=N^{\Theta(1)}`$ within the selector regime and $`x=O(L\log L)`$. A restriction to $`t=\Omega(2^q)`$ independent whole designated seeds of common side $b$ has $`b=O(L)`$ by (7). First $`b=O(x)`$ by the raw slot count. For growing $b$, $`(\log b)^2=o(\log h)`$, so $`b\log b=O(L\log L)`$, implying the assertion. Bounded $b$ already satisfies it. Even a stock of unequal sides cannot have $`\Omega(2^q)`$ members all of size $`\omega(L)`$, by the summed version of (7) or by applying it to the smallest half by size after discarding sides above a large constant times $x$.

Each such logarithmic common side has a positive DNF listing at most $`3^b`$ matchings and costing $`O((b+1)3^b)`$, polynomial in $N$. Thus the single-block route requiring that many independent whole hard seeds under arbitrary pins cannot exclude every polynomial here. This obstruction already occurs near $`h/2^q\asymp\log N`$. It does not provide a recovery circuit in that gap. Reusing variables, supplying general positive preprocessing, recovering a different hard function, exploiting a common small implementation of the supplied rank and answer, or using collective obligations on the same circuit requires other arguments. The ordinary NOT lower budgets for actual HC and K3 are unchanged.
