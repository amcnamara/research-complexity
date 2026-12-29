# Three copies preserve the global height scale

**Candidate transfer.** Keep [the model and joint tests](projection.md), [the incompatible family](fork.md) and [the clock](timed.md). Here we control height on **all** raw chains or all positive chains. This is a transformation of any supplied observation, complementary to the unconditional construction with short trajectories. It does not presume an observer of sublinear global height exists.

Let $W$ be any sufficient monotone vector, with joint positive size $s$, $m$ outputs and at most $H$ **changes** on every increasing chain of positive raw words. Sufficient means a decoder on the vector alone decides the entire two-sided promise. With $g=O(\log P)$ monitored pieces there exists a globally sufficient monotone observation $\widehat W$ with

```math
 \widehat s\le 3s+O(g(P^2+m)),\qquad
 \widehat H\le 3H+8g-1 . \qquad (8)
```

The same height bound holds when both height measures count changes on arbitrary raw chains. At **every** timed moving deletion the observation changes. At **every** timed fixed deletion it stays constant, even at every step of every permutation, giving $`\sum_q\Delta_q=T`$. The observation on a successful upper of either kind can ignore every internal port of that active piece once its local tests have passed. There is no additional scalar report for the original observation. If $W$ is the unary record of one nonnegative integer with the answer given by parity, so is $\widehat W$.

## Which replacements preserve the promise?

For a set of vertices $A$ let $D_A$ contain all ports in $A$ with every crossing incidence pinned to zero, with no ports elsewhere. Suppose a raw word $x$ has only ports within this face at $A$, and has a local coherent row there. Set $x'=x\lor D_A$. If $x\in U$, then $x'\in U$. If $x\in V$, then **also** $x'\in V$.

To prove the second implication, write the given covering tables on each edge as $p_e+s_e t$ over the binary field, where $t$ is the address. Let $`h_v=\tau_v+\sum_{e\ni v}p_e`$, for charge vector $\tau$. Each locally allowed tuple at $v$ has slope sum $h_v$. The $h_v$ sum to one. Sum their equations on the local coherent row in $A$. Internal contributions cancel and boundary entries are zero, so $`\sum_{v\in A}h_v=0`$. Keep all slopes except on edges internal to $A$, where they become zero. Keep $h$ outside $A$ and set it to zero inside. This new right side still sums to one and is valid on all tuples of $x'$. The offsets required for the original charge exist because the difference has even total. Eliminate from leaves on a spanning tree of the connected host. Thus the new common tables cover $x'$ with the same singleton charge. Merely opening internal coordinates with an uncontrolled boundary would not justify this step.

## Two monotone substitutions for all successful pieces

Number the disjoint pieces $`0,\ldots,g-1`$ in order, and let $j$ be the current active index given by the padding count $c$. The specified timing is consecutive in this index. Each threshold of $j$ is a threshold of $c$, including constants for empty intervals. At the last time take the last active index. Compute just two substituted words, one per parity $\epsilon$,

```math
 Z^\epsilon(x)=x\lor
 \bigvee_{\substack{0\le i\lt g\\ i\bmod 2=\epsilon}}
    \big([j\ge i]\land D_{A_i}\big).
```

These are monotone on the raw cube and contain the input. For the test at index $i$ strengthen $a_i$ by requiring every piece of index at most $i-2$ already at top. Enlarge $b_i$ by OR with the presence in $A_i$ of any port violating its zero boundary. These are positive gates. Use the pinned feasibility test $J_{0,i}$ from (2) on the entire piece, with its original guarded meaning. Define

```math
 p_i=4b_i+2a_i+J_{0,i},\qquad \lambda=8j+p_j .
```

All cuts of $\lambda$ are positive. Threshold $8i+t$ is $`[j\gt i]\lor([j\ge i]\land[p_i\ge t])`$ for $`0\le t\lt8`$. The decoder rule at the actual index is as follows.

* For $p_j=2$, return zero. The guards hold, boundary pins are respected and there is no local row. No positive can reach this case.
* For $p_j=3$, use $`W(Z^{j\bmod 2}(x))`$. All earlier pieces of this parity are at top. The substituted input is exactly $`x\lor D_{A_j}`$ since their contributions add nothing. There is a pinned row and the replacement lemma applies.
* In all remaining cases use $W(x)$.

In particular the immediately preceding piece may be only partially released. Saturating it without the parity split could change the answer. Earlier pieces two or more back are indeed at top on the two parent sweeps. This is the only point where the public progression matters.

## Emit one guarded observation

Use exactly three copies, at $`x,Z^0(x),Z^1(x)`$. Emit the cuts of $\lambda$ and, for each value $l$ of $\lambda$, the required output block $R_l$ clipped coordinatewise as

```math
 [\lambda\gt l]\lor([\lambda\ge l]\land R_l).
```

Use constant zero in a rejecting block. The value of $l$ specifies the required copy. The observer reveals only the active block and the phase. A decoder can route the selected vector to the old decoder using $O(gm+g)$ additional binary gates and $O(g)$ NOTs by complementing the phase thresholds. Mask its result on the rejecting phases. If the supplied decoder is unrestricted this also gives an unrestricted decoder with no extra data.

For a parity record with integer $w$ in $`[0,M-1]`$, pad $M$ to even. Return all cuts of $`M\lambda+w_{\lambda}`$ using the same clipping and $w_l=0$ for a rejecting block. For this version use $m=M-1$ including any dummy cut. The decoder can use at most $`\lceil\log_2(4gM)\rceil`$ NOTs and $O(gM)$ total gates by balanced search on even cuts and selecting the odd one. The range factor $g$ matters for this decoder. Equation (8) is a height statement.

Pay for the two substitutions, all guards and all phase thresholds using $O(gP^2)$ gates by (2) and quadratic counts. The output masks cost $O(gm)$ more. If $m$ is as large as the size budget, this term cannot simply be dropped. Along a chain every strict change either advances $\lambda$ or changes one of the three underlying vectors. Each substituted chain stays ordered and preserves positives by inclusion. This proves (8) with no factor $g$ on the supplied height. The three copies themselves are internal. No assertion about the cost of a free side channel enters the inequality.

For the trials the active index is the same before and after deletion. Phase three holds above and throughout each fixed sweep. The selected substituted word contains the entire pinned face, so there is no change on fixed deletions. On a moving deletion the phase falls to two. This is pointwise, before conditioning on translations or sampling a permutation. In particular it survives the exact two-chain discrepancy definition.

## Actual signed sources and both scales

Use the [single integer conversion](../l3-moving-schedules/fusion.md) through `2139d0d6124d90480ecb0406e0071046c1f85062` for a signed circuit with $u$ binary gates, $k$ NOTs and $`u+k\le P^8`$, correct just on the reviewed residual in the two closures. A full separator is included. With $`N=2^k`$ and $`r=1+\lfloor P/\lfloor c_0\ell\rfloor\rfloor`$ the number of reviewed raw weight bins, the integer is twice the actual NOT-input integer plus twice the raw bin index plus the spliced full decision bit. Its ordered cuts have joint size

```math
 \sum_{i=0}^k 2^i u_i+O(kN+P^{7/2}+(N+r)^2),
```

where $u_i$ counts binary gates by last NOT ancestor, including index zero. This pays for the actual physical circuit with arbitrary sharing. It does not impose the filtered residual as a promise on the source. There are at most $`2(N+r-1)`$ values. On positives the final bit is one, so changes there are at most $N+r-2$. For $N=O(P)$ (8) gives

```math
 \widehat s\le 3\sum_i 2^i u_i+O(P^{7/2}),\qquad
 \widehat H\le 3(N+r-2)+8g-1 . \qquad (9)
```

For all raw chains one may instead use $`3(2(N+r-1)-1)+8g-1`$. No degree depends on the desired saving.

* At $`N\le P/4`$ the new price is at most $`3P^9/4+o(P^9)`$, inside the literal ninth power eventually. Above this split the endpoint lower target on $k$ already holds. At $`N=O(P/\sqrt\ell)`$ the price is $`O(P^9/\sqrt\ell)`$. At the eighth power a sufficient slack condition is $`3\sum_i2^iu_i\le(1-\epsilon)P^8`$ for fixed $\epsilon\gt0$, including $u=O(P^7)$ at either sublinear target. A saturated eighth-power source alone does not supply this slack.
* Thus a global height exclusion at **any** positive constant times $`P/\sqrt\ell`$ for sufficient ninth-power records even restricted to these transformed ones would give $`k\ge\ell-L/2-O(1)`$. At a fixed positive fraction of $P$ it gives $`k\ge\ell-O(1)`$. At all constant multiples of $`P/\ell`$ it gives an unbounded excess over $`\ell-L`$, including against bounded-excess subsequences. This follows directly by solving (9) for $N$. The same implications apply to all-raw height with the indicated constant change.
* Unconditionally use the [reviewed width-seven decision](../l3-review-windows/review.md) at `1f42985a23d9f3b842688c7f2759ab1c7040c197` of size $O(P^6)$ and $`k\le\lceil\ell\rceil-17`$. In this case use its own ordered record $2p+f$ without the regional bin term. This gives a sufficient joint observation of size $O(P^7)$ with at most $`3P/65536+O(\ell)`$ positive changes, twice the leading constant for all raw changes, and exact (6) for every tested choice. This constant only diagnoses the proposed linear-height test. It does not cover arbitrarily small constants or the sublinear target.

The lower implications retain the sprint's induced packing, fixed-alphabet Index lifting and rational Tseitin degree premises. The replacement and cost proofs themselves add no lifting assumption. No global sublinear observation has been constructed here. In particular a small discrepancy theorem quantified over such sufficient records would have to exclude the regularized records outright.

[Masks.lean](Masks.lean) checks monotonicity and the parity selection identity for the substituted sets and the per-step charge. [masks.py](masks.py) tests a four-cycle with full closures from all rows and two-entry tables. It checks 784 saturated positives, 910 saturated negatives and 2,304 failures of local feasibility. A separate four-piece clock test checks 2,048 inputs, 11,264 ordered edges and 616 paired switches. These are finite controls. The labelled-host offsets, cost and height transfer are hand proofs.
