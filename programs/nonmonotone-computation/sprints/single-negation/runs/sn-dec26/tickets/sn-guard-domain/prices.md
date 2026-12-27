# Two prices on the same source

Fix a specified one-NOT source $I$ of size $s$ computing an increasing $f$. Its positive guard is $G$ and its zero and one cofactors are $A,B$. Use the [proof and gate conventions](lift.md#proof-and-price-conventions). Write

* $`C_{\rm miss}(I)`$ for the minimum of $`1+b+R`$ over exact producers of $B$ and support-only rules with $`A\lor J_K=f`$,
* $`C_{\rm whole}(I)`$ for the minimum of $`1+g+R'`$ over guard-zero agreeing producers and support-only rules with $`J_L=f`$.

Here $R$ and $`R'`$ are totals over the physical nodes, including leaves. The first minimum exists because the default rule on any producer of $B$ covers every low positive and is sound. The second exists because a positive decision with all proofs accepted works. The size of that decision is precisely the unknown we must account for.

Let $`I_*`$ denote [the linear construction](linear.md) with the original cofactor choice in [the lift](lift.md#the-new-source). Put $`E=t\log^4(t+2)`$ with prime $`t\ge\max(n,3)`$ for $n$ used source inputs. Then

```math
\begin{aligned}
 s_* &\le O(s+E),\\[0pt]
 C_{\rm miss}(I)&\le C_{\rm miss}(I_*)\le C_{\rm miss}(I)+O(E),\\[0pt]
 1+S_0(f)&\le C_{\rm whole}(I_*)\le 3S_0(f)+O(s+E).
\end{aligned}
\qquad (12)
```

## The first price comes back without loss

The upper bound on the miss price follows by [multiplying the old producer by the bank](lift.md#transporting-the-hypothesis). For the reverse inequality, take **any** exact producer of $`PB`$ and its miss language. Pin the bank to any pure codeword $y$ of the construction. Replace the corresponding raw leaves with constants, retaining the circuit syntax. Every proof of the pinned producer comes from a proof using only bank symbols from $y$. It must have used **all** of them. Otherwise it would have produced at its own support without occupying every position. This violates exact production since $`PB\le P`$.

Consequently an old-label support $T$ after restriction recovers the entire former support by adjoining $y$. The inherited rule is support-only. Its enabled answer at $x$ is exactly the former answer at $`(x,y)`$. Here $`P=1`$ and $`W=0`$, hence the pinned producer computes $B$, the pinned zero cofactor equals $A$ and the target equals $f$.

At every retained internal node the subproofs and one-hole contexts lift separately to their former versions by the fixed leaf substitutions. A context need not supply a full bank by itself. Filling any hole recovers a complete proof. Pull back each rectangle on these two maps. This costs no new rectangles, even if a physical gate is used several times. Merging equal constants costs at most the sum of their former counts since the merged leaf has at most one row and any surviving one entry came from a former leaf. This proves the lower bound on the first price. It also preserves a default rule, since $`\widehat G=G`$ on the support of every surviving complete proof.

## The second price recovers a decision

Every admissible redesign of $`I_*`$ with $g$ gates satisfies the stronger alternative

```math
 g\ge S_0(f)\qquad\text{or}\qquad
 \max_v r_v\ge 2^{191t-2}. \qquad (13)
```

Indeed if $`g\lt S_0(f)\le2^n`$, every codeword restriction is wrong somewhere. Use [the color count](linear.md#what-the-language-must-pay) with $`\rho=1`$ and no conflicts. This yields the lower bound in (12). For the upper bound compute $`P(f\lor BW)`$ positively, spending at most $`S_0(f)+O(s+E)`$ binary gates including a copy of $B$. It already agrees with the one cofactor at guard zero. Accept everything. A connected positive circuit of size $g$ has at most $`2g+1`$ physical nodes, each with at most one rectangle. This proves (12).

## The actual polynomial comparison

For integer $u$ take $`D(u)`$ to be the largest $`S_0(f)`$ and $`V(u)`$ the largest $`C_{\rm whole}(I)`$ among instances with $`s+C_{\rm miss}(I)\le u`$, using zero for an empty class. For a fixed absolute constant $c$,

```math
 V(u)\le 3D(u)+2,\qquad
 D(u)\le V\big(\lceil c u\log^4(u+2)\rceil\big). \qquad (14)
```

The first comparison takes a positive decision directly. For the second use (12) once with $`t=O(n+1)`$ and $`n\le s+1`$. A bound for every supplied witness is equivalent to one for the minimum price, by monotonicity of a polynomial majorant. The conclusion holds for arbitrary support-only rules including those accepting at high guard. In particular a fixed positive exponent for one price transfers to the other up to powers of the logarithm. No iteration over an increasing number of negations is involved.

If the miss-price term is **omitted from both budgets**, the same proof instead compares universal guard-zero realization at source price with unrestricted last-NOT deletion. The lower half of (13) never used a supplied witness. This separate statement does not justify omitting that term on only one side.

## Why the controls pass

* In [the previous exact-cofactor family](https://github.com/amcnamara/research-complexity/blob/54b4e8525fda1ce5e7d4d20fcfc61798b007e0d0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-overlap/source.md#the-source-and-the-supplied-language), $`G=u_0`$ and $`f=B(F\lor u_1)`$ in that file's notation. The cheap positive decision agrees at guard zero and rejects the troublesome pure inputs with selector $`(1,0)`$. Their proofs need not exist here. The present argument starts from a failure of **every cheap positive restriction** before trying to force any rejected proofs.
* In [the reversed guard](https://github.com/amcnamara/research-complexity/blob/6f04c334d1d8b8fe52f00103b441de39416cf5cd/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/reports/2026-12-26-090558-guard.md#reversing-the-guard), $D$ tests occupancy, $C$ a collision and $R$ an edge with both one-ports. The width-one relaxed choice $`DR`$ misses some positives of $`D(C\lor R)`$. Take all zero-ports and one additional one-port. The old zero cofactor $`DC`$ covered this case. Here take the full positive decision $`D(C\lor R)`$ and accept all proofs, still with linear size and width one.
* On the reversed two-path producer, maximal acceptance has exponential prime counts in both directions at a particular gate. Optimizing the producer of the exact cofactor at polynomial size gives linear prime width for that rule on the stated graphs. Neither implies a large accepting rectangle count. Every complete proof already gives occupancy. Acceptance is a disjunction of $`O(n)`$ pairs of labels for collisions or edges. For each pair specify which side supplies each label. Each of the four allocations defines a rectangle. This gives $`O(n)`$ rectangles per physical node, including contexts at all uses.
* The prediction that one could intersect with $B$ works at the level of truth values. Inheriting the rule blindly can fail. Take $`A=f=a`$, $`B=a\lor b`$, $`G=b\lor c`$, and $`Q=a\lor b\lor c`$ accepting only the $a$ proof. This is a valid whole realization. After adjoining $B$ by AND, the choices $`(a,b)`$ and $`(b,a)`$ have identical support and opposite inherited answers. In (12) the **new source guard** enforces the upper bound on every candidate. There is no intersection of an unknown candidate with another proof DAG.
* With unrestricted proof tags, OR the old producer and a fresh copy of $A$, accepting the old language on its branch and all proofs on the added branch. This is an exact realization with $`b+O(s+1)`$ gates and $`R+O(s+1)`$ rectangles by [the branch calculation](https://github.com/amcnamara/research-complexity/blob/54b4e8525fda1ce5e7d4d20fcfc61798b007e0d0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-overlap/overlap.md#testing-the-redesigns). The new lower count (11) prices the disagreements if this construction cannot yield a good restriction.

## A separate conditional calibration

For this paragraph alone use the [checked fixed-loss argument](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md#an-independent-level-comparison), conditional on the external [degree-three matching theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L82-L94). With one deletion the comparison gives unbounded $k$ and $`n=k^{o(1)}`$ inputs on which one NOT costs $`O(k)`$ gates and positive decision needs $`k^{2-o(1)}`$ gates or more. Use the two positive weight children and the negated splitting threshold. As in [the earlier restriction](https://github.com/amcnamara/research-complexity/blob/ed7a621cf464679bcccc2da3aae79fa97da82eea/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sound/controls.md#even-a-new-guard-under-a-fixed-size-cap), if necessary pin variables until the positive size first drops to at most $`k^2`$, retaining the harder child each time. The positive cofactor join gives child size at least half the parent size minus one. Thus $`k^{2-o(1)}\le S_0(f)\le k^2`$ on the resulting instance.

Take $`t=\Theta(k)`$. On $`N=\Theta(k)`$ native inputs the lifted source costs $`O(N\log^4 N)`$. For every fixed $`\delta\gt0`$, eventually every support-only whole realization with $`g\le N^{2-\delta}`$ needs $`2^{\Omega(N)}`$ rectangles at one node by (13). At $`O(N^2)`$ gates one rectangle per node suffices. This compares caps on the **new producer** at the indicated source price. We have no corresponding small upper bound on $`C_{\rm miss}`$ for these hard instances. This is no separation in the parameter of (14).
