# Which information survives a merger at the history cut?

Use the [same native length, gates, prefix and signed answer](history.md). Write $`K(B)`$ for the set of **raw** negative labels of an internally consistent proof $B$ of $H$. A history proof restricts the available answer proofs to those with no opposite to any of its leaves. Two restrictions are identical if these sets of answer proofs agree on a **common, fixed** answer list. We can discard unused proofs, provided a successful pair remains at each required input. This is equality of rows of a compatibility matrix. It need not imply equal raw projections, equal history enablement functions, or syntactically identical gates.

## An exact test using sets of negative labels

For a realized word $u$, call $z$ minimal if $`F(z)=1`$, $`u(z)=u`$ and no proper subset is true with that word. Every true $x$ contains some such $z$ with its word. The finite minimum can depend on $x$. Define a list of masks $T$, each a fixed set of raw labels. Require that for every minimal $z$ there be a mask and a proof $B$ of **true signed literals** at $`z,u(z)`$ such that

```math
K(B)\subseteq T,\qquad z\cap T=\varnothing . \qquad (6)
```

For every $T$ use $`y=x\setminus T`$ in a branch. Write $`H^*(y,T,u)`$ for the positive raw leaves set to $y$, negative raw leaves set to the indicator of $T$, and formal literals read with their true signs. This raw substitution is the monotone subcircuit of [Jukna and Lingas, Section 2 and Lemma 2.2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.41/LIPIcs.STACS.2019.41.pdf#page=5). We apply it with a retained word whose correctness after deletion must itself be checked. Negative formal signs use the shared positive inputs of the retained NOTs at the **outer** input. Compute

```math
P(x,u(x))=\bigvee_T\Big(G(x\setminus T,u(x))\land
 H^*(x\setminus T,T,u(x))\Big). \qquad (7)
```

**Exact criterion.** Condition (6) is necessary and sufficient for (7) to equal $F$. At $M$ masks the total size including the prefix is at most $`B_{\rm pre}+q+M(2B_{\rm src}+2q+1)`$ with $`B_{\rm src}`$ binary source gates. Wiring to zero or one is free. Each branch takes both polarities of the binary gates, the factors, their conjunction with the answer and at most one output OR. This charges no extra NOTs and computes one common circuit.

* If a branch holds at $x$, its guard recovers $`u(y)=u(x)`$ by (1) in [the history proof](history.md). The supplied negative raw vector is bounded above by the true negative vector at $y$. Restoring all signs can only increase the answer. Thus $`F(y)=1`$ and $`F(x)=1`$. At a minimal $`x=z`$ this forces $`y=z`$. Every enabled proof of the masked answer then gives (6).
* Conversely take $z$ below a true $x$ with the same word. At $z$ the branch from (6) holds, since its guard sees $z$ and all proof literals hold with the supplied signs. Moving to $x$ preserves the formal values and their complements. Increasing just the raw positives preserves the branch. No assumptions about contradictory terms of $H$ are required.

Equivalently, one mask gives one rectangle of minimal inputs versus answer proofs with **no raw conflict across the rectangle**. Use rows $z$ avoiding the mask and columns $B$ with $`K(B)\subseteq T`$. Only the witness pair for each row has to be literally true there. Conversely for such a rectangle take the union of the negative sets of its columns. This equivalence concerns the minimum number of masks in (7), using all proofs of the signed DAG actually evaluated there. A pruned list can still supply a sufficient cover. Other positive continuations can be much smaller.

## When the history rows themselves suffice

Suppose a true $z$ has the property that all enabled history proofs at $z$ contain all its raw edges. Then an enabled compatible pair at $z$ already has all answer literals true, since its history contains $z$ and every true formal input. A rectangle of mutually compatible history proofs versus answer proofs covering some of these pairs yields one mask, the union of all the answer columns' raw negative labels. It avoids each covered $z$.

In particular a class of identical restrictions supplies one such rectangle. The same argument works for any cover by compatible rectangles, even overlapping ones, covering just **one enabled pair per required input**. A table need never compute the history class predicates. It can implement (7) directly. If for every true $x$ there is such a covered $`z\subseteq x`$ with $`u(z)=u(x)`$, this suffices on the whole cube. The same conclusion restricted to a subset of true inputs gives completeness on that subset and soundness everywhere.

**Weight transcripts.** Suppose $`u(x)`$ depends only on weight, with a jump at $`w\ge d=\binom k2`$. Take the consecutive intervals of constant transcript from $w$ through $n$. At the first weight $a$ of each interval all enabled history proofs contain the whole input by (1). A true graph later in that interval has a true $a$-edge subset by keeping an actual clique and filling up to $a$. Thus it suffices to cover the true inputs **at the first weights alone** for correctness throughout $`[w,n]`$. The masks need no interval selector on top of the given prefix. If $`w=d`$, this suffices for the entire function. At a lone interval with a fixed transcript, freezing that word in (7) gives a positive circuit correct throughout that interval.

**Growing savings on native lengths.** Suppose for every large triangular $n$ there is a polynomial ordinary source with a weight transcript, a jump in the central third, and polynomially many compatible rectangles covering the starts from that jump onwards. One fixed polynomial must work, and suppose $`\lceil\log_2 n\rceil-q(n)\to\infty`$. Polynomially many distinct restrictions are sufficient for the rectangle hypothesis. These assumptions imply a growing saving for the entire native family.

Indeed use the assumption at $`V=7v`$ vertices and $`N'=\binom V2`$ inputs, with $`c=3v`$ new core vertices and $c$ spares. Complete the core, join it fully to the old vertices and to the spares, and give the spares no further edges. The new threshold is $`c+k`$. A spare participates only in cliques of size at most $`c+1`$. On the remaining vertices the new threshold is attained exactly on original true inputs. The number $`cv+\binom c2+c^2`$ of fixed ones exceeds $`2N'/3`$ for large $v$. Hence every padded input lies above the indicated jump. Use (7) with this fixed wiring. The size stays polynomial and $`q(N')`$ still gives a growing saving since $`N'=\Theta(n)`$. This is [NATIVE's sevenfold padding](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/padding.md). It may change the prefix and the length at which its cost is measured.

Equivalently for the **existence** of a polynomial implementation with a weight-only retained transcript and a growing saving, one can ask for the above rectangular condition at a possibly larger fixed source exponent. In the other direction, given such an implementation, use its retained prefix and its positive continuation as the source. Every answer proof is positive, so one rectangle suffices. A central jump is forced eventually by the sparse matching premise and the central restriction at the end of [the history argument](history.md). This converse makes no assertion about the tables of an arbitrarily supplied source, nor about nonsymmetric implementations.

There is also a single-interval variant. A polynomial cover at the start of **one** interval of growing length beginning in the central third gives a growing positive band by freezing the word. By the [same padding and interval selector](https://github.com/amcnamara/research-complexity/blob/0ae8955d5f5a5e9553b4fc487a036189a67af819/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-orbits/padding.md), at the larger length a band of width $D$ gives $`\lceil n/D\rceil`$ copies and at most $`\lceil\log_2\lceil n/D\rceil\rceil`$ NOTs on the smaller length. This implication needs neither a small original $q$ nor a cover at the other starts. It needs a width tending to infinity under a single polynomial cost bound.

## What is lost in passing to identical restrictions?

For **arbitrary** histories, if every pair of retained history proofs in the same class agrees on raw support on a test set $U$, then $`W_U`$ is bounded by the number of classes. More generally multiply that count by the largest number of different projections to $U$ within one class. Thus (5) from [the arbitrary-prefix proof](history.md) still applies with that product. With a polynomial positive continuation and polynomially many classes, a test set with superlogarithmically many endpoints along a subsequence forces one class to hide exponentially many keys in $r$ up to the polynomial divisor. In particular a fixed answer list containing a singleton negative test for each label of $U$ with no negative formal leaves exposes all of $U$. Only compatibility matters for these tests, even if the answering proof's positive leaves are currently off.

At the central jump, one can replace singleton tests by $t$ nonempty disjoint negative sets, each of at most a fixed $b$ raw edges, coming from answer proofs with no conflicting formal negative on that word. There are $`2^{\Omega_b(t)}`$ distinct restrictions for growing $t$. Choose the clique vertices uniformly. Each test misses the clique edges with probability bounded below by a positive constant depending only on $b$, since all its endpoints can lie outside the clique. For some clique a constant fraction of tests survive. Keep $l$ surviving tests with $`l\le w-d`$ and $`bl\le n-w`$, still $`l=\Omega_b(t)`$ since $`t\le n`$. For each subset of them take one designated edge in each chosen test and none in the other selected tests. Fill to weight $w$ outside their union and the clique, possible by both inequalities. Compatibility with those columns recovers the subset. This bounds **distinct rows**. Counting all rows need not bound the minimum witness rectangle cover from below.

### A block and a product give opposite costs

Take a positive continuation $A$ at a weight-only prefix with a central jump. For a concrete polynomial example under the ordinary size assumption, select the exact weight with $`q=\lceil\log_2(n+1)\rceil`$ NOTs. Precompute positive thresholds for every weight. Split the ordered weights in a padded complete binary tree, activating the root. At each depth OR the active-node flags AND their right-child thresholds. Its value and one shared NOT route the unique active parent to its correct child. Thus every retained output is weight-only and every adjacent weight changes the transcript. For each edge, OR over $j$ the flag for weight $j$ AND the positive threshold for $j$ edges excluding that edge. This gives its complement. All thresholds cost $`O(n^3)`$ even with separate lists per excluded edge. Use both signs of each binary source gate to compute $A$ positively. This concrete prefix has **no growing saving**. The following comparison works also with any hypothesized successful weight-only prefix having a central jump.

Use a block $L$ of $`\lfloor n/8\rfloor`$ edges disjoint from one fixed clique's edges. Compare two signed answers built with additional suffix NOTs on raw inputs.

```math
H_1=A\land\left(\left(\bigvee_{e\in L}x_e\right)\lor
\left(\bigwedge_{e\in L}\neg x_e\right)\right),
\qquad
H_2=A\land\bigwedge_{e\in L}(x_e\lor\neg x_e). \qquad (8)
```

Both are exact and have $`N=L`$. Both have exponentially many raw keys by (2). They have the same prefix and admit the same small positive redesign $A$.

* For $`H_1`$ all answer proofs have either no negative or the whole block. Compatibility therefore gives at most two rows even before thinning. Both types are required at the jump. True extensions missing the block must use its negative conjunction, and true extensions meeting it force a conflict with that conjunction. So all negative labels survive discarding proofs unused by true inputs. For the entire cut an exact positive consistency test takes just the OR of two branches. The first uses $G$, $A$ and the positive block disjunction. The second uses $G$ and $A$ with all raw block positives set to zero and formal inputs unchanged. This charges at most two copies of each positive DAG besides the block disjunction and a constant number of gates.
* For $`H_2`$ at the jump each covered pair must include exactly the negative set $`L\setminus x`$, as $`s=x`$. Two different restrictions of $x$ to $L$ cannot occur in a common compatible rectangle covering their pairs. In one direction an included edge would meet its negative. Restrict to a subblock of size $`\lfloor n/24\rfloor`$, vary it freely and fill outside $L$ and the clique. This is possible for all large $v$ since $`w-d\ge n/24`$ and $`n-w\ge |L|`$. It already requires exponentially many rectangles, even after arbitrary thinning that preserves success.

The second cost is specific to the proof relation, and even to the written suffix. A simplification that drops the additional factor works for both.

### When a history row is too small a test

One row is automatic for an empty prefix and any signed answer. The matching premise rules out a polynomial positive continuation there. Even a nonconstant prefix with a sharp change on some true inputs can have few rows on the entire cube and fail.

Fix clique edges $K$ as before and take $`g_1=(\bigwedge_{e\in K}x_e)\land[|x|\ge w]`$, $`g_2=u_1`$. Then $`u_2=g_1`$ on realizations. With the given ordinary source written in signed form $C$, use

```math
(\neg u_2\land C)\lor
\left(u_2\land\left(\left(\bigvee_{e\in L}x_e\right)\lor
\left(\bigwedge_{e\in L}\neg x_e\right)\right)\right).
```

At low $`g_1`$ the only enabled history support is $`\{u_1\}`$. At high $`g_1`$ the history forces $`u_2`$, blocking every proof through $C$ and leaving at most two restrictions. All true extensions at weight $w$ of the chosen clique still force the whole raw input by (1). Hence there are exponentially many raw keys but at most three restrictions from enabled history proofs. There is no polynomial positive continuation with this prefix. Fix one edge of $K$ absent to make the transcript constant. The matching restriction at the end of [the history proof](history.md) with all spare links absent can place both endpoints among the spares. This again contradicts the sparse matching premise. At true inputs where the history misses clique edges, a row union of permitted negatives can hit the input itself. This is precisely the gap between history compatibility and (6).

## If equality means equality of cofactors

A different merger identifies the restricted **functions** in (3) of [the history argument](history.md) after fixing the entire negative block $N$ to $Y$. Even if the guard and the answer agree as functions of the remaining raw bits and the formal inputs, this merger still owes the predicate

```math
\bigvee_{Y\text{ in the class}}\ \bigwedge_{e\in Y}x_e .
```

If these predicates have polynomial positive size in total, the shared restricted tests and the predicates give the upper bound with one branch per class. Few cofactors alone do not suffice.

For example retain $`u=\neg[|x|\ge\lceil n/3\rceil]`$, set $`G=[|x|\ge\lceil n/3\rceil]\lor u`$ and use the ordinary signed source times $G$ and the second factor of $`H_2`$ in (8) on **all** edges. This is an ordinary polynomial size redesign under the source hypothesis. Now $N$ is the full edge set. After substitution the restricted pair is $`(G(Y,u),F(Y)\land G(Y,u))`$, with at most four possibilities. The predicate for the constant pair $`(1,1)`$ is exactly $`F(x)\land[|x|\ge\lceil n/3\rceil]`$, by monotonicity and using $`Y=x`$ for completeness. The central matching restriction in [the history proof](history.md) gives an exponential monotone lower bound on it. That restriction also fixes $`u=0`$, ruling out a polynomial positive continuation. This example has a genuine central jump. It does not satisfy the compatible-rectangle hypothesis.
