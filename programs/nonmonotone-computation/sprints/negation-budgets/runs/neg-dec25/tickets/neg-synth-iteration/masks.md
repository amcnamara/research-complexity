# Peak width for redesigns within the cubic charge

Use the exact increasing HOST bit and [the conventions of (5)](prices.md#sequences-including-fresh-designs). A route can choose its next implementation anywhere within the displayed charge, so $`E_i=0`$. The producer, language and topological order may change. At each step measure the width of the tables actually selected, at least one. Assume linear current producer size and **no repairs**.

**Consequence of the reviewed premises.** On every such route from a polynomial source at $2p$ to the $p$ budget, some step has

```math
\frac{\log w_i}{\log S_i}\ \ge\ \frac13-O\left(\frac{\log p}{p}\right). \qquad (11)
```

There is a route starting at the [supplied linear source](https://github.com/amcnamara/research-complexity/blob/0552027316f3ac3e913b41a2ffeab9e3912947dd/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-schedule/schedule.md) on which **all** steps have

```math
b_i=O(S_i),\qquad t_i=0,\qquad
\frac{\log w_i}{\log S_i}\ \le\ \frac13+O\left(\frac{\log p}{p}\right). \qquad (12)
```

One absolute linear allowance suffices for the construction. Necessity follows from [the actual jump (7)](prices.md#three-necessary-prices) and $`S_{i+1}\le S_i+O(S_i w_i^3)`$. I prove sufficiency for this accounting model below. It permits a more expensive successor than the cheapest realization of a given table. The distinction matters here.

## Sharing by erased sets

Use the [successive implementations in (9) and (10)](path.md#nested-implementations-of-the-same-bit). At a merger write $`r=2^jD`$, so the clip depth rises from $r$ to $2r$. The core has $M$ variables. Split that new depth into $s$ upper steps and $a=2r-s$ lower steps, with $`1\le s\le r`$. Use a separate tree for each new interval with lower endpoint $c$.

**Upper part.** Use a full ordered $M$-ary tree as in [the positive interval circuits](https://github.com/amcnamara/research-complexity/blob/0552027316f3ac3e913b41a2ffeab9e3912947dd/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-schedule/schedule.md#positive-interval-circuits). In the signed test on the two banks use

```math
P'(x,y)=P(x,y)\lor\bigvee_{i=1}^M (x_i\land y_i).
```

This positive extension agrees with $P$ on consistent signs, so the same two inequalities in the [clip induction](https://arxiv.org/pdf/2612.00464v1#page=10) still give the right answer. The extra alternative will expose particular syntactic contexts. At each node zero the raw bits erased on its path.

**Lower part.** At the cut, every upper path uses one common lower circuit computing the clip of depth $a$ at $c$, starting with the unmodified raw inputs. In that circuit identify all recursive calls with the same internal depth and same set of positions cleared *since the cut*. Their computations coincide, including when a cleared position is chosen again. This is an acyclic implementation of exactly the lower recursion. Preserve the proof syntax of the gates that remain.

**Language.** Each occurrence of the lower root in a proof has a definite upper address, with a set $A$ of at most $s$ erased positions. Require that its proof use **no raw leaf in** $A$. Apply this test independently to all such occurrences in the one language. This tests just the missing erasures. On any fixed upper path, an enabled passing lower proof exists exactly when the lower circuit is true after zeroing $A$. The implication in either direction follows by testing the leaves. Induction through the upper gates gives exactly the new clip, since AND occurrences can choose proofs independently even on the same wire.

Use the new interval indicators on the retained wires and conjoin the padding as usual. The selected result is the next answer. Conjoin also the old honest high cofactor with every retained-history factor, keeping these gates separate except for leaves. Ignore their proofs in the language. The unrestricted producer before these conjunctions is at least the selected answer. With them it therefore agrees with the required high cofactor wherever the old guard is zero on realizations. The selected bit stays exactly $f$. This meets [both substitution conditions](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#certifying-the-history).

## All products pass

Take **only columns**. At each gate inside the lower circuit a nonempty column tests avoidance of a single set $A$, on the raw support of the proof in the hole. A context fixes all other subproofs, including repeated uses, and contributes only fixed validity tests and the one inherited set. Inside the upper part the address is built into the physical position. A nonempty column there tests the validity of the lower occurrences inside its hole, independently of the context. Keep separate those upper gates with different addresses. The same single test works above the clip trees, with no restrictions on the auxiliary proofs. A leaf has at most one proof. Thus at every gate the prime column count is at most

```math
W(s)=\sum_{v=0}^s\binom Mv .
```

For every AND and every nonempty parent context the relation on its two child proofs is a rectangle. In the lower part, avoidance distributes over union of supports. Elsewhere each required test acts in just one child. Both projections are actual columns, by fixing any successful partner. Decompose each into prime columns and distribute the product. This proves [the product test (8)](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#two-kinds-of-table) even with repeated child wires.

**The width is real.** In the lower circuit of the first interval take the threshold gate for weight at least $a$ at the root of the lower recursion, before its final OR. Its proofs include every $a$-subset of raw positions by the threshold recurrence. For every $s$-set $A$, order its distinct indices to give an upper path. In the clip starting at zero, use the zero lower threshold and at each step select the extra alternative $`x_i\land y_i`$ in $P'$ for the next index. Its raw bit is still available. Its second input continues the path. At the cut choose the threshold branch and leave that gate as the hole. The interval-zero indicator has a proof using the retained left flags. Auxiliary factors and the high cofactor have proofs because the original answer has a positive input. These are syntactic contexts, so simultaneous enablement is unnecessary.

Consequently each such avoidance column occurs. For any other erased set $B$ of size at most $s$ with $`A\not\subseteq B`$, one can select an $a$-set disjoint from $B$ containing an element of $`A\setminus B`$, since $`a+s=2r\le M`$. Its proof separates the columns. Thus each $s$-set column is nonempty and minimal among the nonempty columns, hence prime, giving

```math
\binom Ms\ \le\ w_j\ \le\ W(s). \qquad (13)
```

## Fitting the current gate price

Write $`\lambda=\log_2 M=3p-\log_2 p+O(1)`$, $q=2p-j$ and recall $`M\le 2^q r`$. All estimates below are uniform in $`0\le j\lt p`$ at sufficiently large length. Choose

```math
\begin{aligned}
s_0&=\max\left(0,2r-\left\lfloor\frac{(r-4)\lambda}{q+2}\right\rfloor\right),\\[0pt]
s_1&=\min\left\{v\ge1:\binom Mv\ge M^{r/3+1}\right\},\\[0pt]
s&=\max(s_0,s_1).
\end{aligned}
```

Both candidates are at most $r$. For $`s_0`$ use $`\lambda/(q+2)\ge 3/2-o(1)`$ and $`r\ge D\to\infty`$. For $`s_1`$ use $`\binom Mr\ge(M/r)^r`$ by the product formula. Since $`M=(1-o(1))2^q r`$ and $`q\ge p+1`$, its binary logarithm is at least $r(p+1-o(1))$, exceeding $`(r/3+1)\lambda`$ eventually.

**Producer size.** For $`1\le v\le M`$, $`W(v)\le(\exp(1)M/v)^v`$ by inserting weights $`(v/M)^i`$ in the binomial sum. The lower cache uses at most $(a+1)W(a)$ nodes. As $`a\ge r`$,

```math
\log_2 W(a)\le a(q+2)\le (r-4)\lambda .
```

Each node costs $`O(M^3)`$ binary gates, with $a+1=O(M)$. The upper tree has at most $`2M^{s-1}`$ nodes at that same per-node cost. Thus each interval costs $`O(M^{r+2})`$. There are $`B_j/2`$ intervals. Charge also the indicators, padding and the entire old positive high cofactor without constant folding. By [(9)](path.md#nested-implementations-of-the-same-bit), this gives $`b_j=\Theta(S_j)`$, as the untrimmed cofactor retains the old trees and padding.

**Width.** If $`s=s_1`$, minimality bounds $`\binom Ms`$ above by $`M^{r/3+2}`$, since the ratio of neighboring coefficients is at most $M$. Also $`W(s)\le(s+1)\binom Ms`$. Otherwise $`s=s_0\gt0`$ and

```math
\begin{aligned}
\log_2 W(s)&\le sq+s\log_2(\exp(1)r/s)\\[0pt]
&\le 2r(q+2)-(r-4)\lambda+O(r+p)\\[0pt]
&\le r\bigl(p+O(\log p)\bigr).
\end{aligned}
```

The second line uses the bound on $s$ from the floor and $`s\log_2(\exp(1)r/s)=O(r)`$. Either way $`\log_2 w_j\le (1/3+O(\log p/p))r\lambda`$. Since $`S_j\ge M^r`$, this proves the width estimate.

**Link to the next implementation.** By (13) and $`s\ge s_1`$, the actual all-column width satisfies $`w_j^3\ge M^{r+3}`$. The charge $`b_jw_j^3`$ therefore covers the entire unrolled successor of size $`O(N+B_jM^{2r+2})`$. Use precisely that successor up to the switch in [(10)](path.md#nested-implementations-of-the-same-bit). At the switch the same charge covers the cheaper positive answer together with the retained prefix. All later steps have width one and linear producers by dropping the last tautological factor. This proves (12) on a linked sequence with no extra redesign charge.

## Scope of the exponent

The charge in (5) pays for nonuniform redesign up to the cubic allowance. In this example, the proof languages can actually be evaluated more cheaply. Each lower circuit can be evaluated once per upper mask, on the appropriately zeroed raw inputs, and the upper gates then use the indicated results. This costs $`O(b_j W(s))`$ gates. If a route must continue from these smaller circuits, the next linear budget shrinks too. The argument establishing (12) uses the rectangular implementation again as the next source, explicitly charging it under (5). It gives no matching bound for a prescribed compiler output or for the least possible price of a single step. Nor does it identify a sharp width threshold when missed products are allowed.
