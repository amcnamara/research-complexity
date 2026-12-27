# Pricing only the scalar answer after arbitrary redesign

**SYNTH · circuit.** The [hour-three decision](https://github.com/amcnamara/research-complexity/blob/76ade5f30716fcf83726aa5f753b6155c06051d0/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-174842-hour-three.md) asks for the cost after discarding the old transcript. Here are two minima with **the same local requirements** and a price comparison up to an additive $`O(P\log^2 P)`$. Both minimize from scratch. Only one monotone circuit for the final decision is needed. The difference is whether earlier hypothetical bits can be parameters of later tests. This compares arbitrary scalar redesign at degree eight without transferring any prediction hypothesis from the supplied implementation.

Use [the experiment and notation](conversion.md#fixed-experiment), $`m=2^k-1`$, $`N=m+1`$ and $`k\le\lceil\log_2 P\rceil`$. In particular $`C_k,A_m`$ are the unrestricted and parallel **minimum total sizes** for the two legal signs. The following characterization works for any two disjoint promised classes $U,V$ on which we require one and zero. Here $U,V$ are the two full closures. Optimize all the choices together.

## One controlled decision, and a problem at every split

A positive binary DAG may read the raw word $X$ and $k$ **control** bits. For a rank $`0\le j\le m`$ supply those controls as the bitwise complement of its binary representation of length $k$, most significant first. Denote by $`D(X,j)`$ a single output. All rank choices use the same gates. The controls are formal inputs for this minimization only. In the actual circuits below we generate them and pay the unary and binary costs.

The complete balanced tree has leaves $0,\ldots,m$. A split $i$ divides a node at the boundary between $i-1$ and $i$. Each $`1\le i\le m`$ occurs just once. Its ancestors prescribe a prefix of the rank bits. Call the test for this split $`t_i(X)`$. We require

```math
\begin{array}{ll}
D(x,0)=1 & x\in U,\\[0pt]
D(y,m)=0 & y\in V,\\[0pt]
t_i(x)=0 & x\in U,\ D(x,i)=0,\\[0pt]
t_i(y)=1 & y\in V,\ D(y,i-1)=1.
\end{array}
\qquad (9)
```

In particular the last two lines define a monotone **separation** problem for each split. The negative words with the indicated value require a high test output. The positive words with the indicated value require a low one. There is no other demand on that test. Every demand concerns a legal input, including when the proposed prefix would never be reached by the final circuit.

* In the **staged** minimum $`L_k`$, at each depth $`a=0,\ldots,k-1`$ expose one wire $`g_a`$ reading raw inputs and at most the first $a$ controls. At a split $i$ of this depth, fixing those controls to its prescribed complementary prefix defines $`t_i`$. The stage outputs may share arbitrary gates with one another and with $D$. The input condition is syntactic, including paths masked by constants.
* In the **raw** minimum $`R_m`$, expose all $m$ tests simultaneously on wires reading no controls. All sharing, including with $D$, is allowed subject to this restriction.

In both cases minimize binary gates in this **one** positive DAG satisfying (9). No NOTs are used inside that DAG. At $k=0$ the models reduce to one monotone decision and the control comparisons are unnecessary. There is no requirement that the chosen ranks, outputs, raw tests or any internal gate match those of a given circuit. In contrast to [the all-decisions price](https://github.com/amcnamara/research-complexity/blob/c8baaf23259b856a29b93f099421feed0055a27c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-joint-cost/rank.md#joint-and-maximum-costs), we pay for one decision with its controls. Sharing inside its rank-dependent gates need never be opened. Nor is a common order imposed on the $m$ tests.

## Bounds in both directions

For all $k$ the following hold, with $`N=2^k`$.

```math
\begin{aligned}
C_k&\le L_k+k, & L_k&\le C_k+6k+2,\\[0pt]
A_m&\le R_m+4m-k, & R_m&\le A_m+6Nk(k+1)/4+2(m-k) .
\end{aligned}
\qquad (10)
```

In the second line one could keep the smaller cost of a particular implementation. More precisely when obtaining a staged DAG from a circuit with exactly $k$ NOTs use its binary count plus $6k+2$. With at most $k$ one can pad with unused NOTs on constants before the construction. We give costs for binary AND and OR throughout, with unary gates included in $C_k,A_m$.

### The scalar search

At the current interval $[l,h]$ with split $i$ go right upon $`t_i=1`$ and left otherwise. On positives the left endpoint always gives $D=1$, since moving right requires $`D(x,i)=1`$. On negatives the right endpoint always gives zero, since moving left requires $`D(y,i-1)=0`$. At a leaf use $D$ there. These two inductions prove every legal answer by (9). This search does not require $D$ to decrease in the **integer** rank, or the tests to be nested. Positivity in the complementary controls alone gives only a partial order. For example take $k=2$, $D$ equal to the second control, so its four values are $1,0,1,0$. On a positive the tests $0,1,0$ meet the positive conditions, but their count is one and that decision is zero. Search instead ends at two. This example can include negatives by ANDing $D$ with an independent raw bit separating the two signs.

For a staged DAG just negate each $`g_a`$ once to generate the next control, yielding the first inequality. For a raw DAG negate all $m$ tests in parallel. Form the two child flags per split as in [the prefix decoder](prefix.md#charge-a-completion-just-where-it-is-used). The OR of the left-child flags at a depth is exactly its control. The charge is $m$ unary gates and $`2m+(m-k)`$ binary. This gives the other circuit upper bound.

### From an unrestricted circuit, without opening shared gates

With $k$ actual NOTs form the cut DAG by using control bits for the NOT outputs. For the following proof only, write $r$ for the true integer of the NOT inputs. Let $l,h$ start at $0,1$ and track whether the actual prefix is strictly larger than, or at least, the proposed prefix. At a stage with cut producer $p$ and **next** control $z$ expose and update by

```math
g=l\lor(h\land p),\qquad
l'=l\lor(g\land z),\qquad h'=g\lor(h\land z).
```

The test $g$ uses no current or later control. At a strict mismatch $l=h$ the test is that common bit and the state persists. At a tie $p$ is the true next bit. Then $g=p$, $`l'=p\land z`$ and $`h'=p\lor z`$ give precisely the updated comparisons. In particular at split $i$ the test is $`[r\ge i]`$ even when the proposed prefix is wrong. At the end use $`D=l\lor(h\land F)`$ with frozen answer $F$. For any guess $j$ this equals one below $r$, zero above $r$ and the true answer at $r$. This proves (9) and uses six extra gates per level and two at the end. Frozen producer values after a mismatch can be arbitrary. Compare the fixed-prefix comparison used by [HOST](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#extract-from-disjoint-pieces-without-paying-for-copies-of-a-gate) and [GLOBAL](https://github.com/amcnamara/research-complexity/blob/cbd7efb2520e767995b9eb0a97c1aa3348e1530e/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-residual/counter.md#precisely-which-extraction-is-tested). The recurrence here exposes all split tests as $k$ controlled outputs in one DAG.

### From a parallel circuit, without opening the decision for every rank

Pad to $m$ parallel NOTs on arbitrary producers with additional zeros as necessary. Sort those producer bits and one more zero, retaining comparator inputs. Let $r$ be their population. As raw tests take the $m$ descending thresholds $`[r\ge i]`$. The threshold at $N$ is zero. Supply the complementary bits of the proposed rank $j$ as controls. From the controls alone generate every comparison $`[j\lt i]`$, $1\le i\le m$. Recurse on the suffix. For a leading complement $z$ and suffix value $u$ of range $0,\ldots,b-1$, the required low comparisons are $`z\land[u\lt i]`$, the middle is $z$, and the high comparisons are $`z\lor[u\lt i]`$ for $1\le i\lt b$. This costs $`2(m-k)`$ binary gates in total by summing $2(b-1)$.

Run the [reverse comparator identities](conversion.md#converse-at-the-exact-not-count) with these comparisons as proposed complements of the descending sorted bits. Use one for the complement of the last zero. At $j=r$ every inversion is exact, so substituting into the old positive continuation gives the old output $F$ at that rank. **Use $D=F$.** Off the selected rank the proposed sorted complements decrease with $j$ and all reverse gates and the continuation are positive. Thus $F(X,j)$ is nonincreasing in $j$ and correct at $r$, which suffices for (9). The sorter and reversal use $`6Nk(k+1)/4`$ gates and the suffix comparisons add $`2(m-k)`$.

For an optional normalization use instead

```math
D(X,j)=[r\gt j]\lor([r\ge j]\land F(X,j)).
```

Using the sorted thresholds $`T_i`$ and comparisons $`H_i=[j\lt i]`$, take $`[r\gt j]=\bigvee_{i=1}^m (T_i\land H_i)`$ and $`[r\ge j]=\bigwedge_{i=1}^m(T_i\lor H_i)`$. The latter forbids $r\lt i\le j$. These two expressions and the final calculation cost at most $4m$ gates. For $k\ge1$ the extra cost including the suffix recursion is then at most $`6Nk(k+1)/4+6m`$. This yields $`\sum_{j=0}^m D(X,j)=r+F(X,r)`$ with only a **controlled** way to obtain each term. Demanding all those terms as separate wires could increase size. Nothing forces the count of arbitrary tests satisfying (9) to equal this normalized population minus the answer.

## What an actual separation of prices would require

The two representations have additive errors $`O(P\log^2 P)`$ or smaller in the full range. Thus $`C_k\le P^8`$ implies $`L_k\le P^8+6k+2`$. A jointly redesigned raw representation below $`P^8-4m+k`$ suffices for a literal equal-cap conversion. Conversely failure at that cap would require **every** raw design to exceed that last threshold. A raw representation within $`O(L_k+P\log^c P)`$ for some fixed $c$ would give the requested asymptotic price for the two closures. No old transcript appears in this criterion. The same comparisons hold for $`P^a`$ with fixed $a\gt1$, with the actual additive charges in (10).

Here is a necessary quantitative feature of any polynomial gap. Suppose $`C_k\le P^a`$ but $`A_m\gt P^b`$ for fixed $b\gt a\gt1$. Take **any** staged representation of size $`s\le P^a+6k+2`$ and its controlled decision $D$. Suppose a raw DAG of cost $`u\le P^b/2`$ solves all but $h$ of the $m$ split problems in (9) for this $D$. For each missing split, specialize the staged prefix, at cost at most $s$. Include the shared decision once at cost at most $s$. Therefore

```math
P^b\lt A_m\le u+(h+1)s+4m-k,\qquad
h=\Omega(P^{b-a}).
```

Even the missing problems can be solved jointly at a cheaper price if available. In particular if the staged size is $`P^{a+o(1)}`$ and $`A_m=P^{a+1-o(1)}`$, taking $`u\le A_m/2`$ forces $`h\ge P^{1-o(1)}`$ by the same estimate. An obstruction to a few particular tests of one supplied design gives no such conclusion. For $b=a$ the displayed numerical comparison still holds without a growing lower bound on $h$.

On [the paired prediction examples](obstruction.md) the unrestricted and raw minima both have cheap solutions. In fact even the same fixed total extension can be used on this host at additive linear cost by [CHECK's local hull map](https://github.com/amcnamara/research-complexity/blob/de55634e3846fbf18b511be095f06b05d4f2645f/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/independent.md#a-local-map-into-the-promise). The map uses positive gates only, totaling at most $434v$. This preserves parallel depth because the map has no NOT. It computes the greatest monotone extension when followed by either separator. Preserving a particular supplied whole-cube answer remains a different issue.

## An intermediate number of layers

There is also a tradeoff between the two endpoints which preserves even all old wires. Partition the $k$ ordered NOTs into $h$ consecutive batches of lengths $`k_j`$, $`1\le h\le k`$. Give each positive gate the index of the batch of its latest reaching NOT, or zero if there is none. Reaching here is in the cut DAG, with a direct NOT output treated as a cut. In each batch open only its own NOTs by [the marked-gate construction](conversion.md#a-gate-by-gate-upper-bound). All earlier actual signals may feed this batch as inputs. Only gates of its own index with a path to a NOT in this batch need table copies. Such a gate cannot be copied by another batch, where either it is unavailable or all its dependencies are earlier. For $B$ original binary gates and $`M=\sum_j(2^{k_j}-1)`$ this gives

```math
\text{NOTs in layer }j\le 2^{k_j}-1,\qquad
\text{binary gates}\le(1+2^{\max_j k_j-1})B+2(M-k).
```

Conversely invert each batch with the shared [joint inverter](conversion.md#converse-at-the-exact-not-count), at total cost added $`O(\sum_j k_j 2^{k_j})`$ and at most $k$ NOTs after replacing all old ones. The converse permits arbitrary raw monotone production over the original inputs and earlier layer outputs.

For balanced batches at fixed $h$ and $`k=\ell-t`$ this gives total size $`O(P^a(1+(P/2^t)^{1/h}))`$ from size $`P^a`$, with at most $`O_h((P/2^t)^{1/h})`$ NOTs. In particular for $h=2$ at eight this is $`O(P^{8.5})`$. For every fixed $`\epsilon\gt0`$ choose $`h\gt1/\epsilon`$ to fit the literal $`P^{a+\epsilon}`$ eventually. At each such fixed depth, growing savings give $`o(P^{1/h})`$ total NOTs. Conversely for any $h$ fixed, $`o(P^{1/h})`$ total NOTs in $h$ layers invert to at most $`h\lceil\log_2(1+o(P^{1/h}))\rceil=\log_2 P-\omega(1)`$ NOTs with a sublinear or near-linear additive term. More precisely for total count $q$ the number is at most $`h\log_2(1+q/h)+h`$ by concavity, with $`O(q\log(q+1))`$ added gates. Thus intermediate layers preserve the growing-saving question at an arbitrarily small fixed increase in exponent in both directions. This does not achieve the same increase with a single layer.

## Checks and proof boundary

Run `python3 -B scalar.py` in this directory. [The finite checks](scalar.py) give 102,720 comparisons of staged split cuts with their prescribed thresholds, 960 scalar inputs, 4,436 cases of (9) for complete trees through eight leaves, and 7,871,588 recovered or proposed inversion bits through fifteen parallel slots. Binary search succeeds throughout. Counting in place of search fails on 1,340 cases, each with an increase in its decision sequence. The inversion test checks exactness at the true population and weak decrease for all proposed ranks. All old wires agree over 1,792 input cases in 28 balanced batch conversions, with a direct path from each NOT to every later one.

[Scalar.lean](Scalar.lean) verifies the endpoint and leaf implications, the two possible comparison updates and the optional clamp on both signs. Run the [Lean replay command](obstruction.md#verification) with `Scalar.lean` replacing `Ordered.lean`. The first four declarations reported no axioms and the clamp lemmas only `propext` and `Quot.sound`. The representation equivalence, size bounds, batch accounting and asymptotics remain hand proofs awaiting independent review.
