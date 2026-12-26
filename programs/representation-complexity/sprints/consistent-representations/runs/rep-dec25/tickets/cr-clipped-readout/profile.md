# A single tensor for all short sums of products

RANK · `cr-clipped-readout` · 26 December 2026 UTC · candidate hand proof

## Necessary condition with the original gap

Suppose $A$ separates on the [original rotation slots](cuts.md#the-prescribed-table). The following consequence contains **no group in its input**. It asks for one real tensor of small ordinary tensor rank. It preserves the unsmoothed gap up to vanishing error and requires a common output distribution at each value of an inner product, including values outside the two tested bands.

Keep $`b,h,\ell,N`$ from that test. Put

```math
 q=2^{2b},\qquad \mathcal D=q^{-1}\mathbb Z\cap[-1,1],\qquad
 \alpha=2^{-\lfloor 9b/200\rfloor},\qquad \delta=h/\alpha.
```

Here $`\delta=q^{-1/400+o(1)}`$. Let $`u,v\in\mathcal D^{32}`$, with $`p=u^\top v`$. There must be an integer $K$, a bound $S$, and **one** real tensor

```math
 B(i,u_1,v_1,\ldots,u_{32},v_{32})
    =\sum_{a=1}^M b_a(i)\prod_{j=1}^{32}f_{aj}(u_j)g_{aj}(v_j),
       \qquad 1\le i\le K ,
       \qquad (1)
```

with $`K,M,S\le\exp(O(\ell))=q^{o(1)}`$, $`|B|\le S`$ on the full box, and each summand bounded by $S$ there as well. This is a sum of products of functions of **individual scalar coordinates**, simultaneously for every partition. There are laws $`\nu_p`$ on $`[-S,S]`$ indexed by $`-32\le p\le32`$. With $`H(t)=\min(1,t^2)`$, these have

```math
 \begin{aligned}
 \int t^2\,d\nu_p(t)&=m_*+o(1),\qquad m_*\le 10,\\[0pt]
 \int H\,d\nu_\delta-\int H\,d\nu_0&\gt0.30 .
 \end{aligned}
 \qquad (2)
```

For a uniform index $i$, at **every** input $`(u,v)`$, the cumulative distribution of $`B(i,u,v)`$ agrees with that of $`\nu_p`$ to $`o(1)`$ uniformly in the threshold, and the mean square agrees to $`o(1)`$. In particular the mean clip agrees to $`o(1)`$, since the clip is a bounded function of variation two. These conclusions hold also with $`p`$ replaced by any $`p'`$ within $`10/\sqrt q`$ in the stated interval. All errors are uniform. This leaves a gap at least $`0.30-o(1)`$ across whole bands near zero and $`\delta`$. Neither a random choice of a new tensor per cell nor the ability to read an entire vector in one factor is required.

The same tensor therefore applies at once to **every** real matrix expressed as a sum of 32 outer products with factor entries in $`[-1,1]`$. Evaluate the functions in (1) at the corresponding factor entries rounded to the nearest grid point. This changes the sum of products by at most $`64/q`$, so the distributional assertion holds at the original real entry. The rank in rows against columns is at most $M$ per index. Different factorizations giving the same entry must agree in the stated distributional sense. One may also interchange the two input sides independently in each term or supply entries from more parties.

An impossibility for (1)–(2) with this uniformity would settle the negative direction of the ticket. This is stronger information than separate comparisons of power moments. The additional index is internal to the necessary condition. The proposed rotation scalar that supplies it has no such index.

## Programming a real product with separate scalar slots

Use $`e=e_1`$ and let $X$ generate a unit-speed rotation taking $e$ towards $`e_2`$. Given $`v\in[-1,1]`$, let $`Q_\pm(v)`$ be rotations of the second and third coordinates taking $`e_2`$ to $`v e_2\pm\sqrt{1-v^2}\,e_3`$. Let $`X_\pm=Q_\pm X Q_\pm^{-1}`$. Their average is $`vX`$. Start with

```math
           S_2(t)=e^{t X_+/4}e^{t X_-/2}e^{t X_+/4}.
```

At $`t=\alpha u`$, each exponential with any fixed coefficient takes three slots, using the conjugating rotations depending on $v$ and a central rotation depending on $u$ alone. The order of application in the train is from the right. The first derivative at zero is $`vX`$ and $`S_2(-t)=S_2(t)^{-1}`$.

Use the classical symmetric triple jump, [Blanes, Casas and Murua, equation (2.4), p. 30](https://personales.upv.es/serblaza/2024_ActaNumerica_arxiv.pdf#page=30). For $`k=1,\ldots,10`$, put

```math
 \begin{aligned}
 a_k&=(2-2^{1/(2k+1)})^{-1},\qquad b_k=1-2a_k,\\[0pt]
 S_{2k+2}(t)&=S_{2k}(a_k t) S_{2k}(b_k t) S_{2k}(a_k t).
 \end{aligned}
```

For clarity, near zero use the analytic matrix logarithm defined by its power series at the identity. It is odd in $t$ for each symmetric formula. Suppose $`\log S_{2k}(t)=tvX+t^{2k+1}E+O(t^{2k+3})`$, true initially by oddness. The linear parts commute. At degree $`2k+1`$ the defect of the product from the exact exponential is $`(2a_k^{2k+1}+b_k^{2k+1})E=0`$, since using even one linear term along with the defect would raise the degree. The linear weights add to one. Taking the logarithm preserves agreement through that order, and oddness removes degree $`2k+2`$. The constants are uniform for $`|v|\le1`$ by bounded generators, finitely many compositions and the convergent local series. Consequently

```math
     \|S_{22}(\alpha u)-e^{\alpha uvX}\|\le C\alpha^{23},
           \qquad 2^b\alpha^{23}\le 2^{23-7b/200}=o(1).
     \qquad (3)
```

Negative coefficients are allowed since each slot can load any rotation. This application of the splitting rule requires no observation of a partial product.

For 32 pairs concatenate these words and use an overall rotation $R$ sending $e$ to $x$ and $`e_2`$ to the unit tangent from $x$ towards $y$. The cost is

```math
      32\cdot 9\cdot 3^{10}+1=17\,006\,113\le T+1.
```

Pad the remaining slots by identity. Orthogonality and (3) give endpoint distance at most $`O(\alpha^{23})`$ from $`w_p=R e^{\alpha p X}e`$. In particular $`w_0=x`$ and $`w_\delta=y`$. The high order in (3) allows one to use the unsmoothed laws even though the rounding resolution is much finer than the separation.

## The same tensor at every cell

Take $`\nu_p`$ to be the output law of $A$ under the original conditioning at $`w_p`$. All these endpoints are within $`O(\alpha)`$ of $y$. The [three-block comparison](cuts.md#conditioning-and-harmonic-estimate) on $`A^2`$ gives (2) with $`m_*=\mathbb E_y A^2`$ and uniform error at most $`\alpha\exp(O(\ell))=o(1)`$. The gap follows from the exact endpoints.

Now change all internal frames as in [the incidence test](incidence.md#changing-the-internal-frames), including the independent stabilizer at input, **without** any smoothing rotation. For each fixed cell the labeled slots after these changes have exactly the desired conditional law for the actual product of the splitting formulas, by telescoping and Haar invariance. Apply only the prescribed $b$-place encoding after changing frames. The law of any output event differs from that at $`w_p`$ by $`O(2^b\alpha^{23})`$, since one last-slot rotation couples the experiments and only labels next to rounding boundaries can change, as in [the regularity estimate](incidence.md#regularity-that-the-test-actually-grants). For $`|p-p'|\le 10/\sqrt q`$ add at most $`O(2^b\alpha/\sqrt q)=O(\alpha)`$. Both errors still vanish after multiplication by $`S^2`$, where $S$ is the original sup bound enlarged to at least one.

With fixed frame randomness each slot is a function of at most one of the 64 coordinates. By [maximum-volume expansion](local.md#transport-after-a-local-refactorization), the original train of width $W$ is a sum of at most $`W^{2T}`$ products of one-slot functions with each product bounded by $S$. Collecting factors using the same scalar coordinate yields (1) for one seed.

Take $`K=\lceil S^4(1+b)^4\rceil`$ independent seeds. There are at most $`(2q+1)^{64}`$ cells. For the cumulative distributions it suffices to consider all the possible values of the original finite table, numbering at most $`\exp(O_T(b))`$ by the word lengths. The same bounded independent mean estimate as in [the grid selection](incidence.md#one-fixed-table-and-simultaneous-control), at accuracy $`1/\sqrt b`$, has failure probability at most $`2\exp(-2K/(bS^4))`$ per threshold per cell, also for the one squared-output estimate per cell. A union bound fixes one list working throughout. Insert the index indicators into (1), at cost $`M\le K W^{2T}`$. Both sizes are $`\exp(O(\ell))`$. Only cumulative distribution and second-moment accuracy are asserted for the finite list. The continuous seed comparison before sampling used total variation.

## What this changes on a grid

For example, use the [point and line inputs](incidence.md#statement) with **new** parameters $q$ above, $`D=q\delta`$ and $`Z=\sqrt q`$. Here $D$ is an integer for large $N$. Take six terms to express $`p=(j-c)/q-am/q^2`$, using the real-factor version with four copies of $`j/(4q)`$. All unused terms can vanish. For $`j=c+\lfloor am/q\rfloor+t+u`$, $`t=0,D`$, $`0\le u\lt Z`$, the distance to $`t/q`$ is at most $`2/\sqrt q`$. Thus (1) gives the original gap up to $`o(1)`$ and a common distribution throughout each band. The same factors work on other inner products as well. The [direct Fourier estimate](incidence.md#linear-tests-on-the-grid) still gives exponentially small bias in $b$ per unit trace norm since $`D/q=\delta`$. The earlier six-rotation construction gives a better exponent in that estimate at the cost of selecting a scale and losing gap. Neither construction supplies the converse.

## Checks

[profile.py](profile.py) with `python3.13 -B` uses 194-digit decimal arithmetic in the three active coordinates. It checks the error ratios at five orders, recurrence coefficients, slot count and 32 terms of mixed signs. At a scaled precision $`b=400`$ with $`\alpha=2^{-18}`$, the 32-term matrix error multiplied by $`2^b`$ was about $`7.4\cdot10^{-14}`$. This is a splitting check, independent of the large floor in the asymptotic choice of $h$.

[Profile.lean](Profile.lean) verifies the first-order coordinates, leading defect cancellation given the root equation, rounding exponent and slot count. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0 -DwarningAsError=true`, gives only `propext`, `Classical.choice` and `Quot.sound` or subsets. Analytic estimates, disintegration and the tensor reduction remain hand arguments.
