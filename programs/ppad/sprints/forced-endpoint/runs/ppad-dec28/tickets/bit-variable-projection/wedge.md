# A local inequality when both ends may move

This is the geometric part of a candidate proof of the compression property in [the arity test](arity.md). A difficulty with [one moving site](placement.md) was a perfectly balanced cut through its neighbours. Here each neighbour gets its **own** pair of possible sites. A small reservation between two neighbours will matter.

## Nine parties

Use parties $`C_i,A_i^+,A_i^-`$ for $i=0,1,2$. Allow all unordered pairs as supply edges. The demand vector $u$ has weights

```math
 u(A_i^+,A_i^-)=1/6,\qquad
 u(C_0,C_1)=u(C_0,C_2)=1/4
```

and is zero elsewhere. The six $A$ parties are fixed. Place each $`C_i`$ independently at one of its two anchors $`A_i^\pm`$ with equal probabilities. For a pseudometric $P$ on the six anchors let $R(P)$ be the list of **expected** prices of all the supply edges under this rule. In particular write

```math
\begin{aligned}
 x_i &= P(A_i^+,A_i^-),\\[0pt]
 Q_{ij}&=\tfrac14\sum_{a,b\in\{+,-\}}P(A_i^a,A_j^b),\\[0pt]
 b_{ij}&=\tfrac12\sum_{b\in\{+,-\}}\big(P(A_i^+,A_j^b)-P(A_i^-,A_j^b)\big),\\[0pt]
 S&=u\cdot R(P)=\tfrac16(x_0+x_1+x_2)+\tfrac14(Q_{01}+Q_{02}).
\end{aligned}
```

Always $`|b_{ij}|\le x_i`$. Put

```math
\begin{aligned}
 z&=\tfrac12(x_0-b_{01}b_{02}/x_0),\\[0pt]
 L&=\tfrac14(x_1+x_2)+\tfrac18|x_1-x_2|+z+\tfrac18\min(z,x_1).
\end{aligned}
```

Set $z=0$ when $`x_0=0`$. This is continuous since $`0\le z\le x_0`$. We will use **ordered** neighbours, so the asymmetry of the last summand is intentional.

**Lemma.** Fix rational $`\eta\gt 0`$. There is a constant $H$ such that for every sufficiently small rational $`\delta\gt 0`$ there is a compact convex set $K$ of nonnegative supply vectors with these properties.

* For every $`c\in K`$, $`\lVert c-u\rVert_\infty\le H\delta`$ and, for every $P$,
```math
       c\cdot R(P)\le S+\delta(Q_{12}-L+\eta S).
       \qquad (1)
```
* For every placement in a $`\mathrm{CAT}(0)`$ space with nine-party distance list $D$ of positive diameter,
```math
                  u\cdot D\lt\max_{c\in K}c\cdot D .
                  \qquad (2)
```

The constants depend only on the displayed local problem and $`\eta`$.

## Equality for mixtures of prices

Take any probability mixture of prices normalized by $S=1$. This is a compact price domain by connectivity of the pairs in $S$. Write bars for expectations. Suppose a $`\mathrm{CAT}(0)`$ distance list $D$ is dominated entrywise by $`\overline{R(P)}`$ and $`u\cdot D=1`$. Equality holds on every demand pair. We claim

```math
                             \overline{Q}_{12}\ge\overline L .
                             \qquad (3)
```

Use two party names for their distance in $D$. The bounds on $`C_0 A_0^\pm`$ are $`\bar x_0/2`$, and $`A_0^+ A_0^-=\bar x_0`$. Thus $`C_0`$ is a midpoint. Suppose $`\bar x_0\gt0`$. For $j=1,2$ we have

```math
 C_0 C_j=\bar Q_{0j},\qquad
 A_0^\pm C_j\le\bar Q_{0j}\pm\bar b_{0j}/2 .
```

By squared-distance convexity at the midpoint,

```math
 \bar Q_{0j}^2
 \le \tfrac12\big((A_0^+C_j)^2+(A_0^-C_j)^2\big)-\bar x_0^2/4
 \le \bar Q_{0j}^2+(\bar b_{0j}^2-\bar x_0^2)/4.
```

Consequently $`|\bar b_{0j}|=\bar x_0`$ and both distance bounds are attained. Also $`b_{0j}=s_j x_0`$ almost surely for the **same** sign $`s_j`$ across the mixture. Thus $z=0$ almost surely for equal signs and $`z=x_0`$ almost surely for opposite signs.

If $`\bar x_0=0`$ or the signs agree, use $`Q_{12}\ge\max(x_1,x_2)/2`$ by the triangle inequality at each price. This proves (3) then.

In the opposite case $`C_1,C_2`$ lie beyond opposite endpoints of the midpoint segment, allowing equality with an endpoint. In particular

```math
 \bar Q_{12}\ge C_1 C_2=\bar Q_{01}+\bar Q_{02}.
```

For example, the segment from $`C_0`$ to each $`C_j`$ starts with the corresponding half segment. Choose the point at the same sufficiently small positive fraction $t$ on both segments. Their distance is $`t(\bar Q_{01}+\bar Q_{02})`$ and is at most $`t(C_1 C_2)`$ by convexity.

For each $j$, $`C_j`$ too is the midpoint of its anchors. The four anchor-to-anchor bounds between indices $0,j$ have average $`\bar Q_{0j}`$. By convexity, equality of $`C_0 C_j`$ with that average forces equality in the two successive midpoint averages, in **either order**. In particular the distances from $`A_0^\pm`$ to $`C_j`$ are averages of the two corresponding anchor distances. We need a lower bound of $`(\bar x_0+\bar x_j)/2`$ for $`\bar Q_{0j}`$. To see this, apply the same squared midpoint argument with the indices exchanged to get $`|\bar b_{j0}|=\bar x_j`$. The four averaged prices form a nonnegative two-by-two matrix whose two row means differ by $`\bar x_0`$ and whose column means differ by $`\bar x_j`$. Since row entries in the same column differ by at most $`\bar x_0`$, the row difference is saturated in both columns. Its least entry is therefore $`\bar Q_{0j}-(\bar x_0+\bar x_j)/2`$, as claimed.

Hence $`\bar Q_{12}\ge\bar x_0+(\bar x_1+\bar x_2)/2\ge\overline L`$. This proves (3). The argument for (3) also holds in the closure of bounded lists of $`\mathrm{CAT}(0)`$ distances. One elementary justification is to add midpoints of every pair, repeating countably many times, and pass to a diagonal subsequence of all distances. The squared midpoint and convexity inequalities pass to the limit. After identifying distance zero and completing, dyadic interpolation gives the required segments and inequalities.

## Obtaining the supply set

For a small positive number $`\beta`$ take the intersection of the nonnegative orthant with all half-spaces (1) using $`\beta`$ in place of $`\delta`$. For small $`\beta`$ the right side is at least $1/2$ on normalized prices. A metric with all six anchors distinct bounds every component of the intersection by an absolute constant. Call this compact set $`K_\beta`$.

The maximum of $`c\cdot D`$ on $`K_\beta`$ equals the minimum cost of a nonnegative combination of the $R(P)$ dominating $D$, charging the right side per unit of combination. This is the finite-dimensional cone separation argument from [the earlier test](placement.md). Indeed bounded cost bounds total coefficient, and the convex hull of the normalized pairs of prices and costs is compact. Adding downward slack on distances and upward slack on costs gives a closed cone. Separation at any lower cost has nonnegative distance multipliers and a strictly positive cost multiplier in absolute value since some $R(P)$ is positive throughout. Normalizing gives the asserted duality.

In checking strictness normalize the dominating combination to total coefficient one, rescaling $D$ accordingly. Then $`u\cdot D\le1`$. If strictness failed for a sequence $`\beta\downarrow0`$, pass to a limit of the bounded $D$ and the finitely many expectations, including $`\overline L`$. The limiting demand cost must be one, while $`\bar Q_{12}-\overline L+\eta\le0`$, contradicting (3). Thus fix one sufficiently small rational $`\beta`$ giving strictness. For $`0\lt\delta\le\beta`$ take

```math
                  K=(1-\delta/\beta)u+(\delta/\beta)K_\beta .
```

This proves both properties, including the bound with a constant $H$ independent of $`\delta`$.

## From distances to an identity of tensors

Here and in the application we use as external inputs the [Curvature theorem](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L158-L166) and [Strict spectral comparison lemma](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L157-L161) of OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*, November 24, 2026. These are preprint inputs, without independent verification here. Use the two-element field. Each wire equates two bit strings. Logarithms of the spectral values of the unit wires give a $`\mathrm{CAT}(0)`$ distance list, and positive diameter follows from the spanning-tree test in [the preprint's conversion argument](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compressor.tex#L61-L91).

By strictness and compactness of the spectrum a finite list of rational supplies suffices. Approximate from below, retaining (1) and enlarging $H$ by one if necessary, then take a finite subcover. Convex combinations retain the two bounds in the first property. For a common denominator multiple $B$ the wire tensor of $Bu$ is strictly below the direct sum of these integral supply tensors at all spectral points. Strict comparison gives a restriction of the demand scaled by $lB$ from a fixed number $`K_B`$ of copies of the $l$-th tensor power of that direct sum, for every positive integer $l$.

Expansion gives an **ordinary sum** of terms, each using a supply vector as in (1) scaled by $lB$ and a local linear map at each party. The term selector takes at most $`\lceil\log_2 K_B+l\log_2 f\rceil`$ bits for $f$ listed vectors. Its ratio to $lB$ is arbitrarily small by first increasing $B$ and then $l$. The demand and the supply can occur on the same pair of parties. No chosen placement changes the logical variables of a local map. Placement merely specifies where to contract that map with the old factors and how to convey its supply bits.
