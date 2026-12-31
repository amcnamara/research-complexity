# Every labeled edge at the wrong prices

**ESCAPE · signed · Refuted for free placement. The original size question is open.** Let $`D=n(n+1)/2`$, let $`p(x)`$ record the singles and distinct unordered products of a binary word $x$, and put $`C_n=\mathrm{conv}\{p(x)\}`$. Use the [brief's](../../../../SPRINT.md) physical binary addition and maximum gates, with just the $D$ prices and zero as inputs. A wire represents a lattice polytope by adding polytopes at sums and taking the hull of the union at maxima. Label each output vertex by its vector modulo two.

## What the counterexample decides

The necessary label test for validity keeps exactly the correlation labels and asks that every pair be adjacent somewhere, allowing repeated representatives. The [generic-wall argument](../../../../TRANSFER.md#3-which-physical-gates-can-contribute-an-odd-change) also supplies an odd multiple of the prescribed primitive direction and an eligible reached comparison, possibly with nonpoint children. Forget the required prices. We meet even the following stronger test.

1. The set of vertex labels is exactly $`\{p(x)\}`$. Allow different representatives of one label at different edges.
2. For every distinct unordered pair $`\{x,y\}`$ there is an exposed output edge with endpoints of these labels. Require even its oriented difference to be exactly $`d=p(y)-p(x)`$, after ordering the endpoints accordingly.
3. At a price in the relative interior of the normal cone of that edge, a reached physical maximum has point inputs, ties and produces this same difference. No earlier gate has a nonpoint face. Reachability follows both inputs at sums and all maximizing inputs at maxima.

For $`n\ge4`$ these observations cost **$`\Theta(D)`$ gates**. In fact one and the same maximum witnesses every pair. The graph below has

```math
 s=70D+(32+4k)n+89+8k,\qquad k=\lceil\log_2(32(n+1))\rceil .
```

Conversely, each of the $D$ price inputs must occur among the output ancestors since some label is odd there. The underlying connected graph with $s'$ ancestor gates has at most $2s'$ edges and at least $`D+s'-1`$, so $`s\ge D-1`$. In particular $`L=2^n`$ beats $`2^{(\log_2(s+2))^{O(1)}}`$ for this free placement test. This is incidence **between labels**. No common representative per word, absence of additional edges, or agreement of higher faces is asserted.

Every nonzero label in the example loses at **every nonzero price in the closed normal cone of its representative**. Thus even exact directions on all the requested edges miss the price requirement. The example deliberately fails the target parity test.

## One four-letter address for a losing edge

Write $`M=2^k`$ and $`[r]_+=\max(r,0)`$. First specify a signed homogeneous piecewise linear expression. Each subtraction, minimum and integer scaling is accounted for below. Use the first $n+1$ pair prices in lexicographic order as $`z_1,\dots,z_n,t`$. These coordinates are still included in all scores. Define

```math
 m=\min\big(\{t\}\cup\{|z_i+t|,|z_i|,|z_i-t|:1\le i\le n\}\big),\qquad u=M m .
```

When $m$ is positive, each letter in increasing order of $z_i$, separated by $`-t,0,t`$, stands for $`00,01,10,11`$ respectively. Denote the two bits by $`x_i,y_i`$. These describe a prescribed edge. There is no search over possible winners.

Use positive sign for true. The literals for $`x_i,y_i`$ are

```math
 r_i=2M z_i,\qquad s_i=2M\max(z_i-t,\min(z_i+t,-z_i)).
```

For a pair coordinate take the minimum of its two single literals in each list. Thus for every coordinate $j$ the two signs give $`p(x)_j,p(y)_j`$, with absolute values at least $2u$. Negation flips a literal. For $`|v|\lt 2u`$ and $`|r|\ge2u`$, the mask

```math
 T(v,r)=[v+r]_+-[r]_+
```

equals $v$ for a positive literal and zero for a negative one. Define a base $A$ and a signed change $B$ by

```math
 \begin{aligned}
 A&=\sum_j T(w_j,r_j),\\[0pt]
 B&=\sum_j\big(T(w_j,\min(-r_j,s_j))-T(w_j,\min(r_j,-s_j))\big).
 \end{aligned}
```

In the stated range these are $`w^\top p(x)`$ and $`w^\top d`$. To certify loss, put

```math
 \rho=2M\min(z_1+t,t-z_1),\qquad
 J=T(w_1,\min(-\rho,-r_1))+T(w_2,\min(\rho,-r_2)).
```

The sign of $`\rho`$ detects a change at position 1. Set $q=2$ on a change and $q=1$ otherwise. Then $`J=(1-x_q)w_q`$ is the score of zero or a singleton word.

## Why no other vertex labels appear

Use the same expression at all prices. Take the minimum below as a left fold beginning with $u$.

```math
 \begin{aligned}
 \gamma &=\min\big(\{u\}\cup\{2u+w_j,2u-w_j:1\le j\le D\}\\[0pt]
 &\hspace{42pt}\cup\{4M(J-A)-u,\ 4M(J-A-B)-u\}\big),\\[0pt]
 C &=2[\gamma]_+,\qquad f=\max(-C,\min(A+[B]_+,C)).
 \end{aligned}
```

If $`\gamma\le0`$, the expression vanishes. Otherwise $`m\gt0`$ and $`|w_j|\lt2u`$ for all $j$. Hence every mask is certified. Both scores $`V\in\{A,A+B\}`$ obey

```math
 8M(J-V)\gt2u\gt\lVert w\rVert_\infty .
```

On each full-dimensional linearity cell the slope of $f$ is even at either cap and is $`p(x)`$ or $`p(y)`$ in the interior. One may refine by all branch choices. On an open tie the tied linear forms coincide. This also covers identically zero changes.

To get a legal positive graph, use the [published identities](../../../../TRANSFER.md#1-the-two-algorithmic-implications) on every wire. Represent a signed expression by $`U-V`$. Negation swaps slots. Addition adds slots in parallel. For a maximum of pairs $`(U,V),(R,S)`$ use $`(\max(U+S,R+V),V+S)`$. Take minima by negating the arguments and result. Start with $`(w_j,0)`$ and $`(0,0)`$. At the last pair for $f$ output $`F=U+V=f+2V`$. This preserves slope residues and integer value parity. All masks, clamps and intermediate wires are included in the cost.

Every vertex has an open set of exposing prices. At generic prices in that set, its label is therefore legal. For a nonzero label $`p(a)`$, pass to the closure in the loss inequality, using $`h_n(w)\ge J`$ whenever the masks are certified. On the entire normal cone one has

```math
 h_n(w)-w^\top p(a)\ \ge\ \lVert w\rVert_\infty/(8M).
```

In particular the cone meets the correct word cone only at zero. For a direct integer failure, price the first single at one and everything else at zero. Then $m=0$, $F$ is even and $`h_n=1`$.

## Every pair has a primitive edge

Order the words lexicographically, $`x\lt y`$. At their first differing bit $h$ we have $`x_h=0,y_h=1`$. The chosen $q$ differs from $h$. Put $`H=4(n+1)`$, $`S=(4n+4)H`$ and use the integer price

```math
 t=2H,\qquad z_i=(4x_i+2y_i-3)H+i,\qquad w_q=(1-2x_q)S .
```

Set all remaining coordinates except the pivot single $`w_h`$ to zero. Write $`\alpha,\beta`$ for the pair contributions to the two scores. The sum of absolute pair prices is at most $`(4n+2)H=S-2H`$. Choose

```math
 w_h=(x_q-y_q)w_q+\alpha-\beta .
```

This gives the tie $`A=x_q w_q+\alpha=A+B`$ once the masks are certified. Every threshold distance is at least $`3H/4`$. At the first differing letter $`z_h=-H+h`$, so $`m\le |z_h|\lt H`$. Hence $`u\ge6S`$, and each coordinate has magnitude less than $3S$. Thus the masks are certified independently of the scores. We have $`J-A=S-\alpha\ge2H`$ and $`|A|\lt2S`$. Every entry after $u$ in the guard is strictly greater than $u$. Hence $`\gamma=u`$ and both cap comparisons strictly select the interior.

**Physical faces.** All comparisons defining literals and $m$ select among signed forms $`\pm t,\pm z_i,\pm(z_i\pm t)`$ at a common scale within each comparison. Distinct forms in this list have distinct values. Reduction modulo $H$ distinguishes the signed indices $`\pm i`$ and zero. For a fixed signed index the different multiples of $t$ are distinct. Repeated forms have identical slopes. The mask rectifiers are strict and all subsequent guard comparisons are strict by the specified fold order. Thus each positive slot before the hinge $`[B]_+`$ has a point face. Indeed a strict signed comparison selects one sum of point faces in the pair rule. A tie of equal signed slopes gives the same point in both alternatives.

At the hinge the two point inputs differ in slope by $d$. The same gate is reached for every pair. To check reconvergence, use $`A^\pm,B^\pm,C^\pm`$ for the two slot slopes of the base, change and cap. When the cap comparisons select the interior, the two output slopes are

```math
 p(x)+2K,\qquad p(y)+2K,\qquad K=A^-+B^-+2C^+ .
```

Indeed the first hinge slot chooses $`B^-`$ or $`B^+`$, the second stays $`B^-`$, and direct substitution gives the displayed pair. The first slot reaches the output with multiplicity one. All nontrivial comparisons except this hinge stay strict near the price. Varying $`w_h`$ crosses its wall transversally. Hence these are the exact endpoints of the exposed segment, and their difference is primitive by the pivot bit. In particular each label really occurs. The common translation in this formula can vary with the pair.

## Physical cost and the missing implication

In [incidence.py](incidence.py) a signed sum or difference uses two additions, a signed maximum or minimum uses four gates and a doubling uses two. Reuse all scaled single literals before forming pair literals. The exact count includes additions of zero.

| Part | Gates |
|---|---:|
| Single literals, margin and change indicator | $`(36+4(k+1))n+4+2(k+1)`$ |
| Competitor and pair literals | $`34+8(D-n)`$ |
| Base and signed change | $`50D`$ |
| Scales $u,2u$, coordinate and loss comparisons, cap | $`2k+2+12D+4k+26+6`$ |
| Hinge, clipping and final addition | $15$ |

**Repair.** For every output vertex $v$, require a word $a$ with $`v\equiv p(a)\pmod2`$ and

```math
 N_P(v)\subseteq N_{C_n}(p(a)),
```

where the cones use maximization and $P$ is the output polytope. This is exact. On an open common vertex cone, subtracting the value congruences at a deep integer price and its unit shifts forces the label. Scale a rational interior price to obtain such shifts. Density and closure give containment, since the singles determine the word. Conversely any maximizing vertex at an integer price then supplies a maximizing word with the same value modulo two, including ties.

In particular the **whole** relatively open wall exposing each prescribed pair must be covered up to generic refinements. A single edge somewhere on its supporting hyperplane cannot certify this. Under containment the [generic-wall argument](../../../../TRANSFER.md#3-which-physical-gates-can-contribute-an-odd-change) gives a reached earliest odd maximum at each generic wall price. The graph here has zero correctly labeled coverage on every such wall.

For example, give each prescribed wall unit mass by normalizing relative Lebesgue measure inside the unit ball. Write $`N=\binom{2^n}{2}`$. Let $`m_g`$ sum over walls the mass assigned to physical maximum $g$ by the earliest-odd rule in one fixed topological order. For valid graphs $`\sum_g m_g=N`$. A sufficient missing estimate would be $`m_g\le N(s+2)^c2^{-n^\delta}`$ for every such gate, with absolute $`c,\delta\gt0`$, allowing arbitrary changes of representative, depth, sharing and lattice summand. Summation would exclude every polynomial size. This estimate is **unproved**. The refutation concerns only the inference that drops placement. See [controls](controls.md) for a separate failure even with the correct cones.

## Verification and attribution

This is an author counterexample. [Replay and comparison](evidence.md) separates the hand proof, formal statements, exact finite tests and prior work. No claim about the size of a valid graph, real affine computation or a pair of lifts follows from the example.
