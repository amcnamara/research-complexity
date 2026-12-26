# When one comparison covers logarithmically many middle layers

**An extra premise on the one-NOT laws.** Use the classes in [the fixed-margin comparison](universal.md#decision) and the [pointwise gate model](calibration.md). For a draw write $g(x)$ for the input of its only NOT, taking zero if absent, and $y(x)$ for the answer. For an internal circuit take a draw by freezing its fair inputs. Define

```math
G(x)=\mathbb E g(x),\qquad Q(x)=\mathbb E(g(x)+y(x)).
```

Both functions are nondecreasing. In fact $g$ is positive and $g+y$ counts the two odd cuts of the one-NOT score. If $y$ has low and high cofactors $A,D$ in the NOT output, those cuts are $`g\lor D`$ and $`g\land A`$.

Let $I$ consist of the weights from $`\lceil3N/8\rceil`$ through $`\lfloor5N/8\rfloor`$. At each $`j\in I`$ compare **all** yes words of weight at least $j$ to **all** no words of weight at most $j$. A word can belong to several comparisons. Set

```math
\begin{aligned}
d_j&=\max\bigl(\{0\}\cup\{G(z)-G(x): f(z)=0,\ |z|\le j\le |x|,\ f(x)=1\}\bigr),\\[0pt]
l_j&=\max\bigl(\{0\}\cup\{Q(z):f(z)=0,\ |z|\le j\}\bigr),\\[0pt]
u_j&=\min\bigl(\{2\}\cup\{Q(x):f(x)=1,\ |x|\ge j\}\bigr).
\end{aligned}
```

For guaranteed signed advantage $`\gamma\gt0`$, the output probabilities on each pair differ by at least $`\gamma`$. The defaults also respect this comparison when a side is empty, since $`0\le g\le1`$. Thus, writing $`t_+=\max(0,t)`$,

```math
\Sigma=\sum_{j\in I}(u_j-l_j)_+
\ \ge\ \sum_{j\in I}(\gamma-d_j)_+. \qquad (8)
```

**Equivalent universal tests.** Take fixed $`\lambda\gt0`$. In the last two assertions it suffices to use one $`V_{a,k}`$ with $`a\gt1`$, and one may instead use all ordinary polynomial sources with a degree per fixed source exponent.

* **Middle layers.** For some fixed $`\alpha\gt0`$, every increasing bit of ordinary size at most $m$ on $m$ bits admits one polynomial-size positive circuit agreeing on $`\lfloor\alpha\log_2 m\rfloor`$ consecutive weights starting at $m/2$, at all large multiples of four. One exponent works for this class. This is [the normalized question](https://github.com/amcnamara/research-complexity/blob/c57e8ecd89d21cdb7e7681a17c0ed6bd29b9e0f9/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-margin/layers.md#what-would-be-obstructed) from [Fathi, p. 240](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=240).
* **Guard test.** At every large $N$, each eligible source admits a polynomial-mean external law with one NOT per draw, signed advantage $`\gamma=\lambda\log_2 N/N`$ or better, and right side of (8) at least $`\eta\log_2 N`$ for some common $`\eta\gt0`$.
* **Comparison test.** The same assertion requiring only $`\Sigma\ge\eta\log_2 N`$.

The equivalence also holds with an internal circuit and logarithmically many fair inputs in both tests. This is an existence requirement on the **same** law for all inputs. One simple sufficient guard test is that, on a positive fraction of the layers in $I$, the maximum minus minimum of $G$ within the layer is at most $`(1-\epsilon)\gamma`$ for fixed $`\epsilon\gt0`$. Indeed, raise the no word and lower the yes word to that layer. The labels may change, but $G$ is nondecreasing.

## Extracting one positive comparison

Suppose $`\Sigma\gt0`$. Sample a list of $`J=O((N+1)(|I|/\Sigma)^2)`$ draws so that the average of $g+y$ differs from $Q$ by at most $`\delta=\Sigma/(4|I|)`$ simultaneously at all words and total list cost is at most $4J(s+1)$ for mean gate cost $s$. This uses the bounded independent sum inequality on $[0,2]$, a union bound over $`2^N`$ words and Markov's inequality as in [the mean-size argument](calibration.md#external-mean-to-exact). The list size is polynomial for either test. No computation of the extrema by the circuit is required.

For the integer count on this list let $`L_j,U_j`$ be the analogous extrema, with defaults zero and $2J$. Then

```math
\sum_{j\in I}(U_j-L_j)_+\ \ge\ J(\Sigma-2|I|\delta)=J\Sigma/2.
```

Each weight contributes one incidence for every threshold $`L_j\lt t\le U_j`$. There are only $2J$ possible positive thresholds, so one hits at least $`\Sigma/4`$ weights. At the **first** hit every yes word of that weight or higher passes. At the **last** hit every no word of that weight or lower fails. Thus the full intervening span is correct. Counting the $2J$ positive cuts costs $`O(J(s+1)+J^2)`$ gates including their construction. This proof uses only the comparison gap in (8).

To locate the span at the desired middle weights, pad a nonconstant linear source on $m$ bits to $`N=m^b`$ for a fixed sufficiently large integer $b$. Use the essentiality guard of [the source transfer](universal.md#transferring-the-advantage-directly) with just one copy. The weight-score implementation costs $`O(m^3)+N`$ gates with at most $`\lceil\log_2(m+1)\rceil`$ NOTs. For $`b\ge2`$ and $`ba\gt3`$ it fits $`V_{a,k}`$ eventually. After extraction fix the guard low and exactly $j-m/2$ spare inputs high, where $j$ is the first hit. This is feasible throughout $I$. The resulting positive circuit works from $m/2$ for at least $`\eta\log_2 N/4`$ consecutive weights, truncating to the available range if needed. It has polynomial cost in $m$. Constants need no padding. This proves the middle-layer conclusion.

## From common bands to one law

Conversely, the middle assertion supplies polynomial positive agreement for every interval of at most $`C\log_2 N`$ weights with every fixed $C$, at each fixed ordinary degree. Pad to a multiple of four at least $4N$, the ordinary gate size and $`N^{1+C/\alpha}`$. Ignore all fresh bits in the source, then restrict a suitable number high to shift the start of the desired interval to the middle. This costs a polynomial with constants depending on $`C,\alpha`$ and the source degree.

Pick a fixed $c$ with $`2^{c-1}\ge\lambda`$. Use $`K_c=2^{p_c}`$, and partition positive weights into intervals of length $`\lceil N/K_c\rceil`$ and a possible short last interval. Assign zero to the first interval too. These lengths are $`O_c(\log N)`$ by (6). The block index $v$ starting at zero gives positive cuts of $2v+f$ by using a threshold above each block, masking a positive agreement circuit to start at the block's left endpoint, and ORing the two. For nonconstant increasing $f$ this also works at zero using the lower threshold one. The even cuts are weight tests. Constant functions are immediate.

Use [the one-NOT implementation (2)](calibration.md#exact-to-internal) at $`H=2K_c,w=2`$. It gives signed advantage $`1/K_c\ge\gamma`$ and $`G=v/K_c`$. This guard mean is a nondecreasing function of weight alone, so $`d_j=0`$ everywhere. The right side of (8) is $`|I|\gamma=\Omega_\lambda(\log N)`$. This proves the strongest version with internal coins. It recovers [the earlier adaptive-rank criterion](https://github.com/amcnamara/research-complexity/blob/c57e8ecd89d21cdb7e7681a17c0ed6bd29b9e0f9/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-margin/layers.md#a-sufficient-and-necessary-test-allowing-adaptive-ranks) on the law side while allowing fractional gaps.

## A successful law can lose every comparison

There is a transformation on **any** internal one-NOT solution with output probability $P$ and guard mean $G$ that costs only a constant number of gates and six new fair bits. Choose any input bit $z$. Use a fair circuit $`D=(a\land z)\lor(b\land\neg z)`$ with independent coins $a,b$, guard $z$ and answer probability $1/2$.

To mix two such circuits with guards $`g_1,g_2`$ and positive formal answers $`H_1,H_2`$, use independent fresh fair bits $u,v$. Set

```math
g=uv\lor ug_1\lor vg_2,\qquad
y=uv\lor uH_1(\neg g)\lor vH_2(\neg g).
```

Juxtaposition denotes AND. The result uses one shared NOT. At selector words $00,11$ both guard and output equal zero and one respectively. At $10,01$ they are the corresponding original values. The new mean of either bit is one quarter of one plus the sum of its two old means. Mix with $D$ twice. The two uses of $D$ may read the same $a,b$, since a selector reaches at most one of them and both selectors are independent of those coins. Thus

```math
G'=(5+G+5z)/16,\qquad P'=1/2+(P-1/2)/16 . \qquad (9)
```

Signed advantage is divided by sixteen. The NOT is pivotal on a positive fraction of coin restrictions. With outer selector choosing $D$ and $a=0,b=1$, the output is $`\neg z`$.

Whenever a no word with $z=1$ and a yes word with $z=0$ occur at the same weight, the former has guard mean larger by at least $4/16$. The output probabilities can differ by at most $1/16$. Hence the two contributions in (8) are **both zero** there. This happens on every layer in $I$ for an arbitrary padded nonconstant core with the essentiality guard off, taking $z$ as a spare input and adjusting other spare bits. It also holds without padding for the increasing all-essential bit $`x_1\lor\bigwedge_{i=2}^N x_i`$ with $`z=x_2`$ at all large $N$. For this last bit use [the switch (2)](calibration.md#exact-to-internal) on rank zero with $`H=2K_c,w=32`$ for large $N$. Start at advantage $`16/K_c`$ and finish at $`1/K_c`$. The resulting advantage is still of order $`\log N/N`$.

Thus even an internally charged, genuinely used single NOT does not force (8) to be large for the law supplied. This example leaves open whether **existence** of unrestricted laws for all sources implies existence of other laws satisfying the guard test. It rules out reading off that conclusion from pointwise advantage alone on the supplied witnesses.
