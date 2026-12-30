# Two adaptive observations need nearly the full correlation rank

**FACE candidate.** With a fixed fractional deficit in total rank, one joint answer fiber retains a correlation test on $`\Omega(n/\log^3 n)`$ bits, before charging the ordinary suffix. In particular a second observation cannot simply consume the one surviving face selected for the first observation. The first answer below leaves many individually priced blocks available at once.

## Protocol and claim

Use the [supervisor's model](../../reports/2026-12-30-022116-adaptive.md#model-and-statement) at `5dbbe68680efa03ba51008bd35fc20411e34b33c` with two batches, padding by empty reads if needed. Use $`C_n`$ and $`D_n=n(n+1)/2`$ as in [packing.md](packing.md). Inputs are real scores. Allow arbitrary signed real affine combinations, biases, constants, bypass and reuse. Ordinary layers consist of finite nonempty maxima of affine forms of the available signals. Pay $`B=\sum_g\binom{s_g}{2}`$ per layer over physical gates of arities $`s_g`$ with slots counted. No maximum reads another of its own layer.

Each batch reads a finite list of affine forms of the signals. Expand affine wiring on this path, using formal coordinates for the raw scores and one new symbol per earlier maximum, ignoring constants. Charge the incremental row rank modulo previous rows padded by zeros. The first and second charges are $`h_1,h_2`$. Answers can supply arbitrary new constants and control every subsequent choice including stopping. Decisions have no continuity or computational restrictions. Only the answers may steer the protocol. All executions terminate. Charge ordinary layers by $`\ell(B)=\lceil\log_2(B+1)\rceil`$. Bound their sums before, between and after the two reads by integers $`L_0,L_1,L_2`$ respectively, on every path.

Assume combined rank at most $`D_n-\Delta`$ on every path. Use integers

```math
N=n-L_0,\qquad r=2^a,\quad a\ge1,\qquad
s=t-L_1\ge3,\qquad m\gt L_2\ge0 .
```

Use the [packing parameters](packing.md)

```math
M(z)=256z\lceil\log_2(8z)\rceil,\quad
J=\lceil D_N/D_t\rceil,\quad u=6ar+J,\quad N-u\ge r,\quad
A=N(u+1)+\left\lceil(1+64M(t))N^2/r\right\rceil .
```

A sufficient deficit is

```math
\Delta\ \ge\ D_n-D_N+A
 +J\big(D_t-D_s+2s+16(s-1)M(m)\big).                         \qquad (1)
```

Then there is an affine substitution from a neighborhood of zero in the $`D_{m-L_2}`$ price variables on which **both answers and the entire protocol path are fixed**, every ordinary maximum has an affine value and the true target equals

```math
 h_{C_{m-L_2}}(v)+\text{an affine function of }v.
```

In fact one can prescribe any finite real box about zero in the terminal variables. The restriction comes from whole exposed faces and linear images. The claim concerns a family of scores in one fiber, without asserting that a fiber in score space itself is a face of a polytope.

Consequently no final affine combination can equal $`h_{C_n}`$ everywhere. Even with a final positive envelope as in the supervisor's protocol, exact equality requires $`b\ge(3/2)^{m-L_2}`$ inequalities on some path. These statements apply to a jointly computed scalar difference, with no individual accuracy assumptions. The proof also gives the unit-error variant below.

## Deficit scale

Set $`x=\Delta/n^2`$, where $`0\lt x\le1`$, and put $`l=\log_2(2n)`$. For $`x^5n/l^4\to\infty`$ one may take

```math
 r=\Theta(x n/l),\qquad t=\Theta(x^2 n/l^2),\qquad
 m=\Theta(x^3 n/l^3)
```

when $`L_0=o(xn)`$, $`L_1=o(x^3 n/l^2)`$ and $`L_2=o(x^3 n/l^3)`$. First choose a small constant for $r$ rounded down to a power of two so $`6Nar`$ costs at most $`\Delta/8`$. Next choose a small constant for $t$ so $`64M(t)N^2/r\le\Delta/8`$. Now $`J=O(l^4/x^4)`$ and $`NJ=o(\Delta)`$. The other terms of $A$ cost $`o(\Delta)`$, since $`xr\to\infty`$, and $`N-u\ge r`$ eventually. Also $`D_n-D_N\le nL_0`$ and $`J(D_t-D_s+2s)\le Jt(L_1+2)=o(\Delta)`$. Finally choose the small constant for $m$ so $`16J(s-1)M(m)\le\Delta/8`$. Rounding $`t,m`$ down does not affect these orders. The displayed growth assumption also gives $`m/\log n\to\infty`$.

In particular take $`\Delta=\varepsilon D_n`$ for any fixed $`0\lt\varepsilon\lt1`$. Polynomial total comparison cost and $`o(n/\log^4 n)`$ ordinary layers suffice for the three allowances. A polynomial-size positive envelope is then impossible. Thus the worst path needs $`D_n-o(n^2)`$ total rank. This improves the leading fraction for two reads over the [adaptive bound](../../reports/2026-12-30-022116-adaptive.md), with a stronger shallowness condition. For one fixed read compare [the earlier near-full bound](../../reports/2026-12-30-022143-shared-inputs.md) at `1b3d79b998f6f41173a0327b469373a70cd88c23`.

## Ordinary layers preserve a maximum of blocks

At an intermediate step the target, up to one common affine term, is
$`\max_{i\le j} h_{C_b}(v_i)`$ on independent blocks. All signals prepared so far are affine there. Initially $`j=1`$. For a layer with $`B\gt0`$ and $`b\gt\ell(B)`$ keep $`b-\ell(B)`$ bits in each block with principal selector $`\pi`$. We detail why **all** blocks survive the [register operation](../vary-selector/oracles.md#what-a-surviving-difference-must-satisfy) at `5fa90d8781604d1cb9def8634c617d121f171b10`.

For each block take $`a_i=(w_i,-1,-2,\ldots,-2^{\ell(B)-1})`$ with nonnegative integer weights and sum at most $B$ on the retained part. Interpret a vector of singles and pairs as a symmetric matrix $Z$ with singles on the diagonal. Use prices

```math
 u_i(Z)=-(B+1)a_i^\top Za_i+c_i^\top Za_i
```

where the $`c_i`$ are nonnegative integral and have sum at most $B$ per block. On binary generators the discrepancy is integral, the negative square dominates at every nonzero discrepancy and every retained word has a zero-discrepancy completion. Every block has the **same zero optimum** with unit gap outside its maximizing face.

Write one slot difference as $`\beta+\sum_i v_i(Z_i)`$. If every $`\pi Z_i`$ vanishes, the comparison is constant after substituting $`v_i=\lambda u_i+\pi^*z_i`$. Otherwise choose one visible block and a retained component of $`Z_i a_i`$ containing a coefficient of largest absolute size among all retained entries of all the $`Z_i`$. These are nonzero affine polynomials in the concatenated weights. Choose all $`w_i`$ together on the integer simplex of total sum at most $B$ avoiding all their zeros. Now at fixed positive $`\lambda`$, the expressions $`\beta/\lambda+\sum_i u_i(Z_i)`$ for these comparisons are nonconstant affine polynomials in the concatenated $`c_i`$. Avoid all their zeros on the same size simplex.

Here we use the [simplex avoidance fact](../vary-selector/oracles.md#one-algebraic-fact) on the product of at most $B$ affine polynomials. The avoidance margin after dividing each polynomial by its largest absolute coefficient is bounded below by a positive number depending only on dimensions and $B$. Indeed the maximum over this finite simplex of the minimum absolute value of the normalized factors is continuous and positive on a compact set. Use the minimum of the two margins, say $`\eta`$. The second avoidance therefore gives at least $`\eta^2`$ times the largest retained magnitude. Choose $`\lambda`$ **before** the second avoidance with $`\lambda\eta^2\gt jD_b R`$ for desired output radius $`R\gt0`$, increasing it beyond $`2D_bR`$ to protect each target face. All visible comparisons are strict throughout that box and all other comparisons are constant. Each gate can use one winning slot, even in a persistent tie. No outgoing wire needs a new copy.

This simultaneous step loses just $`\ell(B)`$ bits per block. Layers of zero cost are affine. Pad any unused allowance by fixing extra bits to zero with negative singleton prices and retaining all other coordinates. The optimal offsets are again zero. Thus up to the first read the remaining order can be taken exactly $N$.

## First answer

In the current affine chart take $K$ to be the common kernel of the first observation slopes. Its dimension $c$ is at least $`D_N-h_1`$. The rank bound and (1) imply $`c\gt A`$. Apply [packing.md](packing.md). With $`j\le J`$ blocks we have

```math
jD_t\ge c-A\ge D_N-h_1-A .
```

For exposing score $`u_F`$ substitute $`\lambda u_F+I(v)`$, with $I$ from that lemma. All first answers are fixed, including those involving earlier maxima, because the variation lies in $K$. For a sufficiently large multiplier the support equals a constant plus $`\max_{i\le j}h_{C_t}(v_i)`$ on any prescribed bounded box. Indeed the finite list of excluded generators has positive gap and the perturbation is bounded. No individual block is selected at this point. The entire intermediate graph is now chosen. Use the preceding simultaneous ordinary-layer argument and padding to reach $j$ independent blocks of order $s$.

## Second answer

At this point the second observation rows are determined. Earlier readings have zero slope, so substituting all the affine signals maps the formal second rows to slopes of rank at most $`h_2`$. This handles skipped layers and reuse. Let $`K'`$ be their joint kernel in the $`jD_s`$ new prices. It has dimension at least

```math
 jD_s-h_2\ \ge\ \Delta-(D_n-D_N)-A-J(D_t-D_s)
 \ \ge\ J\big(2s+16(s-1)M(m)\big).
```

The dimensions of the coordinate projections of $`K'`$ sum to at least its dimension. Thus some block has projected dimension at least $`2s+16(s-1)M(m)`$. This is a **projection**. Requiring variations supported only on this block could give zero in every block.

Within this projected space set all singles and all pairs incident to the first bit to zero, losing at most $`2s-1`$ dimensions. On the remaining $`s-1`$ labels the coordinate evaluations of the edge scores have rank at least $`16(s-1)M(m)`$. Apply the [independent sums lemma](packing.md#independent-sums-including-those-inside-one-group). It gives $m$ groups whose singleton and pair readings are onto. Realize arbitrary such scores by a linear map into $`K'`$, lifting variations on the chosen block and allowing **whatever simultaneous variations are required elsewhere**.

Choose a center in the chosen block giving price one to its first bit, minus the sum of within-group squared disagreements along paths, minus singleton penalties for every unused bit except the first. Take zero center in the other blocks. The chosen block has optimum one, with first bit on and independent group bits free, and a gap of at least one to every other block or excluded word. This center is chosen **before answering the second batch**, using only the rows already determined. Substitute a large multiple of the center plus the lifted variation. Every second answer is constant on this chart. All other block variations are bounded on the desired box and are dominated by the gap. This leaves exactly $`h_{C_m}`$ plus an affine function. The remaining layers leave order $`m-L_2`$ as claimed.

## Order of the radii and the final readout

For exact equality local charts already suffice. The full box assertion also requires that an early answer cannot force arbitrarily large later coefficients that defeat the chosen input radius. The ordinary-layer margins and first right inverses are uniform as proved above. For the second step consider every choice of block and groups. Each gives a fixed linear map $H$ on **all** the block scores by evaluating on the chosen assignments with first bit one, taking the coefficients of the resulting quadratic in group bits and dropping the constant. At least one $H$ is onto on $`K'`$ by the dimension proof. Compactness of the fixed-rank projector spaces as in [packing.md](packing.md#one-exposed-face-with-all-the-groupings) gives a uniformly bounded right inverse into $`K'`$ for a suitable choice. This selection need not impose zero singles or incident prices on the actual inverse. They were used only to prove surjectivity. Any constant dropped contributes an affine term, and the same unit gap works at the chosen center.

All dimensions, layer counts of positive cost and comparison budgets under the hypotheses have finite ranges at fixed $`n,L_0,L_1,L_2`$. Centers are from finite lists. Work backward from the desired terminal radius, bounding the required previous radius uniformly over these choices at each step. Zero-cost layers need no change. Thus the argument uses actual answers throughout on one real box, without a continuity assumption on adaptive decisions.

Without an envelope the terminal output is affine. Prices zero and opposite singleton prices of magnitude six contradict even unit absolute error by the midpoint identity. With a positive envelope, after substitution and removal of the affine offset we have an attained maximum of affine functions of the terminal prices, with slopes and intercepts affine in a variable over one polyhedron with $b$ inequalities and free equations. At exact equality the face maximizing the intercept projects by slopes onto $`C_{m-L_2}`$. Every such slope belongs to it by testing small prices of both signs. At a price interior to any vertex cone, an optimum touches the corresponding linear function from below throughout a neighborhood, hence has that vertex as slope and zero intercept. Apply [Kaibel and Weltge, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3), with the [free-equation convention](../check-depth/review.md#terminal-lift-and-exact-count). At unit error the [supervisor's terminal probes](../../reports/2026-12-29-192116-depth.md#from-integer-values-to-positive-rectangles) at `720ed8d2bb853df6ec8e6e18545bbf2205740073` instead give $`b+2\ge(3/2)^{m-L_2}`$. Only the terminal probes must be integers. The input charts need real scores, with no general polynomial height bound.
