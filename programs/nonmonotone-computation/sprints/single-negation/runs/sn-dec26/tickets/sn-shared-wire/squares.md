# Repair from two-dimensional faces

The [pivotal test](pivots.md) has a local version. It gives a sufficient condition with no reference to the separator, an exact criterion if the direction must survive every coordinate restriction, and a quantitative repair. The [last section](#what-cheap-redesigns-must-contain) uses a separate external premise for the obstruction across redesigns.

## The local test

Keep $`A=H(x,0),D=H(x,1)`$, the positive guard $G$ and $`W=\{A=0,D=1\}`$. Fix any direction $`b\in\{0,1\}^n`$. Use the constant choices $`T_i=1-b_i`$ in (1), so the complemented input to the dual guard comes from $`A(x\cup\{i\})`$ for a one of $b$, and $`D(x\setminus\{i\})`$ for a zero. Write $R$ for the zero positions of these signals and $`J=\neg G(R)`$ for the positive dual evaluation. On $W$ this is (1) with the redundant gates removed.

A square fixes all but two coordinates $i,j$. Mark **three pivotal corners** in either case below. The fourth corner lies outside $W$.

| Missing corner | Values of $b$ on $i,j$ | Name |
|---|---|---|
| $11$ | $11$ | Upper |
| $00$ | $00$ | Lower |

The three corners have the same guard value by comparability through their common extremum. A marked triple thus has a well-defined color, low for guard zero and high for guard one.

**Restriction criterion.** There are no marked triples exactly when the same direction, restricted to the free bits, works with (1) on every coordinate face for every compatible positive guard on that face. The guard may vary. The pivotal words of a restriction are precisely the original ones in the face.

For necessity restrict to a marked square. In the upper case the image of $00$ is $11$, so guard $A$ fails. In the lower case the image of $11$ is $00$, so guard $D$ fails. Both guards give increasing answers. Sufficiency follows from the next repair with no exceptions, since any marking in a face would already be present in the cube.

The test can be read directly as conditions on pairs of direction bits. Each upper hole forbids two ones and each lower hole forbids two zeros. If $W$ is majority closed, every $`b\in W`$ works. Indeed the two incomparable corners and $b$ would otherwise have the missing corner as majority. The restriction test can be stronger than the whole-cube test. On three bits take $W$ to be the nonempty words and $b$ a singleton. The whole image is nonempty, since it contains that singleton. Fixing its only bit to zero leaves the marked lower square.

## Charging corrections by actual masks

Only low upper triples and high lower triples need consideration. Choose a list $`\mathcal L`$ of low words and a list $`\mathcal U`$ of high words, with these requirements.

* For each low upper triple, some $`z\in\mathcal L`$ contains its bottom corner.
* For each high lower triple, some $`z\in\mathcal U`$ is contained in its top corner.

A mask may lie outside $W$. Let $`c=|\mathcal L|+|\mathcal U|`$. Using the [earlier mask identities](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/masks.md) just on these defects gives one replacement

```math
J'(x)=\left(J(x)\lor\bigvee_{z\in\mathcal L} D(x\cap z)\right)
       \land\bigwedge_{z\in\mathcal U} A(x\cup z),
\qquad P\le nh+g+c(h+1).
\qquad (13)
```

**Why a wrong answer forces a triple.** Suppose $`x\in W`$, $`G(x)=0`$ but $`G(R(x))=1`$. The word $`x\cup R(x)`$ is high and true since $f$ is increasing. Thus $A$ accepts it. Choose an inclusion-minimal set $`S\subseteq R(x)\setminus x`$ with $`A(x\cup S)=1`$. Every member is a one of $b$ individually insertable without leaving $W$. Hence $`|S|\ge2`$. Every proper subset added to $x$ stays in $W$, by minimality and positivity of $D$. Leaving any two elements of $S$ free and adding the rest gives a low upper triple above $x$. All its pivotal words are comparable with $x$. Its mask $z$ contains $x$, so $`D(x\cap z)=1`$.

Dually if $`G(x)=1`$ and $`G(R(x))=0`$ on $W$, the low false word $`x\cap R(x)`$ fails $D$. Choose a minimal deletion set inside $`x\setminus R(x)`$ killing $D$. Each deleted position is a zero of $b$ and individually deletable. Two of these positions give a high lower triple below $x$, so a mask $`z\subseteq x`$ forces $`A(x\cup z)=0`$.

A low-mask disjunct can pass only on a true word, since $`x\cap z`$ is low and below $x$. Every high-mask conjunct passes on true words since $`x\cup z`$ is high and above $x$. This proves (13), including simultaneous use of both lists. Each distinct mask costs one frozen circuit and one combining gate. Constants implement the restrictions. The final $H$ costs at most $h$ more. The proof also permits covering all marked triples without their colors, by selecting a pivotal word at any corner of each triple and later assigning each selected word to its own guard color.

**Packing bound independent of the guard.** Take any maximal collection of pairwise disjoint marked triples, counting disjointness of the three pivotal words. If it has size $`\nu`$, its union meets every triple, so $`c\le3\nu`$. This test does not require majority closure after deleting the union. It tolerates many defects when they share corners. It can also be applied after restriction. For example, if fixing $d$ coordinates in all $`2^d`$ ways gives at most $w$ disjoint triples for a separately chosen direction on each face, then

```math
S_0(f)\le 2^d\big((n+1)h+g+3w(h+1)+2\big).
\qquad (14)
```

Use the monotone identity $`f=f_{i=0}\lor(x_i\land f_{i=1})`$ at every join of the restriction tree. This charges two gates per internal node. The resulting whole positive circuit may itself supply the original replacement.

**Formal coverage.** [Corners.lean](Corners.lean) proves pivotal agreement of (13). Take the constant function with value $b$ as the direction parameter of `Corners.repair`. The more general parameter permits a separate direction for every input word. For a constant function, the covering assumptions in that lemma reduce to the two requirements above by taking the starting pivot to be the common extremum. The code proves the bit identities. The gate accounting and the equivalence over faces are hand arguments.

**Limit.** In the [triple extension of the grid](grid.md), for each direction two bits in the first triple agree. Pin its third bit to one for direction $11$ and to zero for $00$. There is a marked square for every grid orientation and every permitted choice in the other triples. They give $`2^v6^{k-1}`$ disjoint marked triples when $`k\ge1`$. Yet free cyclic wires suffice. A large packing on one source does not force an expensive answer.

## What cheap redesigns must contain

Here is a converse use of (13), for many faces of the **same** function, allowing a fresh circuit on each face. Write $M$ for minimum positive size.

**External input SM.** Assume the deterministic exponential bound on selected degree-three bipartite hosts in [Cslib Frontier, revision of 25 December 2026, lines 94–107](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L94-L107), EXTERNAL-PUBLISHED source, no external rebuild here. The [earlier independent review](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md) checks the input conversion. Use $`\lfloor m/3\rfloor`$ vertices per shore. Hardwire the host and use three slots per row, with unused bits ignored. The result is a total increasing seed on $m$ bits, of polynomial ordinary size and $`M\ge2^{cm}`$ for some fixed positive $c$. No uniform host or randomized premise is needed.

**Earlier step used here.** Fix $`1\lt\beta\lt2`$. The [fixed-depth weight split, (2)–(3)](https://github.com/amcnamara/research-complexity/blob/a54e5c37c313996c78f2979850f4b5e7d066da9c/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-070558-linear-tape.md#stop-the-split-at-a-constant-depth) and [floor calculation](https://github.com/amcnamara/research-complexity/blob/4d563683762351f599bfabd36f5fbc049590c0ae/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-distance/fixed.md#choosing-the-scale-before-padding) yield unbounded $m$, $`K=2^{\Theta_\beta(m)}`$, a constant $`\rho\gt0`$ and an increasing bit $f$ with

```math
S_1(f)\le K,\qquad M(f)\ge K^\beta 2^{\rho m}.
\qquad (15)
```

For clarity, at depth $i$ of the bisection of $`m+1=2^\ell`$ weights follow a child of maximum clipped positive size. Write $`L_i=\log_2(m^2+M(f_{I_i}))`$ for the current clip. The cited subset bound at fixed depth $j$ gives $`L_j\le m(j+2)2^{-j}+O(\log m)`$. Choose $j$ with $`(j+2)(\beta/2)^j\lt c/4`$. From $`L_0\ge cm`$, telescoping gives some $`i\lt j`$ with $`L_i-\beta L_{i+1}\ge\eta m`$ for fixed $`\eta\gt0`$. Use that parent as $f$. Freeze a weight threshold between the two children, costing at most $`2\cdot 2^{L_{i+1}}+O(m^2)`$ with one NOT. Take $`K=2^{L_{i+1}+\eta m/(4\beta)}`$, rounded up. The parent lower bound $`2^{\beta L_{i+1}+\eta m}-m^2`$ gives (15) with $`\rho=\eta/2`$ eventually. A truth table bounds $`L_{i+1}=O(m)`$. The fixed-depth step and its floor are prior inputs, separate from the new face assertion.

**Face assertion.** For some constant $`\delta\gt0`$ there are sets of at least $`K^\beta 2^{\rho m/2}`$ minimal true words and at least that many maximal false words of $f$, chosen before any redesign. Through **each** selected word, **every** face fixing at most $`\delta m`$ coordinates has

```math
M(f|_{\mathrm{face}})\gt K^\beta 2^{\rho m/2}.
\qquad (16)
```

Indeed put $`V=K^\beta 2^{\rho m/2}`$. Choose $`0\lt\delta\lt1/2`$ small enough that the number of these faces in the entire cube is at most $`2^{\rho m/4}`$. This follows from $`\sum_{i\le\delta m}\binom mi 2^i\le(1+2\delta)^m\delta^{-\delta m}`$. For each face of cost at most $V$ pick one positive circuit on its free coordinates. AND it with the raw positions pinned to one on that face. This is a global lower bound on $f$ agreeing on the face, since the positions pinned to zero may only increase. OR the resulting circuits and add the principal term of every uncovered minimal true word. The result computes $f$. If fewer than $V$ such words were uncovered its cost would be at most

```math
2^{\rho m/4}(V+m+1)+(m+1)V\lt K^\beta 2^{\rho m}
```

eventually, contradicting (15). For the other side OR each face circuit with the positions pinned to zero, obtaining global upper bounds. Take their AND and include a clause on the absent positions of each uncovered maximal false word. The same estimate proves (16) on that side.

**Consequence for the source structure.** On every such face there exists a one-NOT circuit of cost at most $K$, by restriction. Now take **any** possibly different one-NOT implementation of cost at most $K$ there, and **any** direction $b$ on its free positions. By (13) every valid pair of mask lists has total length at least

```math
\frac{V-(m+2)K}{K+1}\ \ge\ \tfrac13 K^{\beta-1}2^{\rho m/2}
\qquad (17)
```

eventually. Every maximal disjoint packing even of just the two relevant colors has at least one third this size. Indeed a maximal packing hits all relevant triples and each chosen corner serves as a mask. In particular the obstruction persists under changes to both $H$ and $G$. Even after choosing a single implementation on the whole cube and a direction there, one finds linearly many **disjoint coordinate pairs**, each supporting exponentially many disjoint marked triples. Restrict earlier chosen pairs to the values of one selected word, apply (17) and pigeonhole over at most $`m^2`$ remaining pairs. Repeat for $`\lfloor\delta m/2\rfloor`$ pairs. Disjointness of triples is asserted within each pair. Fixing other positions preserves the original marking. All lower bounds in this section depend on SM. They do not improve (15) or give a superpolynomial loss relative to $K$.
