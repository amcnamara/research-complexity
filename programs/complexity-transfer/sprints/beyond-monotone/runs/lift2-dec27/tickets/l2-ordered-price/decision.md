# The price of using the first supplied score as the decision

**SYNTH · circuit · candidate.** In the ordered-law conversion, the cost $`O(PM^2s)`$ can be necessary even if one replaces all samples, computes no means and implements only the adjacent separations for a decision based on the first supplied score. There is a matching obstruction for a monotone choice of leaf even when the only required output is the answer at that leaf. The lower bound concerns a specified way to use a supplied witness. Optimizing the witness or using raw ports to redesign the decision remains open.

## Assumptions and conclusion

Keep [the experiment at the assignment pin](https://github.com/amcnamara/research-complexity/blob/5219a27e2db614cd4cc92c3671e4c28d5094e50a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-dependence/conversion.md#fixed-experiment) on the [simultaneous host](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md). Use one admissible set of constants with $`J_0=1000\Delta`$, the ordered cycles and requests of [ESCAPE](https://github.com/amcnamara/research-complexity/blob/52da50d3059db28908fdd0e65b20b7160a72b097/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/groups.md#model-constants-and-dependencies), and the lexicographically first valid labelled construction in that order at each sufficiently large $v$, before budgets. Charge the first core vertex only. Every fixed choice works here. Each vertex has sixteen ports for its four address bits. There are $P=16v$ ports. Require one on every superset of a coherent row of a single edge assignment and zero on every subset of a single Bob column. Its tuples have addressed entries of common two-cell edge tables summing to the charge at that vertex modulo two. Write $U,V$ for these closures. Decisions are exact with all other answers free. Charge each binary AND and OR and each unary NOT including input negations once in the physical DAG, including all producers. Depth, fan-out, constants, wires and inputs are free.

For a binary monotone test $T$ let $`\Delta(T)=\mathbb E_\mu T-\mathbb E_\nu T`$, with arbitrary probability laws on $U,V$ respectively. Minimize the greatest such gap over tests of size at most $s$, restricting to laws with nonnegative gap on **every** test in this class. This is $`\eta_s`$ of [equation (11)](https://github.com/amcnamara/research-complexity/blob/5219a27e2db614cd4cc92c3671e4c28d5094e50a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-dependence/evidence.md#a-quantitative-test-using-distributions-without-fixing-the-rank).

Fix $`s=\lfloor P^b\rfloor`$ for $`b\gt3`$, a power of two $`1\le M\le2P`$, and suppose $`\eta_s\ge1/M`$. For every sufficiently large such instance there are lists of $`O(PM^2)`$ tests each of size at most $`s+O(P^2)`$ with means $p,q$ satisfying

```math
p(x)-q(x)\ge\delta,\qquad p(y)-q(y)\le-\delta
\quad(x\in U,\ y\in V),\qquad \delta=1/(8192M). \qquad (4)
```

Thus the supplied gap loses a constant factor. No exact preservation of the individual cap $s$ is claimed. If an exact test cap $S$ is needed, start with $`\eta_{S-cP^2}\ge1/M`$ for a sufficiently large constant $c$, taking $S$ of the above order. The argument for [packing](packing.md) only needs $`s=\Theta(P^b)`$. The source condition for a growing saving is hypothetical. An unconditional instance with $`M=\Theta(P)`$ is given below.

Choose the lists so that the following holds for **every** decision rule of the specified form. Use $m+1$ leaves numbered zero through $m$. Write

```math
D(X,j)=d_j(\widetilde p(X)),\qquad
|\widetilde p(X)-p(X)|\le\delta \quad(X\in U\cup V). \qquad (5)
```

Each $`d_j`$ is a nondecreasing Boolean function of one real number. All cutoffs, tie choices and constants are free, even after seeing the lists. An exact score is allowed. Approximation can be adversarial and need only meet the displayed tolerance. No implementation cost of (5) is used for the following lower bounds.

* **Adjacent separations.** Require the endpoints and adjacent conditions of [the scalar comparison (9)](https://github.com/amcnamara/research-complexity/blob/5219a27e2db614cd4cc92c3671e4c28d5094e50a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-dependence/scalar.md#one-controlled-decision-and-a-problem-at-every-split). For some split, even a single positive test meeting its conditions costs $`\Omega_b(PM^2s)`$. This applies to simultaneous tests, to staged tests at their prescribed prefix, and even to unrestricted circuits for a test ordered just on the paired copies. No monotonicity in the leaf number is needed.
* **Actual leaf only.** Suppose $`d_j(1/2)`$ is nonincreasing in $j$. A circuit producing a leaf index $`r(X)`$, correct only in the sense $`D(x,r(x))=1`$, $`D(y,r(y))=0`$, with $`r(y(w))\le r(x(w))`$ on the [two copies](packing.md#the-two-legal-copies), costs $`\Omega_b(PM^2s)`$ for polynomially many leaves. This includes adaptive binary search using arbitrary monotone tests at the reached nodes. Even if the decisions themselves cost nothing, finding a usable index is expensive. If a circuit never supplies such an index or equivalent path, this inference requires a separate proof.

The usual binned method really has these properties for exact scores. Take $`J=1/\delta`$ bins for $q$, indexed from zero, with boundary ties going right except that one is put in the last bin. Use $`d_j(p)=[p\ge(j+1/2)/J]`$. Equation (4) implies correctness even at the endpoints. Each split $i$ has a valid test $`[q\ge i/J]`$. Sorting both lists once by [positive comparators](https://github.com/amcnamara/research-complexity/blob/5219a27e2db614cd4cc92c3671e4c28d5094e50a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-dependence/conversion.md#converse-at-the-exact-not-count) costs $`O(PM^2\log^2(PM+2))`$ additional gates. Counting every producer once, $`J-1`$ parallel NOTs or $`\log_2 J`$ adaptive NOTs suffice at total $`O_b(PM^2s)`$ by parallel interval flags or a balanced binary selector. Thresholds are read from the sorted counts. The lower bounds also apply if the converter supplies much cheaper gates for the decisions by some other means, as long as their values satisfy (5).

## Putting the hard score inside a full witness

For arbitrary laws set $`a=\max_T\Delta(T)`$ and $`b'=\max_T(-\Delta(T))`$ for the individual class. Add mass $b'$ to the positive top and the negative bottom, normalizing by $1+b'$. Every nonconstant test then has gap $`(\Delta(T)+b')/(1+b')`$. Constants retain gap zero. Thus $`a+b'\ge1/M`$. Against any distribution of legal pairs the best difference of two tests earns this much on the marginals. By finite minimax there are means $u,v'$ of individual tests with $`(u-v')(x)-(u-v')(y)\ge1/M`$ everywhere on $`U\times V`$. This is the original ordered-law step.

Let $`\tau`$ be the midpoint between the least positive-class score and the greatest negative-class score of $u-v'$. Replace the two means by $`(u+\max(0,-\tau))/2`$ and $`(v'+\max(0,\tau))/2`$, using mixtures of constants. The signed scores are now at least $`1/(4M)`$ on $U$ and at most $`-1/(4M)`$ on $V$. Round each mean by sampling

```math
T_0=2\cdot2048\cdot31BM^2,\qquad B=P/8,
```

tests independently, as in [the estimate in (11)](https://github.com/amcnamara/research-complexity/blob/5219a27e2db614cd4cc92c3671e4c28d5094e50a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-dependence/evidence.md#a-quantitative-test-using-distributions-without-fixing-the-rank). The probability of any deviation above $`1/(16M)`$ is bounded by $`4\cdot2^P\exp(-T_0/(128M^2))\lt1`$. Fix successful lists with means $u_0,v_0$. Their difference has the required signs with magnitude at least $`1/(8M)`$. All choices are nonuniform, with no runtime randomness.

Use the hard mean $H$ of [the packing calculation](packing.md), whose uniform list has exactly $T_0$ entries. Omit the one port $z$ there from the weight, writing $E,G$ for weight at least $h$, strictly above $h$ respectively. On the middle weight $h$ there is a positive test $F$ deciding both promised classes in $`O(P^3)`$ gates. Here is why omitting $z$ is harmless.

Use [ESCAPE's total span extension](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bounds.md#a-fixed-total-extension-and-a-growing-budget). For each enabled tuple take the vector with charge on a common target coordinate and ones on its addressed edge cells. A coherent row sums to the target unit. A covering table gives a functional with value one on the target and zero on all enabled vectors. Membership is increasing on the full cube and has an ordinary circuit of size $`O(P^3)`$ by successive pivot insertion. Compute both cofactors at $`z=0,1`$, with both signs of internal wires. For every other port use the test for at least $h$ ones among the remaining ports excluding both that port and $z$ as its negative literal. At weight $h$ these are exact. Prefix threshold tables cost $`O(P^2)`$ per deletion. Combining the cofactors as $`F_0\lor(z\land F_1)`$ is exact there by monotonicity of membership. This also works on middle words outside the two copies.

Write $`C(f)=G\lor(E\land f)`$ on each test in a list. Every operation with a mean denotes entrywise action followed by averaging. For $`\rho=1/(1024M)`$ define

```math
\begin{aligned}
4p&=(u_0\lor E)+(u_0\land G)+C(H)+C((1-\rho)/2+\rho F),\\[0pt]
4q&=(v_0\lor E)+(v_0\land G)+C(H)+C(1/2).
\end{aligned} \qquad (6)
```

Each quarter has length $T_0$, divisible by $2048M$, so the last terms use just copies of $F$ and constants. Every entry has size at most $`s+O(P^2)`$ because $`b\gt3`$ and the only additions to a large test are thresholds and clipping. Above or below the middle weight the difference is $`(u_0-v_0)/4`$. At the middle it is $`\rho(F-1/2)/4`$, proving (4). In particular on the two legal copies

```math
 p(x(w))=\frac12+\frac{H(w)-1/2}{4}+\delta,\qquad
 p(y(w))=\frac12+\frac{H(w)-1/2}{4}-\delta .\qquad (7)
```

On the low side of (1) even $`\widetilde p(x(w))`$ lies below $1/2$. On the high side even $`\widetilde p(y(w))`$ lies above $1/2$. The extremes exist for each table. For example take $t=0$ with signs giving $`A_c\le1/2`$, then $`t=2048M`$ with the opposite signs. The gap on each side in (7) before approximation is at least $`3\delta`$.

## Why changing just the tests fails

For adjacent separations the endpoint demands are $`D(x,0)=1`$ on positives and $`D(y,m)=0`$ on negatives. They force $`d_0(1/2)=1`$ and $`d_m(1/2)=0`$ by the two extremes. Somewhere $`d_{i-1}(1/2)=1`$ and $`d_i(1/2)=0`$. The adjacent requirements at this one split are

```math
D(x,i)=0\ \Rightarrow\ t_i(x)=0,\qquad
D(y,i-1)=1\ \Rightarrow\ t_i(y)=1 .
```

So $t_i$ vanishes at the upper copy of every low word and fires at the lower copy of every high word. Its order on paired copies forces (1) on the lower copies. Thus one such test already has the full lower bound. If its controls are earlier proposed answers, fix them to the prescribed prefix. No physical gate is copied. This proves the first assertion even for a newly chosen sequence of first-score thresholds.

For actual leaves, consider $`d_{r(y(w))}(1/2)`$. It must be zero on high words by correctness on the lower copy. On low words $`d_{r(x(w))}(1/2)=1`$ by correctness on the upper copy. The two ordering hypotheses force $`d_{r(y(w))}(1/2)=1`$ there as well. Its complement is exactly a valid output for (1). Computing this complement from a binary leaf index is just a constant cut taking $`O(\log(m+2))`$ ordinary gates, since the pivot answers are nonincreasing. Adaptive search with a monotone raw test at each reached prefix has ordered ranks by the first different branch, even if a later answer falls. In particular the bound applies to a branch string already present as the actual inputs of the physical NOTs, without freezing any unvisited branch. This proves the second assertion. The cost of a circuit that only returns the legal sign by unrestricted redesign is a different question.

## Scope, unconditional control and escape

For $`M=2^{\lceil\log_2(P+1)\rceil}`$ one can take the same premise at every sufficiently large order. Clip the total span decision to each single raw weight $j$ by using deletion literals at weight $j$, zero below and one above. Each such positive test costs $`O(P^3)`$. On an ordered pair of laws its gap is positive-class mass at $j$ plus the nonnegative tail gap at $j+1$. Some mass is at least $`1/(P+1)`$. This gives $`\eta_s\ge1/M`$. Alternatively the mean of all $P+1$ clipped decisions minus the mean of the $P$ positive weight cuts padded by one zero is the total decision divided by $P+1$. These lists before inserting (6) have joint cost $`O(P^4)`$. On this very same promise the known [grouped selector](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md) even gives $`O(P^7)`$ at $`\lceil\log_2 P\rceil-5`$ NOTs. The control by itself has only constant savings.

The common $C(H)$ in (6) cancels. Replacing both occurrences by the same clipped constant keeps **every signed score exactly**, including outside the promise. Replacing them by zero also works. A converter seeing the construction may just use the earlier $u_0,v_0$. Accordingly this is a limitation on preserving the separate means, the supplied first-score decisions or the corresponding ordered paths. It leaves open both reweighting solely for signed separation and choosing a different witness from the original game. In particular it gives no lower bound for arbitrary redesign from the law hypothesis alone.
