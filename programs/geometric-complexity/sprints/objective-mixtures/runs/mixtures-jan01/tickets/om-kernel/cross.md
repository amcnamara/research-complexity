# Independent signed changes on two opposite payments

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** The [first bound](corrections.md) left two ways to pay a large rank, selected subtractions or different representatives of the same row. Here the lower bound measures **only the corrections actually selected**. Coefficients at identical rows may be unrelated.

Suppose the [joint table](../../../../MODEL.md) has polynomial width $b$. Near every pure mask one can keep all single-label frequencies fixed and keep all pair frequencies in a single strict order. In that region two mixtures have disjoint negative winning faces. Each pays on **one zero-word column winning at the other mixture**. In each direction there is a set of paid indices of size

```math
 \begin{cases}
  \Omega_P(D/\log^2 D) & b\le n^P,\\[0pt]
  \Omega_K(D/(\log D\log\log D)) & b\le K D\log D .
 \end{cases}                                                        \qquad (1)
```

Here $`D=n(n+1)/2`$. The sets are disjoint. On either one the differences of actual normalized corrections span the entire coordinate space. Yet **no nonzero change in their span can be supported inside that set**. The variation uses other coordinates too. It may take many mixtures to span these directions.

The same result holds on any separate factorization of the negative losses alone, using its own width for the bounds on the number of coordinates. The polynomial joint width is still needed for the supply of different winning faces. This is a necessary condition on every redesign. It does not improve the unrestricted order of $`B(n)`$.

## A charge from any collection of open regions

Let $W$ be a polytope of allowed **mixture weights**, with relative interior taken in its affine hull. For each negative vertex $q$ use the affine function

```math
 t_q(\lambda)=\sum_A\lambda_A T_A(q),\qquad
 \Delta_\lambda=\min_q t_q(\lambda),\qquad
 T_\lambda(q)=t_q(\lambda)-\Delta_\lambda .
```

Identify functions agreeing on $W$. Keep the $M$ distinct profiles winning on relatively open subsets. Pick an interior mixture $`\lambda_i`$ in each such subset where all other profiles lose strictly, and a winning vertex $`q_i`$. These choices exist by avoiding finitely many proper hyperplanes. If $`M\gt1`$, every interior point of $W$ has positive subtraction. A zero minimum there would make a nonnegative affine $`t_q`$ vanish throughout $W$, excluding any other open profile. The closed regions of the retained profiles cover $W$ even when further vertices tie on its boundary.

Use $a$ slots on the side being measured. For the joint table take $`a=b`$ and $`f_i=f(0,q_i)`$. Alternatively take any nonnegative factorization of $T$ at all mixtures, with $`f_i`$ the column for $`q_i`$ there. This includes slacks at fixed preimages in a real lift of $Q$. Finite attained supports give the nonnegative multipliers with free equations and even unbounded fibers. Keep any pure coefficients and write $`C\lambda`$ for their average. On the relative interior choose **any** valid multipliers $`c_\lambda`$ and set

```math
 v_\lambda=(C\lambda-c_\lambda)/\Delta_\lambda,\qquad
 L=\mathrm{span}\{v_\lambda\},\qquad
 H=\mathrm{span}\{v_\lambda-v_{\lambda'}\}.
```

Each $`v_\lambda`$ pairs to one with every column. This is [exact subtraction](corrections.md#fixed-data-and-varying-choices), also valid on $T$ alone. In particular $H$ has codimension one in $L$.

**Finite assertion.** Write $`R_a(s)=\sum_{j=0}^s\binom aj`$. If $`M\gt R_a(s)^2`$, there are distinct $i,j$ and a set of at least $s$ indices in **each** of

```math
 \mathrm{supp}(c_{\lambda_i})\cap\mathrm{supp}(f_j),\qquad
 \mathrm{supp}(c_{\lambda_j})\cap\mathrm{supp}(f_i)                    \qquad (2)
```

on which $H$ projects surjectively and has no nonzero vector supported there. Thus for either chosen set $Z$, its cut dimension $`\dim H-\dim H_Z-\dim H_{Z^c}`$ equals $`|Z|`$, where subscripts denote supported vectors. No tree is presumed to contain this cut. The two original supports in (2) are disjoint by zero diagonal payments. Every retained coordinate makes a strictly positive contribution in its original row and column. The estimate still applies to every sublist of more than $`R_a(s)^2`$ of the open profiles, with no new choices of the factors.

### Compressing the supports for the proof

All $`f_i`$ induce the same functional on $L$. Represent this functional by a vector $`y_i`$ supported on a subset $`B_i`$ of the support of $`f_i`$ such that the coordinate evaluations in $`B_i`$ are independent on $L$. Simply take a basis among these evaluations and expand the functional. Signed coefficients suffice. Even nonnegative ones are possible by taking a minimal nonnegative representation within the original support. For a dependence on such a support orient it with some positive entry and subtract the smallest positive-coefficient ratio, contradicting minimality.

**The representation preserves the whole profile on $W$.** Whenever $`q_i`$ wins in the interior, $`c_\lambda`$ vanishes throughout the support of $`f_i`$. Consequently

```math
 (C\lambda)^\top y_i
    =c_\lambda^\top y_i+\Delta_\lambda v_\lambda^\top y_i
    =\Delta_\lambda=t_{q_i}(\lambda).
```

The outer expressions are affine and agree on a relatively open set. Move a short distance from $`\lambda_i`$ toward any other point of $W$ to extend the equality there. Hence at every interior weight $`c_\lambda^\top y_i=T_\lambda(q_i)`$. This step requires no regularity in the chosen multipliers. Thinning a column at an isolated tie without the open region would not justify it.

Put $`Y=\mathrm{span}\{y_i\}`$, so $`Y\perp H`$. Choose $`A_i`$ among the positive coordinates of $`c_{\lambda_i}`$ giving a basis of their coordinate evaluations on $Y$. Then

```math
        A_i\cap B_i=\varnothing,\qquad
        A_i\cap B_j\ne\varnothing\quad (i\ne j).
```

Indeed if every evaluation in $`A_i`$ killed $`y_j`$, the entire multiplier would kill it, contradicting strict profile loss. These are auxiliary basis choices. No payment on a new or artificial column is being charged.

### Both orientations must have large intersections

The truncated inclusion-exclusion matrix

```math
 P_{ij}=\sum_{\substack{S\subseteq A_i\cap B_j\\ |S|\le s}}(-1)^{|S|}
```

has rank at most $`R_a(s)`$, by factoring the two subset indicators for each $S$. Its diagonal is one. It vanishes on every nonempty intersection of size at most $s$. If no pair had both intersections larger than $s$, the entrywise product with its transpose would be the identity. Multiplying the factorizations would give $`M\le R_a(s)^2`$. This is the classical [fooling-set rank argument](https://arxiv.org/pdf/1208.2920v3#page=1) applied to the truncated matrix.

For the resulting pair consider $`Z'=A_i\cap B_j`$. Its coordinate functionals are independent on $Y$ and on $L$ simultaneously. On restricting from $L$ to $H$ at most one rank is lost. Drop at most one index to obtain $Z$ still of size at least $s$, with projection of both $Y$ and $H$ onto all coordinates there. Since $`Y\perp H`$, a vector in $H$ supported on $Z$ pairs to zero with every vector on $Z$, so vanishes. Interchange $i$ and $j$ for the other set. This proves the finite assertion.

## Supplying many profiles in the same chamber

Use [OUTER's packing, Sections 1, 2 and 4](../om-outer/grid.md) at `f158d26149798ca79c0526ac674b76ca22e4c86a` and the exact product count as in [OVERLAP](../om-overlap/grid.md) at `939d2bacc2accc1f995ca48e74a1c719db7830c4`. The following details specify which parts enter.

* Take $`r=\lfloor n/12\rfloor`$ and $`d=\lceil 8(P+1)\log_2 n\rceil`$ for $`b\le n^P`$, with fixed $`P\ge1`$. OUTER gives $`N^2`$ blocks with $`N=\Theta(r/d)`$. Each block independently chooses a subset $`J_e\subseteq[d]`$. At a word indexed by block $e$ and subset $X$, the loss is $`\mu g(|J_e\cap X|)`$, with $`g(j)=(j-1)(j-2)/2`$ and common $`\mu\gt0`$.
* In that packing a block has slope and intercept strings and data addresses at $d$ nonzero positions in each prime digit. Two distinct blocks have at most one common address since two positions determine a line in every digit. If they meet, every differing intercept digit has a different slope digit. Thus the first-differing-intercept test contributes zero in the shared-address case. The unequal-slope test contributes one then, so one extra data hit is harmless. Without a shared address there are one or two selector hits. The balancing masks hit the pin and at most one data label. This verifies the off-block zeros used here. The digit budget and padding are those of the cited construction.
* The hull $W$ of these array mixtures can use the additional common tight average of OUTER, Section 4, and a common positive scale small enough to preserve the strict ordering of pair frequencies. Single frequencies are fixed by the balancing masks. The pin with fillers and the complementary pairs keep the added average tight on every tested word. Relabeling and shrinking put $W$ arbitrarily close to any prescribed pure mask. All winning vertices there still win at that mask by finite strict gaps. Only $`\mu`$ changes in the loss formula.
* Assign each array to a winning open profile on its closure. Within one class take the same representative vertex for every column. At each block the projected rows then have a cover by at most $b$ rectangles of disjoint entries avoiding single hits, by retaining one array per projection. There are at most $`b2^d`$ pairs of a projected subset with a disjoint decoration by [the rectangle count](corrections.md#an-unconditional-cost-for-the-selected-corrections-alone). There are $`3^{dN^2}`$ decorated arrays overall. Even correlated classes contain at most the product of their projected counts. Thus

```math
          \log_2 M\ge N^2(d\log_2(3/2)-\log_2 b)=:G
                    =\Omega_P(D/\log D).                              \qquad (3)
```

The robust error estimate in OUTER is unnecessary. All profiles, their representatives and the chosen correction span here concern the same hull of weights. They may change when the body or dictionary is redesigned.

For polynomial $a$, the inequality $`R_a(s)\le(a+1)^s`$ for positive $s$ gives $`s=\Omega(D/\log^2 D)`$ with $`R_a(s)^2\lt2^G`$, by taking $`s=\lfloor G/(4\log_2(a+1))\rfloor`$. The constant may depend on both polynomial caps. At $`a\le K D\log D`$, use $`s=\lfloor cD/(\log D\log\log D)\rfloor`$. Then $`2\log_2 R_a(s)\le 2s\log_2(\mathrm e K D\log D/s)\le(4c+o(1))D/\log D`$. The binomial estimate uses the upper cap rounded up if necessary. A sufficiently small fixed $c$ works, giving (1) for the joint factors. All logs in these estimates are binary.

## What this tests

[The disjoint support argument](../om-split/orders.md) at `cf47aff1990803018b363831c81ca6c15104c773` charges column rank at order arrays. The [supervisor's two bases](../../reports/2027-01-01-pivots.md) at `0602f85fa20d052e5924c2fafa15d25c39c21949` concern invisible **column** motion at one active support. Here the relevant space is generated by the actual signed **row corrections**. The rank in (1) is on indices contributing to a single crossed zero-word entry per direction. It is a rank over a family of mixtures. A sum over pairs would need a further argument excluding reuse.

[Cross.lean](Cross.lean) checks the truncated sum, its binomial budget, the square rank inequality, the two-direction intersection theorem, support vanishing, normalization, the affine extension step and absence of supported motion given surjectivity of the opposing space. Lean 4.19.0 at trust zero with warnings as errors reported only `propext`, `Classical.choice` and `Quot.sound`. I also replayed the pinned `grid.py` files from OUTER and OVERLAP above, including OUTER's 187,616 entry checks and OVERLAP's three slot layouts. The coordinate bases, geometric application, packing and rates remain hand proofs. Replay with the [same toolchain](corrections.md#evidence-and-comparisons), substituting `Cross.lean`.

For attribution, [Friesen, Hamed, Lee and Theis, v3, equation (2)](https://arxiv.org/pdf/1208.2920v3#page=1) credit the square rank bound to Dietzfelbinger, Hromkovič and Schnitger. The present application uses only the elementary factorization proof above. I compared the local semantic and title indexes for restricted intersections and set pairs and sampled citations and references for `arxiv:1208.2920` and `10.1016/j.ejc.2015.02.016`, with the [same snapshot limits](corrections.md#evidence-and-comparisons). I did not collate all editions. Independent verification and priority are open.
