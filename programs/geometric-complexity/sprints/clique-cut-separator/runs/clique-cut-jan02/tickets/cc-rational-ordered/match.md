# How much of the array an ordered support rule must read

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author method bound. The [orbit obstruction](../cc-rational/support.md#a-limitation-of-even-the-best-equivariant-list) at `e164d7cda9791564bddd32837af59085c47966dd` leaves arbitrary order-dependent choices untouched. Here the rule may distinguish every label, all ties and all encodings, even adaptively. We charge **distinct observed pairs**, and give a matching construction on the examples. A full input scan is polynomial, so this result sets a price within the method.

## Statement

Use the [support lift](../cc-rational/support.md#an-explicit-joint-lift) at that revision, with cutoff $`b\ge2`$ integral and at most $P$ proposed sets. Allow arbitrary real continuous witnesses, reuse and unknown component weights. Choose $`m=\lfloor r/2\rfloor`$, $`1\le s\le m/(2b)`$ and put

```math
 L=\lfloor m/3\rfloor,\qquad K=\lceil 2m/s\rceil .
```

A rule may choose among $A$ procedures with **arbitrary** knowledge of the input. Given this choice and any sequence of at most $K$ indices, producing those supports jointly uses at most $D$ distinct adaptive reads of pair positions. One read may see both whole fields. Everything after the reads, including computation with the labels and advice, is free in this lower bound. Shared reads count once. Giving the rule the common singleton profile, total mass and layout for free is allowed. The lift checking feasibility can still use the entire input for every slot. If the rule alone covers the genuine family below then for every real $`c\ge bs`$,

```math
 \log A+K\log(P+1)+D/c\ \ge\space
 \log\left(\frac{(m)_L}{c^L}\right)
 \ \ge\ L\log\left(\frac{m-L+1}{c}\right). \qquad (1)
```

Here logarithms are natural and $`(m)_L=m(m-1)\cdots(m-L+1)`$. The statement concerns giving the proposed support memberships for use in the component constraints. A different implicit formulation without such a readout would need its own analysis.

With $`s=\lfloor m/(2b)\rfloor`$ and polylogarithmic $b$, take $`c=m/2`$. For polynomial or quasipolynomial $P$ and $`\log A=o(m)`$, some joint readout needs $`\Omega(m^2)`$ distinct pair positions. Thus a single shared precomputation of the list must read quadratically many entries in the worst case. If each support is generated separately the worst cost is $`\Omega(ms)`$ reads, or $`\Omega(s)`$ complete rows. A menu selected with no further reads needs $`\exp(\Omega(m))`$ different lists. A fixed list with no reads needs $`\exp(\Omega(s))`$ individual supports. These conclusions hold even with arbitrary asymmetric order and no bounds on computation between reads.

## An array with copied labels

Use labels $`x_i,y_i,c_i`$ for $`1\le i\le m`$, fixed fillers $F$ of size $`r-m-s`$ and unused labels $E$ to complete the $`3r`$ positions. For each permutation $`\pi`$ take a uniform $s$-set $I$ of indices. Use the mask

```math
 F\ \cup\ \{x_i,y_{\pi(i)}:i\in I\}\ \cup\ \{c_i:i\notin I\}.
```

Let the integer input be $`2^{16r}`$ times the sum of these pair indicators over all $I$, plus the sum over all $r$-masks on the whole ground set. The uniform addition has normalized mass $`\epsilon\le2^{-13r}`$. Thus all pairs are positive, the law has full support, the mass and singleton profile are constant, and every entry fits the [registered fields](../../../../MODEL.md#the-registered-test). Use zero subtracted fields, or the same small cancellation in each field. A rule required on all encodings must succeed here.

Only the readings at $`x_i,y_j`$ and $`c_i,y_j`$ can vary. Each has just two values according as $`\pi(i)=j`$ or otherwise. For instance the clean first reading is $`s/m`$ on a match and $`s(s-1)/(m(m-1))`$ otherwise. Giving both readings for one comparison for free only strengthens the rule.

## What the continuous allocation must reveal

Normalize each positive component. Write $`u_z`$ for its singleton at label $z$, $`z_{ij}`$ for pair values and $`\phi`$ for its cut loss. Only the given conditions $`0\le u_z\le1`$, $`u_z=0`$ or $`u_z\ge1/b`$ according to the support, $`\sum_z u_z=r`$, nonnegative pairs and two-label cut inequalities will be needed. Use the sum

```math
 \delta=\sum_i\big(|u_{x_i}+u_{c_i}-1|+|u_{y_{\pi(i)}}+u_{c_i}-1|\big)
      +\sum_{f\in F}(1-u_f)+\sum_{e\in E}u_e .
```

Each absolute value is at most $`z_{ij}+\phi(\{i,j\})`$ for its two labels, because the two terms are nonnegative and their difference gives the signed deviation. In the clean law each such pair and loss is zero. All these uniform-law pair probabilities and losses are at most one. Thus the component-mass average of $`\delta`$ is at most $`(4m+3r)\epsilon`$. The normalized component masses sum to one by the pair-total equation. The bad components with $`\delta\ge1/(4b)`$ have total mass at most $`4b(4m+3r)\epsilon`$.

In every good component the support contains $`x_i`$ if and only if it contains $`y_{\pi(i)}`$, since their probabilities differ by at most $`\delta`$. The sum of the singleton values on the $x$ labels differs from $s$ by at most $`\delta`$ by subtracting the other labels from $r$. Consequently the sets $`S,T`$ of supported $`x,y`$ indices satisfy

```math
 \pi(S)=T,\qquad s\le |S|=|T|\le bs .
```

Here integrality of the support size gives the displayed endpoints. In particular the proof needs no unlisted inequality bounding a pair above by its incident singleton.

Select good supports until they cover at least $L$ different $x$ indices. While fewer than $L$ are covered, the remaining singleton mass averaged over all components is at least $`(1-\epsilon)2s/3\ge7s/12`$. Bad components can supply less than $`s/12`$ for sufficiently large $r$, since each has at most $m$ such labels. Some good component therefore covers more than $`s/2`$ additional indices. This finishes within $K$ choices even when real weights and the choice of components change at every input.

## Count successful outputs

Fix a procedure and a padded sequence of at most $K$ indices. If this sequence works, take the first $L$ covered rows in label order. Each has its image in the $T$ of the first covering support. These are lists of at most $`bs`$ candidates. A malformed output with fewer rows or excess size need never count as a success.

A read can be simulated by one comparison $`\pi(i)=j`$, deleting repetitions, known answers and constant readings. Stop the simulation early at $L$ new positive replies, counting all such stops as successes. Up to depth $D$, at most $`\binom Dj`$ stopped transcripts have $j$ positive replies since deterministic leaves are prefix free and can be padded by negative replies. Each consistent transcript pins $j$ distinct rows and columns. If $`j\lt L`$, at least $`L-j`$ of the reported rows are still unpinned. Fix any $`L-j`$ of them. Each has at most $c$ possible images. Ignoring the negative replies, there are at most $`c^{L-j}(m-L)!`$ successful permutations, also valid for $`j=L`$.

Sum over transcripts and divide by $`m!`$. For one fixed choice the successful fraction is at most

```math
 \frac{c^L}{(m)_L}\sum_{j=0}^{\min(L,D)}\binom Dj c^{-j}
 \le\frac{c^L}{(m)_L}\exp(D/c).
```

The $`A(P+1)^K`$ possible choices must together cover every permutation. This proves (1). The same calculation bounds success under a uniform permutation for randomized procedures by conditioning on all independent random bits. Exact grid acceptance itself uses no chance of error.

## A paid order-dependent solution on this family

Take an ordered strength-two weighted design of $s$-subsets of the $m$ indices, using the [compression calculation](pools.md#producing-the-list) with degree two. It has $`O(m^2)`$ members. For each member $I$, read the rows of $`x_i`$ for $`i\in I`$ against all $`y_j`$, taking the largest entry with ties broken by label order. Output the indicated mask with these partners, using a dummy proposal if it has wrong size. Include a whole-ground slot for the uniform addition when $`b\ge3`$. At $`b=2`$ instead use another strength-two weighted list of pure masks for the uniform part.

The marked comparison is strict on the examples. Each mask coordinate is a constant, an index indicator or its complement after recovering the matching partners. Thus all pair readings are exact on the compressed list. Arbitrary inputs still face the continuous component checks. This uses $`ms`$ pair reads per nonconstant mask or $`m^2`$ shared, matching the two scales above. The full construction uses polynomially many gates, by direct generation of the designs and at most $`O(m^2)`$ comparisons on $`O(w)`$-bit differences for field width $w$ when shared, followed by polynomially many mask wires. The [lift charge](../cc-rational/support.md#an-explicit-joint-lift) applies, polynomial for constant $b$ and quasipolynomial for polylogarithmic $b$.

## Comparison and checks

The earlier [switch example](../cc-rational/switches.md) at `e164d7cda9791564bddd32837af59085c47966dd` uses many laws at one array and imposes compatibility with each. Here the **arrays vary**, and one arbitrary feasible continuous allocation per array suffices. For a different observation model compare [Alon, Beigel, Kasif, Rudich and Sudakov, Theorem 1.1](https://www.cs.tau.ac.il/~nogaa/PDFS/abkrs.pdf#page=3) on nonadaptive subset queries to determine a matching. Our reads are adaptive and individual, and the required output can leave the permutation undetermined. The transcript bound above is elementary and independent of that theorem.

Run `python3 -B matches.py` for the [exact checks](matches.py) on 432 profiles with encodings, 129 stopped transcripts and 22 rotating support families. The profile cases include a smaller example outside the asymptotic parameter range solely for checking the pair formula. [Match.lean](Match.lean) checks alignment from the two deviations and selection of a good support from the remaining mass bounds. Both declarations on Lean 4.19.0 report only `propext`, `Classical.choice` and `Quot.sound`. The construction, averaging, counting and uniform cost are author derivations awaiting independent review. Priority remains open.
