# Full assigned span by an identity of scalar graphs

**Signed · author theorem.** Fix any one reference in advance. If the class of counting-size graphs in the question is nonempty, so is the subclass with **full** assigned dimension $`u=de`$ in [the test preceding (45)](https://github.com/amcnamara/research-complexity/blob/045dc46dc0f371c6a6c05674581ddcac9f98a8fc/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips/angles.md), even with forced assignments at that reference. The same expansion works at arbitrary size. It is an identity on an already supplied function, independent of how hard the function is. It gives no existence result for the inexpensive graphs. The example below only evaluates a tractable product.

## Hypotheses and what is measured

Use one acyclic graph for a scalar function $f$ with $G$ physical binary maxima and free real affine operations, coefficients, depth, reuse and direct input wires. For support on all real prices with pointwise sublinear error along each dilation ray, take the homogeneous limit by dropping biases at the same labels. Use this homogeneous graph throughout. We use the [two-bank prices, normalization and actual incident gradients](https://github.com/amcnamara/research-complexity/blob/c4af289580a0276041083cf577ecb2ca30b82225/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/two-changing-banks/crossed.md). The following properties suffice.

* Settings $`w=(A,C)`$ range independently over all binary matrices of shapes $t$ by $m$ and $q$ by $m$. Write $`r=tm`$, $`s=qm`$, $`d=tq`$, $`e=m^2`$, $`N=de=rs`$. The data are $`X=(x_h)_{h=ab}`$ varying on an open box with $`|x_h|\lt P`$, for fixed $`P\gt0`$. Address coordinates $`z_p`$ for $`p=ij`$ have derivatives $`-(M_w)_{p,:}`$ in $X$, where $`M_w X=AXC^\top`$. Other raw coordinates besides $`X,z`$ have zero data derivatives.
* At the tested ties take full-dimensional ambient incident cells reaching the prescribed no-flag and flagged winners. For each destination $p$ the flagged gradient less the no-flag gradient in the raw $X$ coordinates is row $p$ of $`M_w`$. Its difference in the address coordinates is the corresponding unit. The value and each individual crossed penalty must be preserved. No common choice of word is needed for separate occurrences of the same winner.
* The level $P$ and each bit times $P$ can be read by linear forms in the other raw prices, or with $`O(r+s)`$ helper maxima with zero data slope. In the [original array](https://github.com/amcnamara/research-complexity/blob/c4af289580a0276041083cf577ecb2ca30b82225/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/two-changing-banks/crossed.md#prices-and-penalties), minus the single price on a data bit gives $P$, and the mixed selector-data and flag-data prices give $`2P A_{ia}`$ and $`2P C_{jb}`$. In [the product](https://github.com/amcnamara/research-complexity/blob/045dc46dc0f371c6a6c05674581ddcac9f98a8fc/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips/product.md) one marker magnitude times $m$ gives $P$ and the signed markers then give all the bits times $P$ by affine operations.

Choose a positive open subbox at each setting with constant ternary record. For a strict hinge $`[b_g]_+`$ at reference $o$, let $`u_g`$ be the data slope there of $`[b_g]_+`$ if positive and $`[-b_g]_+`$ if negative, viewed as a column. Omit zero slopes and ties, retaining a label set $J$. For each setting and actual incident word take the incoming adjoint times the indicator of **not** using the positive branch when the reference was positive, or times the indicator of using it when the reference was negative. Difference the resulting quantities from no-flag to flagged at each destination to obtain the vector $`v_g(w)`$. This is the [selected slot convention](https://github.com/amcnamara/research-complexity/blob/045dc46dc0f371c6a6c05674581ddcac9f98a8fc/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips/advantage.md#slots-and-mixed-changes). In particular $`v_g(o)=0`$.

Write $`\Delta`$ for the anchored difference at $`(A,C),(A,C_0),(A_0,C),(A_0,C_0)`$ with signs $`+,-,-,+`$, where $`o=(A_0,C_0)`$. Let $`\Pi`$ subtract both one-bank conditional means and add the grand mean, under independent uniform banks. For a set of labels $`I\subseteq J`$, put

```math
   Y_I(w)=-\sum_{g\in I} v_g(w)u_g^\top,\qquad
   u(I)=\dim\mathop{\mathrm{span}}\nolimits\{(\Pi Y_I)(w):w\}.             \qquad (1)
```

The minus sign here has no effect on the tested dimension. The span is unchanged using $`\Delta Y_I`$ instead. Both operations kill exactly the sums of functions of the two banks separately, and each applied after the other gives itself. The [crossed identity](https://github.com/amcnamara/research-complexity/blob/045dc46dc0f371c6a6c05674581ddcac9f98a8fc/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips/advantage.md) gives

```math
        \Delta Y_J(w)X=(A-A_0)X(C-C_0)^\top,\qquad \Pi Y_J=\Pi M.            \qquad (2)
```

For the calibration at destination $`p=ij`$ and input $`h=ab`$ flip just $`A_{ia},C_{jb}`$ from the reference and take component $p$ of $`\Delta v_g`$. In the [determinant assignment](https://github.com/amcnamara/research-complexity/blob/c4af289580a0276041083cf577ecb2ca30b82225/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/two-changing-banks/destinations.md), use $e$ strict labels per destination with invertible forward rows and invertible calibration columns, paired to $h$ through nonzero entries. Call a label **eligible** if it occurs in some such choice. An assigned set can be the union in a particular choice, including a choice on a nonempty matching only. Every physical label enters (1) at most once.

## A strict selection identity

Write $`T,S`$ for $P$ times the left and right Hamming distances from the nominated reference, using the linear marker readings. Change raw coordinates by the invertible shear $`z^*=z+M_o X`$. Only $X$ now varies at $o$. The data gradient difference in these coordinates is $`M_w-M_o`$. This is fixed affine wiring.

Form the following auxiliary signals from the raw inputs, using $`[a]_+=\max(a,0)`$.

```math
 \begin{aligned}
    R&=4(T+S)-2P,\qquad B=\max_h |x_h|,\\[0pt]
    H&=\min(R-B,3P-2T,3P-2S),\\[0pt]
    \tilde x_h&=[x_h+R]_+-[R]_+ .                                         \qquad (3)
 \end{aligned}
```

Evaluate one copy at the original inputs, giving $`f_1`$, and a second at $`\tilde X`$ with $`z^*`$ and the other coordinates unchanged, giving $`f_2`$. Undo the shear inside each copy. Use a shared $`[R]_+`$. The output is

```math
          \max\{f_1-[H]_+,\ \min(f_2,f_1+H)\}.                              \qquad (4)
```

At **every** real price, $`H\gt0`$ implies $`R\gt B`$ so $`\tilde X=X`$ and $`f_1=f_2`$. The output then passes $`f_2`$ strictly. At $`H\lt0`$ it passes $`f_1`$ strictly. At $`H=0`$ the value is $`f_1`$. This identity does not require the helper signals to have their intended count interpretation away from the tests. The number of physical maxima is at most $`2G+3e+5`$ with affine marker readings. Indeed $B$ takes $`2e-1`$, the raw gates and shared baseline $`e+1`$, the minimum for $H$ two, and the output including $`[H]_+`$ three. Add any marker helpers once.

Let $`\mathcal L`$ consist of exactly the single-bit flips on either bank and all double flips with **one on each bank**. This set has $`r+s+N`$ members. At all of them $`R\ge 2P`$ and $`H=P`$. At $o$ we have $`R=-2P`$ and $`\tilde X=0`$ throughout a neighborhood. At every setting outside $`\mathcal L`$ we have $`H\lt0`$. Thus each active computation agrees with the original on an ambient neighborhood, even at the tied addresses. In particular all crossed scores, slacks and gradients are unchanged.

## Exactly which labels can be assigned?

1. Inside the first copy both backward slots vanish on $`\mathcal L`$. At $o$ the selected slot of every strict label vanishes. Thus all single-pair calibrations inside that copy are zero.
2. All data slopes inside the second copy vanish at $o$ since all its inputs there have zero data derivative. This includes the address compensation, by the shear. Direct raw skips within this copy use the same inputs.
3. The indicators passing the winning copy are strict at all tests. The output comparisons have zero **difference** of adjoints between the two winning continuations, since the same copy is passed either way. The margin has zero reverse signal, including through any tied comparisons computing $B$ or the minimum. On $`\mathcal L`$ both members of each subtracted pair in (3) are active. Their contributions to $R$ cancel by the shared baseline. Elsewhere the second copy is silent. The baseline itself has zero forward slope. These facts allow arbitrary choices at helper ties, including losing branches and open ties.
4. The remaining comparison $`g_h`$ for $`[x_h+R]_+`$ is strictly negative in its gap at $o$. It has $`u_{g_h}=-e_h`$, with $`e_h`$ the data unit. On $`\mathcal L`$ the incoming scalar adjoint on the gated input is the true gradient in the sheared coordinates. Therefore

```math
             v_{g_h}(w)=\mathbf1_{\mathcal L}(w)(M_w-M_o)_{:,h}.            \qquad (5)
```

At the paired flip of $`p,h`$, the anchored change of the entire matrix of these columns equals

```math
      (1-2A^0_{ia})(1-2C^0_{jb})\,e_p e_h^\top .                            \qquad (6)
```

No other label can be assigned there. Hence $`I=\{g_h:h=ab\}`$ is both the eligible set and the union for **every** particular assignment on **any nonempty** set of destinations. The $N$ units in (6) prove $`u(I)=N`$. At a matching of size $l$, the simultaneous reading at each of these gates is perfect on singletons. On subsets of size at least two all three moved corners fall outside $`\mathcal L`$, giving zero. The best success advantage with per-coordinate reversal is exactly $`2^{-l}`$, since a prediction of inclusion is correct precisely on the singleton of that coordinate and otherwise the prediction is absence.

## Covers, cost and quantifiers

Suppose the original backward slots admit covers by $K$ affine lines per slot modulo separate functions of the banks. Off $`\mathcal L`$ the first copy has its original responses. After the same separate subtractions the changed values on $`\mathcal L`$ take at most $`r+s+N`$ additional points per slot. The second copy and its supplied input gates have zero responses off $`\mathcal L`$ and at most that many values on it. The helper and readout argument above covers both slots. Thus $`K+r+s+N+1`$ lines suffice.

For an existential original table, refine each chosen subbox as needed and refine the original incident cells by the finitely many additional hyperplanes. On the active branch the input map is the identity in an ambient neighborhood. Open cells arbitrarily close to the chosen test price survive this refinement with the prescribed original choices. Conversely any new genuine incident section restricts to genuine original words on the branch in use. Thus a guarantee for every original section carries over to every new section. The calibration and rank claims hold independently of the cost of the chosen section.

The resulting statement at balanced sizes is conditional only on nonemptiness of the original class. If some supplied graph family has $`G=O(D\log D)`$ with polynomially many lines, an equivalent family has those same asymptotic budgets and the full dimension (1) at the nominated reference. The converse forgets the extra property. The graph is fixed over the entire table. The reference can be specified before the expansion. This does not say that a single expansion works for every reference at once, or that the transformation preserves exact minimum size.

For a concrete example take the [folded product](https://github.com/amcnamara/research-complexity/blob/045dc46dc0f371c6a6c05674581ddcac9f98a8fc/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips/folds.md) at balanced sizes. Its old eligible aggregate has dimension at most $e$. The new one has dimension $de$ for precisely $e$ eligible labels at the chosen reference. **All** the other labels are still charged. With the indicated implementation the total is $`6de+o(de)`$. The control demonstrates the change of statistic on the original allocation. It supplies no balanced counting-size example for the entire graph.
