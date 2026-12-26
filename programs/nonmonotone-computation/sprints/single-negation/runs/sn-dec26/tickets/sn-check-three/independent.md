# One positive cofactor per draw

This checks the exact source, forward transfer, four-draw prices and family implication for `sn-check-three`. The reverse transfer is audited separately in [the review](review.md). The proof uses one common restriction for the entire law. No draw is required to be increasing.

Throughout, $`F=h_1\lor h_2\lor h_3`$ on three independent blocks of raw Boolean coordinates. Each $`h_i`$ is increasing and nonconstant. Every binary AND, binary OR and unary NOT costs one gate, including input complements. Constants, wires, inputs and fan-out are free. Allow arbitrary depth and nonuniform redesign. Write $`S_j`$ for exact minimum size at most $j$ NOTs. A law selects its whole circuit independently of the input.

## Direct inversion of three guards

Take optimal implementations with $`s_i=S_1(h_i)`$. Use a dummy guard zero and ignore its complement if necessary. The three guard inputs $`g_i`$ can be computed positively before the rest of the gates. Set

```math
x=\neg[\textstyle\sum_i g_i\ge2],\qquad
y=\neg\bigl((g_1\land g_2\land g_3)\lor(x\land(g_1\lor g_2\lor g_3))\bigr).
```

Thus $x$ indicates weight at most one and $y$ indicates even weight. Write $`r_i,t_i`$ for the OR and AND of the other two guards. Then

```math
\neg g_i=(x\land(y\lor r_i))\lor(y\land t_i).
```

At weights zero and three the result is constant one and zero respectively. At weight one it is $`r_i`$, and at weight two it is $`t_i`$. Compute the six pair gates, the overall AND and OR in two more gates, and the majority by two ORs of pair ANDs. The two shared NOTs and the two binary gates for $y$ bring the count to fourteen. Four more binary gates per complement and two final ORs give

```math
S_2(F)\le\sum_i s_i+28\le B=2\sum_i(s_i+1)+80 .
```

Retain each original non-NOT gate once, redirecting every use of a removed gate. There is no feedback because the sources were disjoint. The displayed price even allows the original NOTs in the accounting.

## One restriction before seeing the input

For each draw write $`Y=H(x,\neg g(x))`$ where $g$ and $H$ are positive, using the same dummy convention. Let $`U=\Pr[g=1]`$. Start all blocks at their bottom, which is losing for each. Visit each block once. If some losing setting of the fresh block increases $U$ by strictly more than $`1/3`$, fix it and proceed. Otherwise stop. Three such increases are impossible since $`0\le U\le1`$. This stopping principle overlaps the [earlier dyadic review](https://github.com/amcnamara/research-complexity/blob/2f90744cff7ffeb096ca9557e533aaa64c9429f3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-dyadic/review.md#independent-stress-test-for-the-stopping-claim).

On the selected block $i$ write $o$ for its bottom. The other coordinates are fixed to the chosen losing settings. For **each** draw replace all uses of its NOT by the constant $`\neg g(o)`$. Its positive cofactor $`Z(x)=H(x,\neg g(o))`$ satisfies

```math
Y(x)\le Z(x)\le Y(x)+g(x)-g(o).
```

Indeed $`g(o)\le g(x)`$. Equal values leave the answer intact. When they differ the substitution can change only a zero into a one, since $H$ increases in the shared slot. This covers reconverging uses and even draws that decrease on raw inputs. No new gate is charged.

Suppose the original law succeeds pointwise at $`2/3+\epsilon`$. On every winner the cofactor law has acceptance probability at least $`2/3+\epsilon`$. On every loser it has acceptance at most $`1/3-\epsilon+1/3=2/3-\epsilon`$. Now use the cofactor law with probability one half, constant one with probability $`1/6`$, and constant zero with probability $`1/3`$. The resulting law has

```math
\text{success}\ge1/2+\epsilon/2,\qquad
\text{support}\le t+2,\qquad
\text{mean size}\le u/2\quad\text{or}\quad\text{maximum size}\le u
```

in the respective conventions. The selector of the cofactor is a constant of each draw. Both it and the restriction are independent of the fresh input. There is no charge for a second copy or a distribution of contexts.

## Four atoms

Let the blocks be copies of $h$, let $`M=S_0(h)`$, and let $b,u$ be the maximum and mean sizes. The following inequalities strengthen the ones needed here.

```math
M\le4b+7,\qquad
u\ge\min\{M/4,\ 3\epsilon(M-7)\}.
```

* If a largest atom exceeds $`1/3-\epsilon`$, it cannot err on a single input. Apply the same restriction to this exact circuit alone. On the selected block the guard has zero rise on every loser since its rise is an integer at most $`1/3`$. The cofactor computes $h$ exactly, so this atom alone costs at least $M$. Its mass is at least $`1/4`$.
* Otherwise there are exactly four atoms, each of mass at least $`3\epsilon`$ by bounding the other three. Every pair has mass at least $`1/3+2\epsilon`$ by bounding its complement. At most one draw errs per input. Reweight the four uniformly and apply the restriction **to this law**. On a loser, at most one guard rises, since four times $`1/3`$ is less than two. Thus at most two cofactors accept. On a winner at least three accept. The positive threshold on the four resulting wires is

```math
((a\land b')\land(c\lor d))\lor((a\lor b')\land(c\land d)).
```

This costs seven binary gates. If $s$ is the sum of the four original sizes, $`M\le s+7`$, $`s\le4b`$ and $`u\ge3\epsilon s`$ at the **original** masses. This proves both stronger bounds. The requested mean bound follows directly in the heavy case. In the light case use nonnegativity when $`M\le72`$ and $`3\epsilon(M-7)\ge(3\epsilon/2)(M-72)`$ otherwise. No positive margin independent of $M$ was assumed.

## One family and one polynomial

A connected output cone with $b$ binary gates, $a$ unary gates and $v$ distinct inputs or constants has $`2b+a\ge b+a+v-1`$, since every nonoutput node has an outgoing wire. Drop unreachable gates. Hence a source of size at most $s$ involves at most $`s+1`$ inputs. Fixing unused inputs and adding ignored inputs preserve both minima by restriction in one direction and reuse in the other.

At each $s$ choose an increasing $`h_s`$ on $`s+1`$ bits with $`S_1\le s`$ maximizing positive size. The table set is finite and every increasing function has a positive DNF. For $`s\ge1`$ a conjunction shows that the maximum is positive. Put the OR of three disjoint copies at length $`n=6s+86`$, with unused inputs. Put zero elsewhere. The lengths are distinct, the input blocks fit and $`S_2\le n`$. This is a single family fixed before the success exponent or price polynomial is supplied.

Use the asserted law at length $n$ and fix the unused inputs. The margin remains $`\epsilon=n^{-c}`$. Finite support may be assumed by pooling each truth table at a cheapest realization among one-NOT circuits, since there are finitely many tables at each length. Success is unchanged and mean size cannot increase. The cofactor argument gives a positive law for $`h_s`$ of mean at most $`u/2`$ with advantage at least $`\epsilon/2`$.

Take $`J=\lceil8(s+2)/\epsilon^2\rceil`$ independent samples. For any word, [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) bounds the chance of at most half correct by $`\exp(-J\epsilon^2/2)`$. Even after multiplying by $`2^{s+1}`$ this is less than $`1/4`$. The chance of total cost exceeding $`2J(u+1)`$ is at most $`1/4`$ by Markov's inequality. Fix one list avoiding both failures. Positive majority uses at most $`J(J+1)`$ gates by the prefix count table, updating each threshold with one AND and one OR. This yields a polynomial bound in $`s+1`$ for the chosen maxima because $n$ is affine in $s$ and both the exponent and the mean bound are fixed for this family. Increase a coefficient to include finitely many small maxima. The cone argument now gives one polynomial $`p(1+S_1(h))`$ bounding $`S_0(h)`$ on every length, constants included.

[Extractor.lean](Extractor.lean) verifies the stopping disjunction, cofactor bounds, real-weight probability and cost comparisons, light-atom inequalities, seven-gate truth table, numerical implications of the case split and simultaneous inversions. The circuit interpretation, sampling, choice of an extremal family and asymptotics are hand arguments.
