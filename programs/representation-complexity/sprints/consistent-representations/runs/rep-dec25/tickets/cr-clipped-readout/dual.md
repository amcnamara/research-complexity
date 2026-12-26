# Commuting products and a dual test for the clipped gap

RANK · `cr-clipped-readout` · 26 December 2026 UTC · candidate hand proof

## A reduction for the unrestricted scalar

On the [given labels](cuts.md#the-prescribed-table), let $`\Omega=\prod_i \Omega_i`$ be the full finite table, with probability measures $`\mu_x,\mu_y`$ at the two endpoints. Write $`d=T+1`$ and $`H(t)=\min(1,t^2)`$. Let

```math
 \mathcal P=\left\{\prod_{i=0}^{T}\sigma_i(g_i):
             \sigma_i:\Omega_i\longrightarrow\{-1,1\}\right\},\qquad
 \beta(\xi)=\max_{P\in\mathcal P}\sum_{\omega\in\Omega}\xi(\omega)P(\omega).
```

Here $`g_i`$ denotes the encoded label in a local function. For a signed mass table $`\xi`$ this is the classical multiplayer XOR bias times its total absolute mass. See [Briët and Vidick, Section 2.3](https://arxiv.org/pdf/1108.5647#page=8) for the bias convention. It is symmetric since flipping one local sign flips the product.

There are two reductions, with different accuracy guarantees.

1. **Exact.** Every admissible real scalar has the same table as a scaled mean of the terminal sign in a disjoint union of polylogarithmically many two-state stochastic chains. All transition matrices commute. The scale is polylogarithmic. This is still a single real train, with one signed row on the left of the product. The sign is averaged within the amplitude before it is squared or clipped.
2. **To vanishing error.** Allow all tables in $`C\,\mathrm{conv}(\mathcal P)`$ at any scale $`1\le C\le\exp(O(\ell))`$. This removes the width constraint entirely inside the convex hull. At any fixed inverse-polylogarithmic accuracy one can replace the table by a scaled **equal-weight** mean of polylogarithmically many deterministic sign products, with the same displaced second-moment cap and a vanishing gap loss. This gives commuting permutation updates on disjoint pairs. No coins are supplied to the table.

We give an exact dual formula for the second problem. Its variables are functions on the two laws and the only tests in its objective are products of signs of the individual labels. This also identifies a limitation of [the adaptive query obstruction](queries.md). Several state queries need not be implemented by a clip, but ruling out all commuting products as inputs to a clip would already resolve the original problem.

## Exact compilation

Let the scalar $A$ have full sup $S$ and width $W$. The [slice expansion](local.md#transport-after-a-local-refactorization) gives at most $`R=W^{2T}`$ products of one-label functions. Pad to $R$ and distribute constants so that

```math
         A=\frac{C}{R}\sum_{j=1}^R\prod_{i=0}^T f_{ij}(g_i),
          \qquad |f_{ij}|\le1,\qquad C=R\max(1,S).
          \qquad (1)
```

This uses bounded full-table slices of the same scalar, without assuming well-conditioned original cores. Both $R$ and $C$ are polylogarithmic since $T$ is fixed, however large. In block $j$ at slot $i$ put

```math
          B(t)=\frac12
          \begin{pmatrix}1+t&1-t\\1-t&1+t\end{pmatrix},
          \qquad t=f_{ij}(g_i).
```

Then $`B(t)B(u)=B(tu)`$. Initialize mass $`1/R`$ in the first state of each block and use terminal weights $`C,-C`$ in every block. This realizes (1) **exactly**, with nonnegative doubly stochastic commuting transitions of width $`2R`$. Conversely that form with the stated costs is an allowed real train subject to the same score and moment tests. Encoding order remains fixed, and the functions used at different slots may differ.

In particular $`A\in C\,\mathrm{conv}(\mathcal P)`$. For each term take independent sign choices with the prescribed means for each local input and then mix over $j$. Also each element of that convex hull has full sup at most $C$. Expanding products of two such means gives the uniform estimate

```math
       |(\mathbb E_y-\mathbb E_x)A^2|
          \le C^2\beta(\mu_y-\mu_x)\le C_0 C^2 h=o(1).
          \qquad (2)
```

Use closure of sign products under multiplication and [the three-block estimate](cuts.md#conditioning-and-harmonic-estimate) for a single product. So the center cap follows automatically from the displaced cap in this whole relaxation.

## Equal-weight sign products

Let $`A\in C\,\mathrm{conv}(\mathcal P)`$ with $`\mathbb E_y A^2\le10`$. For $`0\lt\epsilon\le 1/2`$ sample

```math
               m=\left\lceil 4 C^2\epsilon^{-2}\log(4|\Omega|)\right\rceil
```

independent products from a mixture representing $`A/C`$. The scaled sample mean $B$ has uniform error at most $`\epsilon`$ for some fixed sample by the bounded independent mean estimate and a union bound over all cells. Here $`\log|\Omega|=O_T(b)`$ by the gate lengths. Thus $m$ is polylogarithmic at $`\epsilon=(\log N)^{-a}`$ for any fixed $`a\gt0`$. The table $`B/(1+\epsilon)`$ satisfies the displaced cap by the triangle inequality in $`L^2(\mu_y)`$. Its center cap follows from (2). The absolute change in gap is at most $`8\epsilon`$ by the 2-Lipschitz property before rescaling and $`H(t)/(1+\epsilon)^2\le H(t/(1+\epsilon))\le H(t)`$. A local sign of $`-1`$ merely swaps the two states of the corresponding block.

Equivalently the amplitude after compilation is a fixed multiple of $`m-2Z`$, where $Z$ is the Hamming weight of the bitwise XOR of $d$ local binary strings of length $m$. All strings in the dictionaries are specified in advance, one per local label. This reduction removes real-valued cores when testing an asymptotic **fixed margin**. It does not assert that a gap arbitrarily close to $`0.30`$ from above stays strictly above it after approximation. The [word extraction](extraction.md#selecting-a-common-table) has fixed slack.

## Dual formula

For $`C\gt0`$ define $`V_C`$ as the maximum of $`\mathbb E_y H(A)-\mathbb E_x H(A)`$ over the convex hull scaled by $C$, with $`\mathbb E_y A^2\le10`$. For a set $`D\subseteq\Omega`$ and a real function $`a:\Omega\to[-1,1]`$, put

```math
\begin{aligned}
 J(D,a;p,z,u)={}&\mu_x(D)-\mathbb E_y[p(1+a^2)]
                  +\mathbb E_x[{\bf1}_D z^2]+2\sqrt{10}\|u\|_{L^2(\mu_y)}\\[0pt]
     &+2C\,\beta\big((pa-u)\mu_y-{\bf1}_D z\mu_x\big).
\end{aligned}
```

Then exactly, for each finite table,

```math
        V_C=\max_{D,a}\ \inf_{\substack{0\le p\le1\\z,u\ {\rm real}}}
                             J(D,a;p,z,u).
        \qquad (3)
```

Here $p,z,u$ are functions on the table. Only the values on the displayed supports matter. In particular the infimum is **inside** the choice of center set and signed displaced tangent. A universal upper bound requires handling arbitrary such choices, including ones informed by the scalar.

For the proof use the two scalar identities

```math
 \begin{aligned}
 H(t)&=\max_{|a|\le1}\min(1,2at-a^2),\\[0pt]
 -H(t)&=\max(-1,-t^2).
 \end{aligned}
```

For the first, the quadratic tangent is at most $`t^2`$, and $a$ equal to $t$ clamped to the unit interval attains the formula. At center let $D$ select the negative square and take $`-1`$ elsewhere. Moving the two maximizations outside that over $A$ is legitimate since the choices are joint and the table is finite.

At a fixed $`D,a`$ now take $A$ over the whole compact scaled hull. For each cell the inner minimum at displacement is the infimum over $`p\in[0,1]`$ of $`1-p(1+a^2)+2paA`$. On $D$ use $`-A^2=\inf_z(z^2-2zA)`$. To impose the cap add

```math
               \inf_u \left(2\sqrt{10}\|u\|_{L^2(\mu_y)}
                              -2\mathbb E_y uA\right).
```

This is zero within the cap by Cauchy–Schwarz and minus infinity otherwise by scaling $u$ along $A$. Before infimizing, the sum is affine in $A$ and continuous convex in the other three functions jointly.

For clarity the minimax exchange needs no compactness in $u$. Given a level strictly above the maximum of the inner infima, for each $A$ some triple gives a value strictly below that level. These open sets have a finite subcover. The vector of values of those finitely many triples ranges over a compact convex set as $A$ varies. It misses the closed orthant where every coordinate is at least the level. Strict separation gives nonnegative separating weights, normalizable to sum one, with weighted value strictly below the level everywhere. The averaged triple does at least as well by convexity. Taking the level down proves the exchange, as the reverse inequality is immediate. Finally maximize the linear functional in $A$ over the scaled hull to get exactly the last term of $J$. The constants combine to $`\mu_x(D)`$. This proves (3).

## Decision supplied by the formula

A uniform $`V_C\le0.30`$ for all allowed scales eventually would exclude the proposed scalar by (1). Even $`V_C\le0.30+o(1)`$ would suffice for the parent word implication with its fixed margin. Conversely a fixed excess over $`0.30`$ at some polylogarithmic scale gives an admissible table by the finite sampling argument, on the same horizons. A positive result for this relaxed test alone would still have to be made compatible across programs and exteriors to address whole-word TV.

The missing step in (3) can be stated as a question about signed measures. For every $D,a$ can one select a fraction $p$ of the displaced mass and signed weights $z$ on the selected center set, with a correction $u$, so that their difference has sufficiently small classical XOR bias within the displayed cost? Unweighted mixing bounds only $`\beta(\mu_y-\mu_x)`$. For example when $`\mu_x=\mu_y`$, choose $`p={\bf1}_D,z=a,u=0`$ to get zero for every $D,a$. For the two actual laws the same choice would need control of products with an arbitrary mask and tangent. The [changed-law control](walk.md) satisfies exponentially small unweighted bias and has an allowed train with gap above $`0.8`$, hence also a large value in (3) on those changed laws by (1) and (2). The full optimization is a substantive extra requirement.

## Checks

[Dual.lean](Dual.lean) checks multiplication of the stochastic blocks, signed output, lower tangent and attainment, mixture inequality and center envelope. Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` with `--trust=0 -DwarningAsError=true` give only `propext`, `Classical.choice` and `Quot.sound` or subsets.

[dual.py](dual.py) with `python3.13 -B` checks 2,058 exact bit products, 3,888 rational dual inequalities on small grids, and a matched parity value $`4/9`$ at scale $`2/3`$. In that example the cap is nine and inactive. On two binary inputs compare the two parity classes. The average of the constant and the parity product, scaled by $`2/3`$, realizes the upper bound $`(2/3)^2`$ from the full sup. The compilation, concentration, convex separation and asymptotic implications are hand arguments.
