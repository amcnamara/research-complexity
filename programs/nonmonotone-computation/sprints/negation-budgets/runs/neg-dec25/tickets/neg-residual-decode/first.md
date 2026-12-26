# One shared decoder NOT

Use binary AND and OR and unary NOT gates, all paid including input negations. Allow arbitrary sharing and depth. Inputs, wires and constants are free. There are $`n^2`$ independent board bits. For $`k\to\infty`$ with $`k\le n^{1/16}`$, the positive tests are all permutations. Each negative $`H(U,V)`$ contains every edge except $`U\times([n]\setminus V)`$, where $U$ has $k$ rows and $V$ has $`k-1`$ columns. This is the [reviewed one-shape Hall comparison](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md).

Define $`L=\lfloor\log_2 N\rfloor`$ and $`p=d=\lfloor\log_2 L\rfloor`$. Work where $`\log(nN)=o(k\log n)`$. The quadratic source is a total increasing bit essential on its $N$ independent inputs with at most $`N^2`$ gates and $`2p`$ NOTs. Give a polynomial-size decoder all raw edges and polynomially many increasing auxiliary answers, each with its own such source under positive preprocessing. Polynomial in this note means polynomial in $`nN`$. The following arguments allow **any** increasing auxiliary function of the board with an exact polynomial-size circuit and at most $`2p`$ NOTs in its entire cone. The decoder's own NOT count is $b$. No sparse host is used.

## The promise changes at one

At $`b=0`$ even the promise alone is excluded by the [positive decoder argument](https://github.com/amcnamara/research-complexity/blob/bd80e350219281af35ee57a924a27eae6c8fc5b8/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-schedule/decoder.md), a candidate extension of the reviewed comparison. At $`b=1`$ compute the positive threshold $`[|x|\ge n+1]`$ and negate it once. Every permutation has weight $n$. Every negative has weight $`w=n^2-k(n-k+1)\gt n`$ eventually. This solves the promise exactly without auxiliary answers. The threshold has a binary positive counting table of polynomial size. The shared NOT can act on an internal wire.

There are even one-sided variants.

* For acceptance of every permutation and rejection of every **subboard** of every negative, test weight exactly $n$ and require an incident edge at every vertex. Use $`[|x|\ge n]\land\neg[|x|\ge n+1]`$ for the weight test. Only permutations pass.
* For acceptance of every **superboard** of any permutation and rejection on the specified negatives only, accept all weights other than $w$ and evaluate matching at $w$. Form the OR of $`\neg[|x|\ge w]`$, $`[|x|\ge w+1]`$ and a positive implementation correct on weight $w$. Such an implementation exists by [the single-layer construction](https://arxiv.org/pdf/2612.00464v1#page=10). In an ordinary polynomial-size matching circuit carry both signs at every gate, swapping them at NOT and using De Morgan at binary gates. Supply the negative sign of edge $e$ by the positive test $`[\sum_{j\ne e} x_j\ge w]`$, valid at that weight.

The first output falls above a permutation. The second can fall on reaching a negative. Both tests stay polynomial. The two closures imposed **together** below already suffice for the lower bound. A total increasing separator necessarily meets both.

## A first bound directly from the earlier estimates

Even without changing the closure exponent, the earlier candidate already excludes $`2^b\le n^{10^{-7}}/16`$ for both closures together. This includes one shared decoder NOT. The argument also permits a finite input-independent law with per-draw budgets and success at least $`2/3`$ at each required board. The auxiliary bits in each draw must be increasing on the full cube. The final output of a draw may be arbitrary.

Fix $`h=\lfloor k/2\rfloor`$ and $`a=k-h`$. First pair $a$ anchor rows to distinct columns and leave them with just their paired edges. Put $`s=\lceil n^{1-10^{-7}}\rceil`$ and $`t=\lfloor n^{10^{-7}}/4\rfloor`$. There is room for $t$ successive panels of $s$ rows. Keep the unassigned square complete and assign each panel to a uniform injection into the remaining columns, deleting the occupied columns from later rows. Every current square has side $`n/2\le m\le n`$ and $`h\le m^{1/16}`$. Each actual next board contains a permutation.

### Reusing a positive comparison on a panel

Fix one history and one draw. Let $A$ be any polynomial-size positive decoder with the allowed restricted auxiliary answers on the current $s$ rows into the $m$ remaining columns. Extend its domain by ignoring all other rows of an $`m\times m`$ square. Put $`P_+`$ uniform on injections on this panel. Put $`P_-`$ on its restriction of $`H(U,V)`$ using uniform sets of $`h,h-1`$ vertices in the panel and **all** remaining columns respectively. Then

```math
P_+[A=1]-P_-[A=1]\lt 1/12.                                         \qquad (1)
```

Indeed $`\log(nN)=o(h\log m)`$ and $`2^{2p}\le L^2=o(m^{33/256})`$. The latter follows from $`k^2\le n^{1/8}`$ and $`1/8\lt33/256`$. Thus all polynomial caps fit [the earlier decoder estimates](https://github.com/amcnamara/research-complexity/blob/bd80e350219281af35ee57a924a27eae6c8fc5b8/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-schedule/decoder.md#what-happens-at-a-negative) at side $m$ and shape $h$. Restrictions by constants and ignored positions preserve the required implementations. For a full uniform negative in that proof, with $`G=m^{o(h)}`$ ordinary nodes including sources, the bad probability is at most

```math
2G m^{-\lceil10^{-6}h\rceil/5}+Gm^{-10^{-6}h}
\le m^{-(2\cdot10^{-7}-o(1))h}.
```

The probability that $U$ stays in the specified panel is at least $`((s-h)/m)^h\ge m^{-(10^{-7}+o(1))h}`$. Conditioning on this event leaves bad probability $`o(1)`$. We conditioned only the **failure estimate**. To transfer good zero leaves to the positive side, match all but one random row of $U$ uniformly onto $V$, then complete uniformly. Conditional on the chosen rows, their images are uniform distinct columns, so the full permutation is uniform even under the panel condition. The [dummy-column loss](https://github.com/amcnamara/research-complexity/blob/bd80e350219281af35ee57a924a27eae6c8fc5b8/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-schedule/panels.md#the-comparison) is at most $`D/(h-2D)`$ for $`D\lt2\cdot10^{-6}h`$. With [the original positive error (13)](https://github.com/amcnamara/research-complexity/blob/bd80e350219281af35ee57a924a27eae6c8fc5b8/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-schedule/decoder.md#labels-on-additional-inputs) this gives (1). Directly conditioning a constant difference between acceptance probabilities would not give (1).

### Freezing only the decoder

Use [the transcript cut](https://github.com/amcnamara/research-complexity/blob/bd80e350219281af35ee57a924a27eae6c8fc5b8/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-schedule/panels.md#successive-assignments) on the decoder alone, regarding its auxiliary answers as separate inputs. Record the inputs to its NOT gates in topological order. The word is nondecreasing lexicographically as the board increases, because each supplied answer is increasing. Write $R$ for its rank among attained words from zero and $y$ for the output. At the current rank $c$, the odd comparison $`[2R+y\ge 2c+1]`$ is a positive decoder of size linear in the old decoder plus one. Freeze each NOT output to the complement of the corresponding word bit. Starting at the frozen output, sweep backward through the word, using OR with the frozen NOT input for a zero bit and AND for a one bit. The first disagreement decides, and complete agreement passes the output. All consumers of the same wire use the same frozen value.

Vary the current panel alone for this comparison. A deficient panel test lies below the current board and is contained in a negative obtained by adjoining the anchor pairs to its deficient and allowed sets. If the odd comparison accepts, the draw errs there. The test injection leaves later rows complete on the old free columns. It dominates the actual next board. When the rank stays fixed and the next answer is correct, the comparison passes the injection by positivity in the raw bits and increasing answers.

Average (1) over the independent histories and the draw. At every step the probability of a strict fall is greater than $`2/3-1/3-1/12=1/4`$. No rank can fall more than $`2^b-1`$ times. Thus $`2^b-1\gt t/4`$, excluding the stated range. In particular no inference about a total increasing computation follows from the cheap promise separator.

This first argument spends the entire exponential margin of the earlier bad-set estimate on confining one shore. It does not by itself reach $`b=2p`$ uniformly at the prescribed scale. The next test is to retain spread inside nested row sets.
