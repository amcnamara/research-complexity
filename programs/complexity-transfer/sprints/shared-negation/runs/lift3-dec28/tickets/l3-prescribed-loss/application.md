# The physical price of prescribed omissions

**Candidate · circuit.** Use the [fixed Lift2 comparison](../../../../SPRINT.md#one-fixed-comparison) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Keep the labelled four-regular host, ordered split trees, requests, matching, constants and first-core singleton charge fixed before circuit choice. Write $P=16v$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$. Require one deterministic nonuniform bit, one on the entire upward closure $U$ of coherent binary address rows and zero on the entire downward closure $V$ allowed by a common two-entry edge table meeting the vertex parities. Values in the gap are free. Count every physical binary AND, binary OR and unary NOT once, including input complements and all shared producers. Wires, constants, input ports, depth and fan-out are free.

In an allowed order of $k$ NOTs a direct dependency $`i\to j`$ is any path from the earlier NOT output to the later NOT input through zero or more positive gates and no intervening NOT. Let $G$ permit all forward arcs except a prescribed matching $M$ of $r$ pairs. For now unused positions and unused arcs are permitted. Write $`C_G(P)`$ for minimum physical size in this model. Let $`A=N(M)=2^{k-\lambda}`$ and $F$ be as in [the packing theorem](packing.md). The list capacity in [the hour-eight theorem (1)](../../reports/2026-12-29-073129-hour-eight.md#new-supervisor-deduction-for-circuit-reuse-and-compare) at `44723d65cd9cb9815afb3f1f991731e3470677bf` is exactly $A$. Any first difference must be a rise. When a later digit drops, a previous gain exists and the only way all previous gains are disallowed is (1) in the packing theorem.

With the three lower premises stated below, uniformly in the order, matching and number of positions,

```math
\begin{aligned}
 q=\log_2(2C_G(P)+1)&=\Theta\big(\ell+P2^{\lambda-k}\big),\\[0pt]
 c_1\big(\ell+P2^{F/10-k}\big)&\le q\le C_1\big(\ell+P2^{24F-k}\big).
\end{aligned}                                                       \qquad (11)
```

The second line is a constant-factor price on the **loss in the exponent**. Replacing $`\lambda`$ by $F$ inside the first line with coefficient one is unjustified. On the sufficient side we can sharpen the hour-eight width coefficient using [the reviewed arbitrary-nullity price](../l3-review-width/review.md#uniform-count-before-restricting-the-width) at `799403e877bde559ed06c6eb1d52d21765f54b8e`, on its pin `7a15697a0edb11ab287dd0b7770cfdbade5a993f`. Put $`g=1+\lfloor P/A\rfloor`$. Then

```math
               q\le4\ell+g+O\big(\sqrt{\ell}+\log_2(1+g)\big).       \qquad (12)
```

Thus at the literal $`P^8`$ it suffices that $`A\ge\rho P/\ell`$ for any fixed $`\rho\gt1/4`$. At $`P^b`$ for fixed $`b\gt4`$ use $`\rho\gt1/(b-4)`$. Polynomial size requires $`A=\Omega(P/\ell)`$ under the lower premises. These statements give no sharp constant for the threshold.

## Necessity on one actual residual product

Retain induced packing, full fixed-alphabet Index lifting at $`2^{32784}`$ and connected rational Tseitin degree. Use the [reviewed regional pair](../l3-review-projections/review.md#lower-check-entirely-inside-the-projected-sets) with $`Z=\{F_-=0,F_+=1\}`$, $`X=U\cap Z`$ and $`Y=V\cap Z`$. Take **one** circuit of size $s$ on the two closures, with all raw bypasses and shared positive producers allowed. First take $`B=\max(P^8,s)`$ and $`t=\log_2(2B+1)`$. For a fixed polynomial budget $`P^b`$ we can instead take $`B=P^{\max(8,b)}`$ independently of the actual size.

Apply the [hour-seven placement](../../reports/2026-12-29-063129-hour-seven.md#lower-direction-with-the-original-alphabet) at `c68d8b7635d8257066d6dc50971722673a08d8cd` based on the [common core](../../reports/2026-12-29-003129-core.md#a-common-path-to-many-unit-trees) at `570dc500ef509dfb9874f879449eeaba8e9ff428`. In one linear interior weight interval take $`m=\lfloor\delta P/t\rfloor`$ tasks of order $`\lceil H t\rceil`$, first choosing $H$ large then $`\delta`$ small. For $`m\gt0`$ the three premises put the positive circuit price of each task strictly above $B$. Use one substitution of positive wires and constants, one padding and one fixed stem. Simultaneous successes land in $X$, and one failure among successes lands in $Y$.

Start all tasks at their successful tops. Keep the actual word $p$ of physical NOT **inputs**, earliest bit most significant. It increases weakly in lex order on an increasing chain. Cut the circuit at preceding NOT outputs to see why the first changed input cannot fall. Vary a fresh task, all others held at their current successes. Let $l$ be the minimum success word and $h$ the maximum failure word. If $`h\le l`$, the [positive guard](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md#a-guard-for-all-later-branches) at guess $l$ decides that task. Clamp the NOT outputs to the complements of the guessed bits and fold the recomputed input gates backwards into the clamped output by OR for a guessed zero and AND for a guessed one. The first mismatch determines the answer. All original positive gates are available in one shared copy, and each NOT pays for a fold gate. The resulting cost is at most $`s\le B`$, impossible.

Thus $`l\lt h`$. Each $(l,h]$ is hard at $B$ for the original tails $`X_{p\ge l},Y_{p\le h}`$ since a positive separator would pull back along the substitution. Save a success attaining $l$. The previous positive word dominates $h$, giving a strict decrease. The next task still starts at top, so these $m$ intervals are disjoint. Reverse the saved positives to obtain one increasing chain with $m+1$ distinct words.

A forbidden comparison would force a direct path, since only the earlier complement in that pair decreases among exposed inputs to the falling producer. Thus (2) applies even to **any matching of unhit pairs on that chain**, and unused positions can be filled with constants for an allowed graph. With [the sprint score](../../../../CONTROL.md) at full depth $j=k$, give the selected complete words unit weight. For the fixed polynomial test we have

```math
       m=\Theta_b(P/\ell),\quad \alpha=1,\quad
       W=(m+1)2^{-k}\le 2^{-\lambda}\le2^{-F/10}.
```

There is no conditioning cost. The independent bound on $W$ holds for all legal lists and is the source of the gain. The interval count itself stays at $m$. In particular $`\alpha(m+1)/W=\Omega_b((P/\ell)2^{F/10})`$. For general size the [uniform support bound](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md) at `a5152c21b5bcc4cd3d59f9aecc257d41ff818359` gives $`\log_2(2s+1)=\Omega(\ell)`$, so $`t=O(\log_2(2s+1))`$. Also $`A\ge m+1\gt\delta P/t`$ (automatic for $m=0$). This proves necessity in (11).

## One full decision

The construction uses no lower premises. For $g$ in (12) and $`D=1+\lfloor P/g\rfloor`$, we have $`P\lt gA`$ and $`D\le A`$. Use any $D$ rows of a longest list, in order. At $`k\ge P`$ use just $P$ available vertices and a unary count with $P+1$ words, since $`A\ge P+1`$ there. The [selector (10)](witness.md#the-physical-gates) including all flags costs $`O(P^3)`$ gates. If using just the explicit bound, a largest color class gives at least $`\lceil 2^{k-24f(k)}\rceil`$ words, with $f$ from (3). One can choose the resulting width using this lower estimate for $A$ when $`k\lt P`$, or use the larger of this and the unary list length.

Follow [the one-call transfer](../l3-review-width/review.md#separate-full-decision-and-cap-checks). At port $(i,z)$ take the binary column $`c_i e_*+\sum_{e\ni i} e_{e,z_e}`$ and target $`e_*`$. The coherent row sums to the target by edge cancellation and the singleton charge. Every positive superset therefore spans it. On any negative subset the common table entries, with value one at the star, give a functional killing every enabled column and taking value one at the target. With raw weight $x$ and active rank $`u=\lfloor x/g\rfloor`$, enable the first $P-gu$ out of $P$ extra zero columns, using the decoded prefix flags. This preserves the span and gives weight $`P+(x\bmod g)`$ on $2P$ columns, including at $x=P$. The prescribed selector sees only raw weight. The positive receiver also sees the original ports.

The [uniform count](../l3-review-width/review.md#uniform-count-before-restricting-the-width) covers this whole interval at every nullity, including $g=1$ and $g=P+1$. It charges $`P^4 2^{g+O(\sqrt{\ell}+\log_2(1+g))}`$ gates with no further NOTs. This absorbs the selector and proves (12) and the upper side of (11). For $`A\ge\rho P/\ell`$ the exponent is at most $`4+1/\rho+o(1)`$, giving the stated strict slack.

For an unrestricted example take $`g=\lfloor\ell\rfloor`$ at eight and $`g=\lfloor c\ell\rfloor`$, $`c=\min(1,(b-4)/2)`$ at other fixed $`b\gt4`$. Use the $D$ ordinary binary ranks at length $`\lceil\log_2D\rceil`$. Every position has a carry from $`2^a-1`$ to $`2^a`$ for its place value $`2^a\lt D`$. That carry hits every later target from this position. Thus **all** pairs are hit on one full raw chain, with $`P^{5+o(1)}`$ upper price at eight and $`o(P^b)`$ at the other degrees. Any attempt to demand growing $F$ for every cheap decision already fails on this example, even on a subsequence.

## Minimum NOT count with the endpoints prescribed

Give the relative order of the $2r$ designated endpoints. Unpaired positions may be inserted in any gaps. Let $`K_b(M;P)`$ be the least number of physical NOTs in a size-$`P^b`$ full separator with these omissions in some allowed order, always requiring $`k\ge2r`$. One can require **exactly** these omissions and hits on all other pairs on one full raw chain for the same estimates. Keep $`0\le r\le\lfloor P/4\rfloor`$, a range including all $`r=O(\ell)`$. For each fixed $`b\gt4`$ on every sufficiently large order, under the three lower premises,

```math
\begin{aligned}
 K_b(M;P)&=\max\{2r,\ell-L+\lambda(M)\}+O_b(1),\\[0pt]
 \max\{2r,\ell-L+F/10\}-O_b(1)
    &\le K_b(M;P)\le\max\{2r,\ell-L+24F\}+O_b(1).                    \qquad (13)
\end{aligned}
```

Here $`\lambda(M)`$ can be taken on the paired coordinates alone. The lower inequalities hold for every fixed $`b\gt0`$ and all $r$, even for missing hits on the chosen residual chain. A prescribed order constrains one physical graph at a time. A lower bound quantified over allowed orders also covers redesigns retaining that prescribed restriction.

For $`r\lt\ell`$ choose $`g=\lfloor c\ell\rfloor`$ as above, including $c=1$ at eight, and take

```math
       k=\max\{2r,\lceil\log_2 D+\lambda(M)\rceil+2\}.
```

The universal choice $00,10,11$ on each pair gives $`\lambda\le r\log_2(4/3)`$, so $`k=O(\ell)`$. Then $`2k+1\le D\le A/4`$ eventually. Apply [the simultaneous tests](witness.md#explicit-simultaneous-tests) before thinning. This gives a single circuit with all the required hits at a cost of $`o(P^b)`$. A fully specified alternative uses $24f(k)$ in place of $`\lambda`$ and the largest color class. The integer packing is independent of the inserted positions. Ties can be settled by the first label in lex order. No family of physical evaluations needs to find an optimum list or compute a color.

For $`\ell\le r\le P/4`$ take $k=2r$ and $g=1$. Use all three patterns per pair as the starting list of length $`3^r\ge 3^\ell`$. It supplies $D=P+1$ even after a factor four loss, and $`2k+1\le P+1`$. Again (10) and the one call suffice. The same bound on $`\lambda`$ ensures $2r$ dominates the maximum in (13). For larger orders of $r$ the size comparison (11) still permits unused vertices. We have not required that many physical NOTs with simultaneous hits beyond the stated range.

## Consequences at the target scales

* If $`2r\le\ell-L`$, the excess over $`\ell-L`$ is $`\lambda+O_b(1)`$, of order $F$ for diverging $F$. Even arbitrarily slow divergence counts. If $2r$ is larger, retain the maximum in (13). With $`k\le\ell-L+s`$, **every** matching of unhit pairs on the extracted chain has $`F\le10s+O_b(1)`$. Thus the sum of logarithmic masses on disjoint intervals is bounded simultaneously, even across unequal scales. In particular a matching with $`F\ge5L`$ forces the midpoint and one with $`F\ge10L`$ forces $`\ell-O_b(1)`$.
* The distinction from $J$ affects the actual decision at eight. Take the [all-spans order (9)](cuts.md#a-family-attaining-the-leading-factor-in-7) with $`n=\lfloor L/100\rfloor`$. Then $`r=2^n-1=o(\ell)`$ and $`J/L\to\infty`$, yet the explicit upper gives $`k\le\ell-0.76L+O_b(1)`$. All its omitted pairs and every other hit occur in the same implementation. No positive constant times $J$ can be a necessary additive penalty here.
* For $`n=\lfloor c_0 L/\log_2 L\rfloor`$ with any fixed $`c_0\gt0`$, the same order has $`J\sim c_0L`$ and a smaller unbounded penalty $`\Theta(L/\log_2 L)`$ in (13). In both examples, the bound on the loss addresses actual legal word lists. A comparison of partition scores alone could not exclude the stronger lower proposal.
* All these estimates apply at the literal eighth power and every fixed degree above four, with the same degree for all sizes of saving. Restricting the matching hypothesis to a subsequence restricts just the resulting conclusion to that subsequence. The reviewed binary selector precludes a universal lower midpoint at all those degrees. No matching upper for degrees at most four is needed or claimed here.
