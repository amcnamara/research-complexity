# How many gate values must a signed proof see?

**TRANSFER · [reuse](../../../../../../OBLIGATIONS.md) · candidate counterexample.** A small circuit after deleting the last NOT does **not** force a cheap signed list of raw certificates. This already fails for a total increasing bit computed by a read-once positive formula. There is a quantitative substitute. If a signed list is cheap, sufficiently many intermediate values must be visible to it, or their joint value must change sufficiently often on a chain. These restrictions concern the translation. The underlying decision bit stays easy.

**Attribution.** [The earlier single-output projection](https://github.com/amcnamara/research-complexity/blob/7b27e624edb64455af28eb99bcdfb189abcd9ac7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-share/projection.md#the-tournament-control-and-its-limitation) already gives the independent-arc bit, the three-bank restriction and the two exact costs without helpers. I found this overlap after deriving the test. The quantitative question here concerns a bounded number of common visible bits with a joint NOT cap and no restriction on the number of gates behind them. See [constant error](error.md) and [the scope of the counterexample](checks.md).

## Model

Let $f$ be a total increasing bit on independent raw inputs $x$. A circuit may expose $g$ auxiliary bits $`h(x)`$ to the list. Charge all physical binary AND, binary OR and unary NOT gates once, including those computing helpers, input complements and any output. Inputs, constants, wires, fan-out and depth are free. Allow unrelated nonuniform redesigns. The helpers together use at most $r$ NOTs. They can be any such computation, including wires already in the decision circuit. For the sprint take $`r=q-1`$.

A column is $`W(x)A(y)`$, with both factors conjunctions of literals of either sign. Require $W$ alone to imply $`f=1`$. This is the raw witness requirement. Define

```math
F_y(x)=\sum_i c_i W_i(x) A_i(y),\qquad
|F_{h(x)}(x)-1|\le\epsilon\quad(f(x)=1),\qquad
T=\#\{i:c_i\ne0\},\quad M=\sum_i |c_i|.
```

Use arbitrary real coefficients. Remove repetitions within a column, discard contradictions, merge equal columns on the independent coordinates $`x,y`$ across all labels and remove zero coefficients. Charge $T$ and $M$ separately after merging. If graph-equal columns are merged first, keep **any** one legal representative for each resulting coefficient. This gives the same starting case. Subsequent restrictions can only reduce either cost. No table of unmerged occurrences is used to measure cost. Every slice vanishes on every false input, even at an inconsistent helper word. Values at inconsistent words on true inputs can be unbounded. No success probability or mean error is used.

## From tournament selection to one increasing bit

Start with the [selector](https://github.com/amcnamara/research-complexity/blob/3767d3bd71a56ef941ee8c1496e8b82d7b61fbb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/selector.md) and the [reviewed approximation bound](https://github.com/amcnamara/research-complexity/blob/6cc19c7b636334ebc47c44d2caac9c798dd56303/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-approx/review.md). A selector returns a witness. The new output $`U_n`$ is the OR of all outward stars and directed triangles on **independent arcs**. Opposite arcs are separate inputs. There are $`N=n(n-1)`$ input bits and $`s=n+2\binom n3`$ terms. Directly computing this bit on the entire cube uses zero NOTs and

```math
n(n-2)+4\binom n3+s-1
```

binary gates for $`n\ge3`$, even without internal reuse. At all lengths one can pad from the largest fitting $n$ by ignoring spare bits.

Set opposite arcs to complementary values just for a lower-bound test. This gives all tournaments, where $`U_n=1`$ since a tournament with no triangle is transitive. A consistent implicant fixes a complete star or triangle positively. Indeed set just its positive literals to one and all other arcs to zero. Thus every surviving raw term restricts to a legal tournament column. With no helpers the cited bound forces superpolynomial $T$ and $M$ separately at every fixed $`\epsilon\lt1`$, even if tested only on winnerless tournament encodings. A bare positive cover of size $s$ suffices for the decision. Its sum can exceed one. If arbitrary noncertifying terms are allowed, the tournament test alone admits the constant one.

Here is a stronger full-cube test which also handles limited helpers. Set $`m_0=\lfloor n/3\rfloor`$. On disjoint banks of that size leave the arcs $`A_i\to B_j`$ and $`B_j\to C_i`$ free, set $`C_i\to A_i`$ to one, and all other arcs to zero. No star can hold. Every possible triangle uses exactly the displayed three arcs for some pair of indices. Up to renaming this is

```math
B_d(u,v)=\bigvee_{j=1}^d(u_j\land v_j),\qquad d=m_0^2=\Theta(N).
```

This restriction uses constants only, so it preserves the helper budget (the tournament substitution need not). Every surviving $W$ must force a full pair. The bit $`B_d`$ by itself costs $`2d-1`$ binary gates with no NOT, which is optimal since every input matters and a connected output cone with $`2d`$ inputs needs at least $`2d-1`$ binary merges. Each pair alone is a private true input, so $`T\ge d`$ and $`M\ge(1-\epsilon)d`$ even with free helpers. The same private-input argument applies to the $s$ minimal witnesses of $`U_n`$.

## A restriction that prices all slices at once

For $C$ equal to either $T$ or $M$, give column $i$ weight $`w_i`$ equal to one or $`|c_i|`$ respectively. For real $`R\ge1`$ put $`m=\lfloor d/(2R)\rfloor`$. Choose a uniform $m$-set of pairs. Put $`(1,x_j)`$ there and set each remaining pair independently to $`(1,0)`$ or $`(0,1)`$ with equal probability. The new decision is OR of $m$ bits. For some such restriction,

```math
\sum_{i\text{ surviving}} w_i R^{v_i}\le C, \qquad (1)
```

where $`v_i`$ counts free raw variables still tested by that term. Ignore helper tests in deciding survival. For a pair touched by a term, at most one of its two frozen states works. If live it contributes at most $R$. Conditional on membership bits $`I_j`$ the expected factor is bounded by $`1/2+R I_j`$. Expand the upper product over all touched pairs. Each squarefree monomial on $t$ indices has expectation at most $`(m/d)^t`$. The expected product is at most $`(1/2+Rm/d)^{\#\text{ touched pairs}}\le1`$. Sum over terms. The two costs may use different restrictions. Crucially (1) works before choosing a helper word and persists on setting additional free variables to zero.

## Why a helper word must recur on a whole interval

Read the inputs to the $r$ NOTs in topological order as a binary integer $`b(x)`$, most significant bit first. Pad unused positions by zeros. On comparable inputs the first differing bit must rise, since the earlier NOT outputs are fixed. For equal transcripts every helper is increasing between those inputs. Consequently

```math
\rho(x)=(g+1)b(x)+|h(x)|,\qquad 0\le\rho\lt L=(g+1)2^r
```

is nondecreasing, and equality on comparable inputs forces identical helper words. Equivalently one can use one plus the maximum number of word changes along a chain for $L$, with rank the maximum number of changes on a chain ending at the input. The argument uses only these rank properties.

Let $`\lambda(t)`$ be the **minimum** rank among sets of size $t$ in the restricted OR cube. This sequence is nondecreasing by taking subsets. Where $`\lambda(a)=\lambda(b)`$ for $`1\le a\le b`$, pick a set $S$ of size $b$ attaining the minimum. Every subset of $S$ of size at least $a$ has the same rank and therefore the same word $`y=h(S)`$. Equality of ranks on unrelated sets would not suffice. Some such interval has length $`\ell=b-a+1\ge\lceil m/L\rceil`$ when $`m\ge1`$.

## Exact lower bounds

For $`\epsilon=0`$ both $`B_d`$ and $`U_n`$ satisfy

```math
T\ge 2^{\lceil\lfloor d/4\rfloor/L\rceil},
\qquad M\ge 2^{\lceil\lfloor d/8\rfloor/L\rceil}. \qquad (2)
```

For support use $`R=2`$ and for mass use $`R=4`$. If $`m=0`$ use a private input. On the chosen $S$ freeze the helper word $y$, set outside bits to zero, and write $`z_j=1-x_j`$ for $`j\in S`$. Expand $`1-F_y`$ as a multilinear polynomial in $z$. It is zero on inputs with fewer than $`\ell`$ missing bits. All coefficients of degree below $`\ell`$ vanish by induction on the support of the missing set, since evaluation sums the coefficients indexed by its subsets. At all bits missing the value is one by raw certification. Thus the absolute sum of coefficients at degree at least $`\ell`$ is at least one.

A term of live width $`v_i`$ contributes nothing there if $`v_i\lt\ell`$ and otherwise at most $`2^{v_i}|c_i|`$. For support, at least one surviving term has $`v_i\ge\ell`$, forcing $`T\ge2^\ell`$ by (1). For mass,

```math
1\le\sum_{v_i\ge\ell}2^{v_i}|c_i|
\le 2^{-\ell}\sum_{i\text{ surviving}}4^{v_i}|c_i|\le 2^{-\ell}M .
```

These conclusions hold after **any** circuit redesign. They do not charge a circuit for its repeated uses. In particular the lower bound can be exponential in the size of a read-once zero-NOT **decision** formula.

## Matching costs and the number of exposed bits

For $`B_d`$ and $`r=0`$ group the pairs into $`k=\min\{g+1,d\}`$ consecutive nonempty blocks of size at most $`\lceil d/k\rceil`$. Expose, for $`j=2,\ldots,k`$, whether any block of index at least $j$ is active. A block is active when it contains a true pair. The $g$-bit budget allows these positive suffix tests. On a true input they code the last active block. On each code use inclusion-exclusion for the OR of the corresponding block, attaching the code test to every column. No term fires on a false input. All coefficients have magnitude one. A suffix circuit for the output and the helpers together takes $`2d-1`$ binary gates. Each list cost is at most $`k(2^{\lceil d/k\rceil}-1)`$. Hence for either independently minimized cost,

```math
\log_2(1+C_{\min})=\Theta\!\left(\log_2(d+1)+d/(g+1)\right). \qquad (3)
```

More generally $`u\le\min\{g,r\}`$ NOTs allow $`K=2^u(g-u+1)`$ ordered codes. Divide into at most $K$ blocks. Code their zero-based indices by a $u$-bit binary phase and $`g-u`$ unary threshold bits for the offset within a phase. Use index zero also for no active block. All index thresholds are positive suffix tests. To compute a phase bit, OR over higher prefixes the AND of the threshold for that prefix followed by a one and trailing zeros with the complements of higher bits wherever the prefix has a zero. A smaller actual prefix fails the threshold. A larger one fails a complemented bit. The equal prefix gives the requested bit. Compute all binary bits from high to low, complementing each at most once. The same test with a full phase prefix and the desired offset threshold gives each unary bit. Pad by unused codes at the end. With $`k\le K`$ used codes, omit prefixes with impossible thresholds. This costs $`O(d+k(g+1)^2)`$ gates including the output and all complements. The same list bound holds with $`k=\min\{K,d\}`$. This matches (2) up to constants in the exponent when $`r\le g/2`$ and $`u=r`$.

For arbitrary $r$, the minimum number of exposed bits needed for either polynomial cost on $`B_d`$ has order

```math
\Theta\!\left(\log_2 d+\frac{d}{2^r\log_2 d}\right) \qquad (d\to\infty). \qquad (4)
```

Indeed $`1-\prod_y(1-F_y)`$ gives an unassisted exact list, as in the [earlier elimination](https://github.com/amcnamara/research-complexity/blob/20926929dff9a393ce9ec9da667c78fc191627a7/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-outputs/elimination.md). Products retain a true pair or vanish. For either cost the new cost plus one is at most $`(1+C)^{2^g}`$. Use (2) unassisted to force $`2^g=\Omega(d/\log d)`$ at polynomial cost. Also (2) directly forces $`(g+1)2^r=\Omega(d/\log d)`$. Conversely use blocks of length at most $`\lceil\log_2 d\rceil`$ and the phase construction with $`u=\min\{r,\lceil\log_2 d\rceil\}`$ and enough unary bits to fit the blocks. All circuit and list costs are polynomial. Constants in necessity may depend on the fixed cost exponent.

## Limits and sources

* If all auxiliary settings must work, freeze any one, reducing to $`g=0`$. If unlimited positive gates can be read on their graph, expose one suffix flag per boundary and attach the appropriate code to each raw pair. The exact list then has $`T=M=d`$. A cap on NOTs alone cannot exclude this. For $`U_n`$ do this on its $s$ terms. If raw certification is dropped altogether, a single helper computing the decision itself gives a one-term representation. If the helpers are removed by substitution, the merged result again faces the raw bound whenever the raw witness requirement is retained.
* The [earlier tagged example](https://github.com/amcnamara/research-complexity/blob/3767d3bd71a56ef941ee8c1496e8b82d7b61fbb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/choices.md) gives the exact $`2^d`$ disjointness costs by rank and a tensor. Subtracting from one already gives $`2^d-1`$ without helpers on $`B_d`$, even for arbitrary raw literal cubes. Inclusion-exclusion attains this. The contribution here is the budget-sensitive bound under exposed gates and its converse. A simple transfer pricing only the $`2^g`$ words misses the linear dependence on $`g+1`$ for positive preprocessing.
* [Potechin and Zhang, ICALP 2024, Theorem 4 and Definition 30](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=18) study an ordering identity on one comparison per pair. [Chattopadhyay, Dahiya and Lovett, v1, Theorem 1.8](https://arxiv.org/pdf/2507.13963v1#page=4) compare exact and approximate generalized sparsity and weight of monotone functions on the raw cube. The proofs of (1)–(4) are independent of both external comparisons. No priority or independent review is claimed.
* This refutes a polynomial implication to these signed representations for a total increasing output. A theorem extracting **some other** representation, or using unrestricted extension gates with a separate lower bound in that stronger model, remains open. No adjacent circuit size separation follows.

**Replay.** Run `python3 -B programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-signed/pairs.py` from the repository root. [Finite tests](pairs.py) checked 88 private witnesses, 33,864 tournaments, 1,276 surviving projected triangles, 8,576 weighted restriction bounds, 1,981 phase codes and 18,434 exact graph evaluations. The bounds above are hand proofs.
