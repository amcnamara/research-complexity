# Counting step records when the clock is removed

## The experiment

Fix one deterministic finite transition table. There is a semi-infinite binary work tape with one head writing the scanned bit and moving by at most one, and a one-way input with pauses and a persistent end marker. Both heads start at zero. Only an initial contiguous string of at most $a$ bits can vary with the catalogue and the parameters. All further cells start zero. Charge every step through one final answer. For a nonempty set $Y$ of binary words of length $N$, suppose the supplied histories are accepting. Set

```math
M=|Y|,\qquad U=2^N,\qquad h=\log_2 M,\qquad
s=1+h+\log_2 N,\qquad 1\le r\le M,\qquad J=\min(r^2,M).
```

A port at a cut gives the state, work position, input cursor and exposed input symbol. Record a step by both ports, observed symbols, write, moves and terminal action if any. An assembly must be one legal accepting history from the same start on one input, including actual work contents. For each of its steps choose a matching actual step occurrence in a supplied history. Choices may repeat and need not be in time order. The two rules on links are as follows.

* Consecutive replay steps need a reference cut matching their common port, unless the chosen occurrences are consecutive steps in order in one history.
* Consecutive replay visits to a physical cell need a reference cut holding the transferred bit there, with cursor in the closed interval between the intervening cuts, unless the chosen occurrences are consecutive visits to that cell in order in one history. In particular the cursor just after the earlier step is allowed.

Use independent witnesses from a pool of at most $r$ supplied histories per batch, with no bound on changes. The pool can be chosen after the replay. Batches for the constructions are determined by the cursor during the protected tests. Ordinary step donors can range throughout the supply. Exact closure means every assembly returns a supplied history. The tests below already apply to the conjunction of both rules, using just one pool over the whole run. They therefore also apply to either rule alone and to iterated closure.

In the **untimed** experiment there are no time labels. In the **step bin** experiment $L$ is a positive integer fixed before preparation. Number steps from zero. Require in addition that a step occurrence and the replay step have equal $`\lfloor t/L\rfloor`$. This changes admissible step donors. Reference cuts continue to use the port and cursor conditions above. A separate comparison deals with imposing bins on reference cuts too. In particular, $L=1$ on steps alone does not recover a timed restriction on links.

## Two distinct kinds of coverage

Write $T$ for the maximum number of steps on the catalogue and $H$ for its work extent, counting positions from zero through the largest reached inclusive. Then $`H\le T+1`$. Across this catalogue the numbers of distinct plain records and binned records are at most

```math
B_0=C(N+1)H,\qquad B_L=B_0(1+\lfloor T/L\rfloor). \qquad (1)
```

Fixing the work position and cursor leaves constantly many possibilities, since the motions determine the changes of both positions. Multiplicity contributes nothing. For untimed steps take $`B_L=B_0`$ and use the plain records for both counts.

Suppose a prospective replay has these two properties for a common preparation.

1. Every required step record, including its bin if present, occurs somewhere in the supply.
2. Its **plain** records are covered by the union of the plain records of at most $r$ supplied paths.

Then the replay is admissible if it is itself a legal accepting history. Choose supporting occurrences by the first property. After each replay step use, independently, an occurrence of its plain record from the pool in the second property. The cut immediately after this latter occurrence has exactly the common port including the newly exposed symbol. It also contains the bit just written in the correct physical cell with the required cursor. Thus the same cut can witness both the control link and the next cell transfer if needed. No timing assumption on the occurrence from the pool has entered. This works even when supporting steps come from unrelated histories and even when consecutive visits are far apart.

## Force a large record set

Apply the [replacement argument](../tape-window-switch/lower.md) at `b662246dc2d4147d957cd72e06741aca34567fe9`. For each preparation consider the class of all successful $M$-sets. Call a member replaceable if every deletion of one word is contained in some other member of the class. Within a class each nonreplaceable member can be assigned a distinct such deletion unique to it. Over all preparations the fraction of catalogues nonreplaceable for **any** successful preparation is at most

```math
\frac{2^{a+1}\binom{U}{M-1}}{\binom{U}{M}}
=\frac{2^{a+1}M}{U-M+1}. \qquad (2)
```

For a replaceable catalogue separate its columns into two groups.

* A column with a private step record has a record with no other owner in this catalogue, using the required bins if present. There are at most $`B_L`$ such columns.
* On the remaining columns, form the matrix of **plain** records against columns. This matrix must be $r$-disjunct. Indeed, if one column were covered by at most $r$ others, delete its word and use the replacement. All retained words have identical histories to their originals by determinism with a common start. The deleted path is still a legal accepting run of that machine. Since it had no private step, all its required step records occur on retained words, perhaps using far more than $r$ donors. Its plain records have the small cover. The two properties above give a legal assembly missing from the replacement, a contradiction.

The step and reference sets used here can be very different. Restricting both to the same $r$ paths would lose this argument. No equality of run lengths is needed.

The classical disjunct matrix bound for $m$ columns is at least $`\min\{m,\binom{r+2}{2}\}`$ rows, including the trivial case $m=0$. See [Shangguan and Ge, p. 2](https://arxiv.org/pdf/1501.03566v2#page=2) and [the earlier induction](../tape-window-switch/Bounds.lean). If every column has a private row, count them. Otherwise a column lacking one has at least $`r+1`$ rows since one other owner per row would cover it. Erasing that column and its rows leaves an $`(r-1)`$-disjunct matrix. At $`r=0`$ any column requires a row. This proves the bound by induction.

Thus either at least half the columns have private steps, or at least half remain in the disjunct matrix. For every successful preparation outside the exceptional set (2),

```math
\boxed{\quad B_0\ge J/2\quad\text{or}\quad B_L\ge M/2 .\quad} \qquad (3)
```

## Consequences

At $`h=\lfloor\sqrt N\rfloor`$ and $a=O(s)$, (2) is $`2^{-N+O(\sqrt N)}`$. In particular universality requires the following costs.

* Without time labels, $`H=\Omega(J/(N+1))`$ and $`T+1\ge H`$. Repeated traversals of a shorter tape cannot replace this extent.
* With step bins one must either use $`H=\Omega(J/(N+1))`$ or satisfy $`H(1+T/L)=\Omega(M/(N+1))`$. In the second case split at $`T=L`$. If $`T\le L`$, the extent alone is of order at least $`M/(N+1)`$. Otherwise $`T+1=\Omega(\sqrt{ML/(N+1)})`$. Combining gives

```math
T+1=\Omega\left(\min\left\{\frac{J}{N+1},
\sqrt{\frac{ML}{N+1}}\right\}\right). \qquad (4)
```

Since $`N=\Theta(s^2)`$ at this scale, (4) prices $`\min\{J,\sqrt{ML}\}`$ up to polynomial factors in $s$. Counting just the binned support of a small covering set would give only $`\min\{J,\sqrt{JL}\}`$ to this precision. The independent use of two covers explains the stronger conclusion.
