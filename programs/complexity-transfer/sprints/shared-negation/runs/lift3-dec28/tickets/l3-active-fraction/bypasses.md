# How many additional signals can break the weight order?

**Candidate lower bound for the full decision in a restricted class.** Even giving the correct answer encoded at *every* individual weight, arbitrary shared signed preprocessing with few exports cannot in general repair the order cheaply. A quantitative bound also allows overlapping intervals, with different behavior on each. The issue is which actual wires a redesigned decision receives. There is no requirement to reproduce a previous trace, answer any auxiliary query or identify a weight.

## Hypotheses and consequence

Keep [the fixed comparison](order.md#exact-cost-of-using-the-two-counts), the full $U,V$ and all [three lower inputs](spread.md#how-many-control-settings-must-one-hit-serve). Work at $`P^8`$ or any other fixed polynomial degree. Put $`W(x)=|x|`$. Fix an integer $`1\le\lambda\le\ell`$. The following are the available observations.

1. Allow any number of positive signals $D$ such that, on required residual words $x,y$ of **opposite** signs in either order,
```math
                 W(y)\ge W(x)+\lambda\ \Longrightarrow\ D(x)\le D(y). \qquad (1)
```
2. Include all reviewed regional rank and paired cuts. They satisfy (1) for every $`\lambda`$ since $`F_-,F_+`$ are constant on $Z$. Also allow arbitrary positive filters rejecting all $Y$ or accepting all $X$. Only their final bits are included under this exception.
3. Let a subcircuit with $u$ physical NOTs read **all raw inputs** and any positive gates, with any sharing. It exports $r$ other bits, of either sign, and may in addition export the inputs and outputs of **all** its NOTs. This entire subcircuit is upstream of the remaining signed decoder.
4. Give the decoder all these observations and constants, with arbitrary further gates. Every path from a raw port to the answer must pass through the indicated outputs. A direct raw bypass can be counted in $r$. Charge all physical gates, including shared producers once. In particular $k$ counts the $u$ earlier NOTs and every additional NOT.

Then, at every sufficiently large order,

```math
        \boxed{\lambda\,2^k+\ell\,(r+1)2^u=\Omega(P).} \qquad (2)
```

The implicit constant can depend on the fixed polynomial degree and host, independently of the saving. In particular $`\ell(r+1)2^u\le cP`$ for a sufficiently small constant gives $`k\ge\ell-\log_2\lambda-O(1)`$. Constant width rules out **every unbounded saving** in this class, including on any subsequence. Width $`\sqrt{\ell}`$ up to constants gives the lower midpoint. Width $`o(\sqrt\ell)`$ beats it by an unbounded amount. A candidate for the upper endpoint with $`\lambda=o(\ell)`$ must export capacity $`(r+1)2^u=\Omega(P/\ell)`$, even if the final decoder only needs one right bit. With $u=0$ this forces $`\Omega(P/\ell)`$ extra positive bits. The lower bound applies equally if only residual correctness is demanded.

Here is the relevance to the bank in the question. Condition (1) admits **every** gate of the form

```math
        [W\ge t+w]\lor([W\ge t]\land G_t),\qquad 1\le w\le\lambda,
```

with arbitrary positive $`G_t`$, different on different bands. Include either or both bits of each such pair, with arbitrary overlaps and shared circuitry. At width one one may take the full exact signed answer on that weight. For example use the [original binary span predicate](https://github.com/amcnamara/research-complexity/blob/8d4425deedf43343a0c29b6b954e6a9be75ac714/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-interfaces/columns.md#the-forced-vector). A coherent row sums to the target, while a covering table gives a functional zero on each enabled column and one on the target. It has [ordinary cubic size](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#physical-circuit-cost) by binary linear feasibility. Supply the negative of each raw bit at weight $t$ by testing for at least $t$ other ones. Use opposite rails at ordinary gates. This buys all the ordered pairs at $`O(P^4)`$ binary gates, including all omitted-bit tables. Only the gated outputs are granted by (1). The unconditional signed answer as a wire would be an additional signal.

With $u=0$ the bound concerns **every** positive recombination of this library with the extra bits, and arbitrary subsequent signed decisions. They may implement the active bank, take [arbitrary two-count decisions](order.md#arbitrary-controlled-errors), or ignore those constructions. When the side budget is small the proof actually gives $`\Omega(P/\lambda)`$ alternating pairs even before any such recombination. Thus no consistent two-score representation produced this way has fewer than that many disjoint conflicts. The [price obstruction](dual.md#two-directed-links-suffice) applies to every trial on one such common library once the chain exceeds its threshold. No constraint on the prices of individual trials is needed for this last obstruction. Independent new raw signals across trials count in the union of available signals.

## Compile the side information for the proof

Let $p$ be the integer of actual inputs to the $u$ preceding NOTs in topological order, earliest most significant. For the $r$ exported bits $`C_j`$, use the positive cut vector $E$ of all the integers

```math
                         p,\qquad 2p+C_j\quad(1\le j\le r).
```

The number of nonconstant cuts is bounded by $`m=(2^u-1)+r(2^{u+1}-1)`$. Each is positive with size at most the subcircuit size plus $O(u+1)$ by [comparison to a fixed proposal](https://github.com/amcnamara/research-complexity/blob/d040a7b5cfc0b7d33665d81a8adef5eccad821ce/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-28-ordered-signs.md). Freeze all NOT outputs to the guessed signs, use the exposed inputs of those gates and compare lexicographically, appending the output bit when needed. The first difference is authoritative. Comparing to a constant word is a fold with one AND or OR per position. This is only a proof device. No copies of these circuits are charged to the claimed implementation, or handed to the decoder.

We may suppose $`(r+1)2^u\le P`$, since otherwise (2) holds. The simultaneous positive tests on $E$ below are therefore still polynomial, at a fixed degree. If $E$ is increasing along some list of inputs, $p$ is increasing weakly and within equal $p$ every exported bit is increasing weakly. In particular a required positive followed by a required negative on which the other observations are increasing forces a strict increase of the **entire** $k$-bit NOT-input integer. When $p$ changes the first differing digit gives this, and within a tie all early gate signs are fixed. The same reasoning gives weak increase at every other link with increasing observations.

## Hard data and a compensating prefix

Use [the installation with three controls](spread.md#a-hard-product-inside-the-controls). Take the $`h=\Theta(P/\ell)`$ small tasks large enough for the above fixed test degree, with each having at most $`b_*=O(\ell)`$ permissions. Keep one prescribed coherent row of $Q$, the large carrier, and add a nested prefix of $p'$ more permissions, $`0\le p'\le N`$, with $`N=\Theta(P)`$. Such a prefix is independent of the other controls. Changes are at the actual large task. Use minimal padding.

Fix $`C_R`$ at a failure and $`C_L`$ at a coherent success, chosen to silence all the one-sided filters. This can be done by [the control laws](https://github.com/amcnamara/research-complexity/blob/316488dc01033a6cb3dc5b011f2754de21bc34ff/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-weak-guards/law.md#control-laws). For clarity, for the left task delete coherent rows whenever a positive circuit of the given degree rejecting every failure accepts at least an exponentially small fraction of the remainder. Exhaustion by an OR would contradict the exponential lower bound for a small enough exponent. For the right task apply the dual deletion to failures using positive circuits accepting every success. Fix a right failure and all other data at top for a filter rejecting $Y$, leaving the left free. Every left failure must then be rejected. For a filter accepting $X$, fix a left success and other data at bottom, leaving the right free. Every right success must be accepted. Draw controls independently, take the union bound over all polynomially many outputs and use monotonicity over all intermediate data. This yields the asserted controls, chosen after seeing the circuitry. The unfiltered argument can simply use right bottom and left top.

Start every small task at top. At steps $`t=1,\ldots,h`$ replace the next by an independent successful row from [the hard law](spread.md#a-hard-product-inside-the-controls), choosing the block constant for the simultaneous test price so that its bound is at most $`P^{-5}`$. Write $x(t,i)$ for the post-step word at carrier prefix $i$, and $x(t-1,i)$ for its pre-step word. Every such word is in $X$. At any step and prefix, changing the fresh task to an arbitrary failure gives a word in $Y$.

With probability $1-o(1)$ we have the following fact **simultaneously**. Whenever $E(x(t,i))=E(x(t-1,i))$, there is some failure of the fresh task giving that same vector at prefix $i$. Indeed, condition on the past and on the prefix. Conjoin the cuts of $E$ that are one **before** the replacement. This is a fixed positive circuit of polynomial size on the fresh permissions. If no failure preserves all these ones, it accepts a random successful row with probability at most $`P^{-5}`$. The remaining bits must stay zero by monotonicity. Union bound over $h(N+1)$ choices. This step uses neither a choice of test after seeing the fresh row nor a union over exponentially many possible vectors.

## Count the surviving links

Fix a successful realization. Put $`b=b_*+\lambda`$. Use all integer centers $`b\le i\le N-b`$. Call a center good at step $t$ when

```math
        E(x(t,i-b))=E(x(t-1,i+b)). \qquad (3)
```

These are comparable corners. The vector is constant throughout this rectangle on the two successful words, by monotonicity. There is a step with at least

```math
          D=N-2b+1-\frac{(N+1)m}{h}-2bm \qquad (4)
```

good centers. Indeed at any fixed left prefix each bit changes on at most one vertical step, costing at most $(N+1)m$ center-step pairs. On each pre-step horizontal line each bit changes at most once, crossing at most $2b$ center intervals. This costs at most $2bhm$ further pairs. Average over the steps.

At this one step take a good center $i$ and the positive $`x_i=x(t,i)`$. At prefix $i-b$ the simultaneous fact supplies a failing substitute $`f_i`$ for the fresh successful row $e$. Use that substitute at prefix

```math
             i'=i+\lambda+|e|-|f_i|.
```

This lies between $i-b$ and $i+b$. The resulting $`y_i`$ is in $Y$ with $`W(y_i)=W(x_i)+\lambda`$. Also $`E(y_i)=E(x_i)`$ by sandwiching it between the same failure at the left prefix and the **top fresh task** at the right prefix. Use the good centers in increasing order, keeping the first then skipping fewer than $`2\lambda`$ positions until the next possible choice. This keeps at least $`D/(2\lambda)`$ centers when $D$ is positive. Along their list

```math
                    x_i,\ y_i,\ x_j,\ y_j,\ \ldots
```

where $j$ denotes the next **center**, raw weight rises by at least $`\lambda`$ each time. The vector $E$ is constant on each pair and increases weakly between pairs since all the $`x_i`$ differ only in their nested prefix. Thus (1) applies at every link, the filters are constant and the compiled side information has the required order. Each pair needs one strict increase of the full NOT-input integer. Hence

```math
       2\lambda(2^k-1)+\left(\frac{N+1}{h}+2b\right)m\ge N-2b+1 .
```

This proves (2). It remains valid with the actual two counts of changed rectangles in place of the estimates in (4). Thus the same obstruction applies with many more side cuts when the number of center-step pairs violating (3) is bounded away from $h(N-2b+1)$ by a constant fraction. This last test needs a common realization satisfying the simultaneous fact. A uniform high-probability bound on that fraction suffices.

## What the matching decisions have to do

Both matches below use the same host and the restriction with arbitrary small tasks, $Q$ admitting [the positive witness](tiles.md#a-paid-predicate-on-each-cell), $`C_L`$ successful at its coherent-row weight, and $`C_R`$ at **any** failure. Allow all supersets preserving the stated cover conditions on the left branch. In particular right permissions may be enlarged arbitrarily. The positive tests require all fixed one ports $I$ of the installation with those components free. All $V$ must still be rejected. This includes the hard paths and all their failures. For the lower argument with filters, filters still have the original full one-sided guarantees. Even without filters the lower examples work on this restriction. The following are exact decisions on the covered words. They leave arbitrary residual positives outside the cover open.

**Match the side price for every split.** Use the [paid data rank](tiles.md#a-paid-predicate-on-each-cell) of $`H=\Theta(P/\ell)`$ levels with just the coherent-row count selected at $`C_L`$. Use any one of the actual conditional rotations. Its positive cuts at all scores decide the restriction through the unary rank $2s+G$ with $s$ the data score and $G$ the answer. Include [regional fusion](order.md#full-decision-at-the-literal-price) to obtain cuts of $2z+D$ for $`z=R_0+s`$ with $`n=m_0+H-1=\Theta(P/\ell)`$ levels and $`D=F_-\lor(F_+\land G)`$. The product still rejects all $V$ by the pinned successful installation below any passing word.

Let $`a=\lceil\log_2 n\rceil`$. For any $`0\le u\le a`$ select only the first $u$ bits of the padded index $z$ by the binary tree in the side circuit. There are $`2^u`$ groups of length $`l=2^{a-u}`$. For $`1\le j\lt 2l`$ export

```math
            \bigvee_{i=0}^{2^u-1}\left([\text{group }i]\land
                        [2z+D\ge 2il+j]\right).
```

These are exactly the within-group unary cuts. The decoder needs just $a-u$ further NOTs to read the parity, including the single-position case by the odd bit. Hence $r=2l-1$, $`(r+1)2^u=2^{a+1}=\Theta(P/\ell)`$ and $`k=a=\ell-L+O(1)`$. The groups and exports add $`O(2^a)`$ physical gates after the shared positive construction. The total including the [common score simulations](tiles.md#shared-gates-and-two-receivers) is $`O(P^7/\ell)=o(P^8)`$. Full-priced observations of type (1) can be ignored. This is a simultaneous tradeoff in the number of side NOTs and exports, even for growing values of both.

**Match the lag term with two extra bits.** Take $`w=\min(\lambda,\lfloor c\ell\rfloor)`$ for sufficiently small fixed $`c\gt 0`$, so $`w=\Theta(\lambda)`$. For every small task $`D_i`$ with permission set $`S_i`$ use [the reviewed local shift](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#physical-circuit-cost) to make all cuts of $`|x_{S_i}|+w D_i`$. Each permission predicate is monotone on $`O(\ell)`$ arguments with ordinary signed size $`O(\ell^3)`$. The number of cleared subsets per cut is at most $`P^{1/2}`$ by choosing $c$ for the actual fixed arity constant. Append all other raw bits and count to obtain all cuts of $`W+wD_i`$. At $`W\in[jw,(j+1)w)`$ its cut at $(j+1)w$ gives exactly $`D_i`$. This works including the shortened last bin. Conjoin these cuts with $I$ and the positive witness of $Q$, then gate between the lower and upper weight thresholds of that bin as in (1). The resulting signals and all weight cuts have lag at most $`\lambda`$. They cost $`O(P^3)`$ jointly by one quadratic raw counter per task, all local cuts with sharing by cleared set, and $O(P)$ gates per bin. Here the rotation logic is bypassed by the actual small-task conjunction.

For the left control of weight $`m_L`$ export just

```math
 [|C_L|\ge m_L]\land\widehat C_L,\qquad [|C_L|\gt m_L] .
```

Here $`|C_L|`$ denotes its permission count and $`\widehat C_L`$ is the positive simulation of success on that single slice by omitted-bit thresholds. The two wires cost $`O(P^3)`$ with $u=0$. Select the true weight bin with $`\lceil\log_2(1+\lfloor P/w\rfloor)\rceil`$ NOTs, use its gated answer and require the first export and the complement of the second. This one extra NOT can be charged directly. The reviewed regional cuts can be decoded on the same selection by refining the bins at regional rank boundaries, adding at most $`m_0`$ levels and $`O(P^2)`$ wiring, and splicing with both regional answers. This uses $`\ell-\log_2\lambda+O(1)`$ NOTs and $`O(P^{7/2})`$ gates. Success supplies the same installation below the input. No new positive predicate for a large task at diffuse arbitrary weights was assumed.

The matches use fixed exponents independent of the saving. At higher degrees the negative argument takes a larger fixed hard-piece constant and the same constructions with smaller fixed clipping width apply. There is no conclusion that a general decision must use few exports, short intervals or even a decomposition satisfying (1).

## Interleaved gates and actual variations

One can allow **many overlapping groups** anywhere in the DAG. The following version even removes the requirement of a common initial signed stage. Keep the positive observations of items 1 and 2 above, implemented without NOTs. In the physical decision mark arbitrary additional signals in groups $j$. Let $`r_j`$ count the marked signals of group $j$. Let $`U_j`$ include all NOT gates in their ancestor cones, including marked gates themselves if applicable. One may enlarge $`U_j`$, keeping it closed under NOT ancestors. Write $`u_j=|U_j|`$. Besides the marked signals, the input and output wires of each NOT in $`U_j`$ can be marked at no further cost in this inequality. Require that every directed path from any raw input to the decision meets one of the indicated observations or marks. Use just polynomially many groups. Sets $`U_j`$ can overlap, and signals of one group can be used before marks of another.

For the very same $k$ of physical NOTs the conclusion is

```math
            \lambda 2^k+\ell\sum_j(r_j+1)2^{u_j}=\Omega(P). \qquad (5)
```

The sum is a sufficient bound on changes, **not** a charge of duplicate physical gates. One may minimize it over groupings. A mark with no NOT ancestor can read all raw ports through an arbitrary positive circuit. At the opposite extreme marking just the whole final answer recovers the order of the inherited $`\ell-L`$ lower bound for unrestricted decisions.

Here is a form that uses actual variations and can be stronger. Fix the global topological order. Use one integer for each of the following observations, together forming a vector $E$.

* At each NOT $t$ in the union of the groups, use the word of the actual NOT inputs of its own NOT ancestors and $t$, in that order with $t$ last.
* At each ordinary mark $C$ use $`2p_C+C`$, where $`p_C`$ uses **only its own** NOT ancestors including itself when applicable. Thus an unrelated later NOT in the same group cannot hide a decrease at this mark.

Every coordinate is increasing on raw inputs. One constant comparison uses a positive circuit at the price already given. In the simultaneous step use for each coordinate only the comparison with its value on the pre-step input, set **before** the fresh draw. Their conjunction is polynomial even if the number of possible thresholds is exponential. Preservation of those lower bounds on a smaller word forces equality of the integers.

On the realized successful grid let $v$ be the average over prefixes of the number of vertical steps changing **any** coordinate of $E$, and $w$ the average over pre-step words of the number of consecutive prefix changes in $E$. The conclusion is

```math
          2\lambda(2^k-1)+\frac{(N+1)v}{h}+2bw\ \ge\ N-2b+1 . \qquad (6)
```

This holds with probability $1-o(1)$ on the path for each specified circuit and grouping, after fixing the controls to silence the one-sided filters. Indeed the count of exceptional center-step pairs is at most $(N+1)v+2bhw$. Along any single line $E$ changes at most

```math
       \sum_j\left(\sum_{i=1}^{u_j}(2^i-1)+r_j(2^{u_j+1}-1)\right)
                      \le 2\sum_j(r_j+1)2^{u_j}
```

times by monotonicity. The $i$-th NOT in a group has at most $i-1$ NOT ancestors because the group is ancestor-closed. This gives (5) from (6). If many groups use identical cut patterns, the joint changes in (6) are counted only once.

To justify the interleaving step, discard gates with no path to the answer. Take any retained consecutive link. Every integer in $E$ increases weakly. Consider the first differing input to a NOT in the global order. If its gate belongs to a $`U_j`$, its own ancestor word ties before the last digit, so the difference is an increase. Otherwise every raw path to this input already meets the indicated cut. Indeed, following an uncut path through this gate to the output would need a first subsequent mark. A positive observation cannot have such an ancestor. An ordinary mark or NOT tap would put this gate in its ancestor-closed $`U_j`$.

Now stop at the preceding cut on paths into the differing gate. At each encountered ordinary mark all its own ancestor NOT inputs agree, so the mark increases weakly. An encountered NOT output tap is unchanged. Even an **input** tap whose NOT gate comes later increases weakly, since the input signal has all its ancestors earlier than the current gate and its tapped value is the last digit of the corresponding integer. Thus through the intervening positive gates and earlier fixed NOTs the input under consideration increases weakly. This proves the first-difference claim. When all NOT inputs tie, the same reasoning from the cut to the output prevents a fall. The count of required increases and the rest of the proof are unchanged.
