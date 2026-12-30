# Keeping integer prices at bounded raw observation height

**Separate candidate.** The [finite rank condition](rank.md#a-finite-sufficient-condition) extends to integer prices of polynomial bit length under the raw row height premise of [the two-read precision note](https://github.com/amcnamara/research-complexity/blob/7112d9e76470ddb7666589d03fab9ce4ca0d667e/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/two-round-faces/precision.md). Repeatedly clearing the denominators of observation rows *after* multiplying by earlier right inverses gives an unnecessarily fast-growing bound. Instead retain an integral basis of linear functionals on the original price space. Only the scale factors multiply.

## Hypothesis and box

On each execution at a tested integer price, treat previous answer functions as constants and substitute one winning slot consistently at every earlier maximum. Require that each resulting raw observation slope row, for every such tie choice, is proportional to an integer row of entry magnitudes at most $`H\ge1`$. Zero rows are allowed. No such premise is needed on biases or on the final optimizing polyhedron. The rank charge still uses formal maximum symbols. Neither the height nor a grid appears in the real-price result.

Keep the parameters in [the rank proof](rank.md), with integral upper bounds $`B,b_*,H`$. Put $`D=D_n`$ and

```math
\begin{aligned}
I&=D!\,H^D,\qquad P=4096(n+1)^4,\\[0pt]
U&=1+4(1+nB)^3(16D+1),\\[0pt]
V&=P(2D^3I+1)+D^2I,\\[0pt]
T_*&=64 b_*^2(z^2+1),\qquad R_*=4z^2T_*,\\[0pt]
R_0&=U^{(p+1)(d+1)} V^p R_* .
\end{aligned}
```

It suffices that all protocol hypotheses and unit accuracy hold on the integer cube of radius $`R_0`$ in maximum norm. In particular $`b_*\ge(3/2)^z`$ under the same rank deficit. With polynomial budgets and polynomial $`\log(2H)`$ in the stated growing regime, the bit length of $`R_0`$ is polynomial. The construction proves existence of probes. It gives no running-time assertion.

## Integral coordinates on a single transcript

Maintain an invertible $`D\times D`$ integral matrix $`S=(F;Q)`$, written as a stack of frozen and live rows. All entries have absolute value at most $H$. Write $`Jx=S^{-1}(0,x)`$. The current integer box of independent block prices $x$ is sent to the original prices by

```math
y=y_0+\sigma Jx,\qquad y_0\in\mathbb Z^D,\quad
\sigma\in\mathbb Z_{\gt0},\quad \sigma J\text{ integral}.
```

The target is affine in $x$ plus $`\sigma`$ times the current maximum of supports. All earlier answers are fixed and the ordinary signals are affine throughout the integer box. An affine form constant there has zero slope by testing zero and each unit vector. The rank pullback therefore works unchanged.

Each live row has zero-one coefficients. **Within each block** live rows have disjoint supports in the raw coordinates. Different blocks can overlap heavily. Initially $`Q=S`$ is the identity, $F$ is empty, $`\sigma=1`$ and $`y_0=0`$.

**Ordinary phase.** For a positive-cost layer use the reviewed integer grid choice in [the rank proof](rank.md#following-one-transcript). For required outgoing integer radius $`R\ge1`$ use multiplier $`(16D+1)R`$, since the total live dimension never exceeds $D$. The register and tilt entries have magnitude at most $`1+nB`$. Expanding the quadratic score gives coefficient bound $`4(1+nB)^3`$. The substitution consists of an integer translation and coordinate inclusion. Move the deleted live rows to $F$, keep $`\sigma`$ unchanged and translate $`y_0`$ accordingly. This needs incoming radius at most $`UR`$, also sufficient for one negative-singleton padding operation per phase. Zero-cost affine wiring needs no change. This argument fixes winners even if the integer heights of individual ordinary slopes are unbounded.

**Observation.** Let $A$ consist of the integral representatives of the current raw observation rows on this transcript. A representative input in the current box exists, and the fixed earlier slots are consistent winners there. Thus the height premise applies before the current answer. The condition on the current variation $w$ is $`AJw=0`$, since $`\sigma`$ and nonzero row multipliers do not affect kernels. At a nonfinal step also impose $`Ew=0`$, where $E$ selects the single and control coordinates discarded in [simultaneous restriction](repack.md). Use no such extra equations at the final step.

Let $G$ be the stacked extraction of child prices selected there, or the last nonconstant coefficient extraction in [the final read](rank.md#following-one-transcript). It maps the simultaneous kernel of $`AJ`$ and $E$ onto all new prices. There is no need to prescribe a particular right inverse. The new live rows are

```math
Q'=GQ .
```

Each child uses just one parent. A data pair contributes to at most one single or pair of that child with coefficient one. The last read also allows the first bit fixed to one, in which case a monomial may disappear or become a constant instead. Hence each child separately inherits disjoint zero-one rows. A parent pair may contribute to multiple children, which is why the assertion is made within each block.

Keep an independent basis **chosen from the rows** of $F$, $A$ and $`EQ`$ together. Adjoin $`Q'`$. These rows are independent. Indeed the common kernel of the frozen rows consists exactly of $`Jw`$ with $`AJw=0`$ and $`Ew=0`$, and $`Q'Jw=Gw`$ is onto on this space. Complete to a basis by adding raw coordinate rows to the frozen part. Reorder it as $`S'=(F';Q')`$. All entries still have magnitude at most $H$. This step avoids taking any large coefficients from an echelonized row basis.

Set $`J'v=(S')^{-1}(0,v)`$, $`q=|\det S'|`$. Both $q$ and every entry magnitude of the integral matrix $`qJ'`$ are at most $I$ by determinant expansion. To lift new integer prices $v$, take the current variation

```math
w=Q(qJ'v).
```

Since $`FJ'=0`$, we have $`Jw=qJ'v`$. Thus $`AJw=0`$, $`Ew=0`$ and $`Gw=qv`$. In particular **all** child scores have the same positive scale. At the last step any extra constant in the extraction is affine in $v$.

Use $`x=\lambda u+w`$ with the center $u$ from the relevant face exposure. For $`\lVert v\rVert_\infty\le R`$, the variation has norm at most $`D^2IR`$. Each generator's score changes by at most $`D^3IR`$, so $`\lambda=(2D^3I+1)R`$ preserves the integral gap. The center has entry magnitudes at most $P$. Indeed each parent has at most $`8(n+1)`$ local penalties (one per data bit, proxy pin, relay or spare pin) with coefficient sums at most $`32(n+1)`$ each. The common multiplier in [the exposure](repack.md#one-center-for-all-parents) is therefore at most $`1+256(n+1)^2`$, and the one-hot square has coefficient sum at most $`(1+n)^2`$. Singleton and disagreement penalties in the last step fit the same bound. Hence incoming radius $`VR`$ suffices. The new raw price is exactly

```math
y=\big(y_0+\sigma J(\lambda u)\big)+\sigma q J'v .
```

This is the invariant with new scale $`\sigma q`$. No change to the chosen incoming radius depends on an answer.

**Terminal test.** Allocate radii backwards as in the real proof. Every step sends integer points into integer points on the specified transcript. Divide the output by the final positive scale, subtract the affine remainder and use the [integer probes of the review](https://github.com/amcnamara/research-complexity/blob/3d9e1bf68fb5261e7b091d108f0a25fcbdbda1e3/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-rounds/review.md#terminal-envelope-at-error-one). Their prices have norm at most $`R_*`$. The scaled error is at most one and the same positive envelope budget applies. No rounding of answers or continuity of decisions is used.

The previous [menu center test](https://github.com/amcnamara/research-complexity/blob/401dbbe8dc162d03032386c922043d3054baa632/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/adaptive-prices/center.md#finite-precision-on-the-center-transcript) also isolates the observation height issue. On any fixed finite price set one generic real row separates the points, so a finite test without a height or comparable precision condition cannot give the asserted rank obstruction.
