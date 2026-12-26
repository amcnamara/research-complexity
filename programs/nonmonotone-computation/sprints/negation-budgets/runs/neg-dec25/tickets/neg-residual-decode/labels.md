# Closure with fewer minimal extensions

The [one-NOT test](first.md) leaves a width loss from conditioning on an entire rare panel. To reuse the argument inside another decoder, we will use small zero labels **inside** the panel. This note reproves the needed estimates with a different spread parameter. The change is outside the [earlier review](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md). The [original proof](https://github.com/amcnamara/research-complexity/blob/9cfcb06b00ddaf331d80cb61cdf6ba888d435c12/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-hall/separator.md) supplies the method. No external matching lower bound enters.

Use $`k\to\infty`$, $`k\le n^{1/16}`$, width $`w=\lfloor k/2\rfloor`$ and

```math
\sigma=n^{5/4},\qquad \epsilon=n^{-10w},\qquad s_0=\lceil n^{33/64}\rceil.
```

The exponent in $`\sigma`$ was $`3/2`$ before. The smaller value will allow row sets of size $`s_0`$ and leave room to nest them.

## Permutation estimate

On two shores of common size $`n/3\le M\le n`$, suppose $Z$ is a random matching of fixed size $`1\le v\le w`$ with

```math
\Pr[D\subseteq Z]\le \sigma^{-|D|}
```

for every nonempty matching $D$. Then the probability a uniform permutation contains a member of its support is greater than $`1-\epsilon`$.

Pair uniform independent orderings of the two shores. Read $`B=\lceil40w\ln n\rceil`$ consecutive groups of $`L=\lfloor M/(32wB)\rfloor`$ pairs. The probability $a_i$ that vertex $i$ is touched by $Z$ is at most $`M/\sigma\le n^{-1/4}`$ by summing over possible incident edges. These probabilities sum to $`2v`$. Let $W$ be their sum on the union of all exposed vertices. Any specified $j$ vertices are exposed with probability at most $`(BL/M)^j`$ by the two falling-factorial bounds. Expand the exponential moment as a product of one plus a nonnegative multiple of each exposure indicator and use $`e^x-1\le(e-1)x`$ on $`[0,1]`$. Thus

```math
\mathbb E\exp(n^{1/4}W)
\le \exp\left((e-1)n^{1/4}\,2v BL/M\right)
\le \exp\left((e-1)n^{1/4}/16\right).
```

The probability $`W\ge1/2`$ is at most $`\exp(-n^{1/4}/3)`$.

Condition before a group on any past with exposed weight below $`1/2`$. Remove all matchings touching exposed vertices from the law of $Z$ and normalize. The remaining law $`\nu`$ has the spread bound with an extra factor two. Let $b$ be the remaining side, $`M-BL\le b\le M`$. A fixed $i$-matching in the remainder lies in this group with probability $`p_i=(L)_i/(b)_i^2`$, using falling factorials. The $`\nu`$-mass $X$ contained in this group has mean $`p_v`$. For two independent samples from $`\nu`$, the probability of at least $j$ shared edges is at most $`2\binom{v}{j}\sigma^{-j}`$ for $j$ positive, by conditioning on the first sample. A conflict gives zero joint contribution. If compatible with exactly $j$ shared edges the contribution is $`p_{2v-j}`$. Uniformly,

```math
\frac{p_{2v-j}}{p_v^2}\le (1+o(1))(b^2/L)^j,\qquad
\frac{w^2}{L}=o(1),\qquad
\frac{wn^2}{L\sigma}=O(n^{-1/16}\ln n)=o(1).                        \qquad (2)
```

Indeed $`L=\Omega(n/(w^2\ln n))`$ and $`(a)_i/a^i\ge1-i(i-1)/(2a)`$ for $`a=L,b`$ and $`i\le2w`$. The last estimate in (2) uses $`w^3\le n^{3/16}`$. Thus $`\mathbb E X^2/p_v^2\le(1+o(1))(1+2((1+n^2/(L\sigma))^v-1))=1+o(1)`$. A hit has conditional probability at least half. Iterating while the past weight stays below half bounds the total miss probability by $`2^{-B}+\exp(-n^{1/4}/3)\lt\epsilon`$. This proves the estimate with the new spread parameter.

## Zero labels and closure

Work on a square of side $`n/2\le m\le n`$. Only $r$ designated rows are read, where $`s_0\le r\le m`$. Take positive inputs from uniform injections on those rows, equivalently restrictions of uniform full permutations. A label is an upward closed family of partial matchings of size at most $w$ on the **whole** square. It represents a permutation when some member is contained in it.

Close a label by inserting an absent record $P$ of allowed size and its legal supersets whenever a uniform permutation extending $P$ is represented with probability greater than $`1-\epsilon`$. Repeat to stability. This enlarges the represented set by measure at most $`n^{3w}\epsilon=n^{-7w}`$ per label, counting possible inserted records.

For a closed label the number of inclusion-minimal extensions of a record $P$ by $a$ pairs is at most $`\sigma^a`$. Indeed if their family $`\mathcal A`$ had size larger, choose an inclusion-maximal set $D$ with at least $`|\mathcal A|\sigma^{-|D|}`$ members containing it. Such a set exists since the empty set qualifies. Then $`|D|\lt a`$ by the strict size assumption. Removing $D$ from the uniform law on those members gives precisely the spread bound above, by maximality. Apply the permutation estimate on the free vertices after $`P\cup D`$, still of side at least $`n/3`$. Closure would put $`P\cup D`$ in the label, contradicting minimality.

Use labels for zero. At a raw input $`x_{ij}`$ start with records pairing row $i$ away from column $j$. Zero gets all records and one gets none. Use union at AND and intersection at OR. Additional input labels may be generated by records $J$ which force zero except on a set of small permutation measure. Always insert legal supersets and close. A union bound over the initial errors and the closure losses gives

```math
\Pr[\text{output label represents the permutation}]
\le\Pr[\text{output is zero}]+G n^{-7w}+\sum_J\Pr[J\subseteq\pi,\ \text{its input is one}].              \qquad (3)
```

Here $`\pi`$ is uniform on full permutations and $G$ counts nodes including inputs. The sum includes all generating records at all additional inputs. Outside the exceptional sets induction through the positive DAG gives the implication from representation to zero. This uses each node once regardless of sharing.

## Trees on a rectangle

A negative on the read rows confines a uniform $h$-set $U$ of them to a uniform $`(h-1)`$-set $V$ of all columns, independently. Other read rows are full. Use $`k/2\le h\le k`$. For a positive integer $l$, stop unsuccessfully at cumulative proposed size at least $l$. Write $`D=2(l-1)`$ and assume $`3D\le w`$, $`3D\lt h-1`$.

Use [the reviewed adaptive tree](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md#adaptive-paths-by-fixing-positions-first). Start with no pairs. Resolve at a member or when no extension inside $`U\times V`$ is a member. Otherwise propose a minimal extension inside these shores and, unless the stopping size has been reached, ask for partners of all its endpoints, skipping those already paired. Use fixed tie breaking and branch over every unused opposite partner. Skip an endpoint only if its pairing is already in the current record. All resolved paths have depth at most $D$.

With $G$ labels, failure of any tree has probability at most

```math
G\sum_{j\ge l}
\left(\frac{18 k^4\sigma}{rm}\right)^j
\le 2G n^{-l/100}.                                                   \qquad (4)
```

Indeed a proposed extension of size $a$ is also globally minimal since every subset is on the same shores. Its endpoints are fresh, as all earlier vertices have been paired. Charge $`h/r`$ and $`h/m`$ for the first appearance of a row and column. The product upper bounds containment by sampling without replacement. Each query has total continuation weight at most $`2h+1`$, counting a skip, already named choices and fresh choices. Thus the sum at one proposal is at most $`\sigma^a(h/r)^a(h/m)^a(2h+1)^{2a}`$. This counts even the last unanswered proposal. Counting compositions of total size $j$ costs at most $`2^j`$. The multiplier in (4) is at most $`36n^{-1/64}\le n^{-1/100}`$ eventually. This counts possible paths before sampling and avoids conditional independence assumptions.

On successful shores, suppose every zero additional input has only membership leaves. The conclusion extends to every zero in the positive circuit. At an absent raw edge the row lies in $U$ and the column outside $V$. A nonmember leaf can pair that row away from the column if necessary, contradicting resolution. At a zero AND use a zero child and at a zero OR both. Starting with a putative nonmember parent leaf, run those child trees with a common partial matching, answering consistently at repeated vertices and choosing unused partners otherwise. At most $`3D`$ pairs are needed. The common extension lies in the parent label by upward closure and the binary rule, again impossible.

Finally match all but one uniform row of $U$ onto $V$ uniformly and complete uniformly. The permutation law is uniform, since all columns were available. An output tree with only membership leaves finds a member inside this partial matching except with probability at most $`D/(h-2D)`$. Add a dummy column and expose a uniform bijection only as queried. At each new row question the dummy has conditional probability at most $`1/(h-2D)`$ of being met. This is the [common completion argument](https://github.com/amcnamara/research-complexity/blob/350ce60dbef541bbb1dc06f3e02ff2c0664c69f5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-subgraphs/review.md#the-same-completion-across-many-wires). When using this estimate, charge bad shores separately and take the permutation marginal over **all** shores.
