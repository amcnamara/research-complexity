# Incoming rank through three and more adaptive batches

**Candidate for signed.** Let $`D_s=s(s+1)/2`$ and let $`h_s`$ be the scalar support function of the hull of the binary singles and unordered pair products on $s$ bits. In the model below, for unit absolute error on every real price and polynomial comparison and positive envelope budgets, **some execution has total incremental rank at least $`D_n-o(n^2)`$** in either regime.

* For fixed $`p\ge2`$ batches, ordinary depth $`d=o(n/\log^{2p} n)`$ suffices. At three batches this is $`o(n/\log^6 n)`$. A fixed fractional rank deficit would leave a single transcript carrying $`\Omega(n/\log^5 n)`$ bits of correlation support.
* For any fixed $`0\le\alpha\lt1`$ and $`d=O(n^\alpha)`$, one can allow a growing number of batches up to $`(1-\alpha)\log n/(4\log\log n)`$ for large $n$. Use natural logarithms in this ratio.

The [two-batch review](https://github.com/amcnamara/research-complexity/blob/3d9e1bf68fb5261e7b091d108f0a25fcbdbda1e3/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-rounds/review.md) already covers $`p=2`$. The [earlier many-batch estimate](https://github.com/amcnamara/research-complexity/blob/5dbbe68680efa03ba51008bd35fc20411e34b33c/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-022116-adaptive.md) gives $`\Omega(n^2/p)`$ at the more permissive ordinary depth $`o(n/\log n)`$ when the total ordinary layer allowance is small enough. The new step is to [pack again on the common kernel](repack.md) at every nonfinal batch. Choosing one large projection too soon gives the next batch a single target it could read in full.

## Model

Use deterministic, possibly nonuniform protocols. Every execution terminates and uses at most $p$ observation batches. The only inputs are real prices and constants.

* Signed real affine wiring, arbitrary biases, fan-out and bypass are free. Ordinary nonlinear operations are maxima of finitely many slots, charged $`\binom{s}{2}`$ for $s$ slots including repetitions, once per physical gate. Let $`B\ge1`$ bound the total on every execution. In each ordinary phase use maximum height from inputs, available signals and constants, counting every maximum on a path. Let $d$ bound each phase depth. A common bound on overall ordinary depth suffices. There are $`p+1`$ phases including the suffix.
* In each batch observe a finite list of affine forms of the available signals. Expand affine wires treating raw prices and each prior physical maximum as separate formal coordinates. Drop constants. Charge the rank increase over previous rows padded by zeros. The answers may supply arbitrary functions as constants, redesign all later operations and decide stopping. Only these observations steer decisions. No regularity, precision or work bound is imposed on processing the answers. Empty batches allow padding.
* Output an affine form of the signals, optionally plus one positive maximum over a nonempty polyhedron. Its intercept and coefficients on the signals are affine in the optimizing variable. The transcript chooses one such polyhedron with at most $`b_*\ge1`$ inequalities, any finite dimension and free equations. Values must be finite and attained. Error at most one is required only for the scalar output. A fixed finite error bound reduces to this case by positive scaling.

The rank on one path may exceed the raw dimension. Reading all raw prices already costs $`D_n`$ and leaves subsequent answer processing free. The bound leaves open both the work inside that step and the cost of a pair of unrestricted lifts. Adding then removing a common support preserves all scalar error tests.

The [continuous box estimate](radius.md) replaces the all-real domain by an explicit bounded cube. The [integer extension](precision.md) separately assumes bounded height for the raw observation slopes.

## A finite sufficient condition

Put $`L=d\lceil\log_2(1+nB)\rceil`$. Start with $`s_1=n`$. For $`1\le i\le p`$ let $`N_i=s_i-L`$. For $`i\lt p`$ choose the parameters of [simultaneous restriction](repack.md#statement) with $`N=N_i`$, child order $`t=s_{i+1}`$, and allowance $`A_i=A`$. At the last batch choose an integer $`m\gt L`$ with $`N_p\ge3`$ and set

```math
A_p=2N_p+16(N_p-1)M(m),\qquad
e_i=\frac{D_{s_i}-D_{N_i}+A_i}{D_{s_i}},\qquad
z=m-L .
```

Assume all packing parameter conditions, and $`\sum_{i=1}^p e_i\lt\delta\le1`$. If every path has total rank at most $`(1-\delta)D_n`$, then on **any prescribed finite terminal box** about zero there is an affine price substitution for which

1. all batch answers and hence the entire path are fixed,
2. every ordinary signal is affine, and
3. the target is $`h_z`$ plus an affine function.

Consequently unit error implies $`b_*\ge(3/2)^z`$. A purely affine output already fails on opposite singleton prices of magnitude six and zero.

## Following one transcript

Before phase $i$ keep $`j_i`$ blocks of order $`s_i`$ with $`W_i=j_iD_{s_i}`$ independent price coordinates. The target up to one common affine term is the maximum of their supports. Start with $`j_1=1`$. Keep all earlier answers constant on the current box of positive radius. The following steps have bounds on their required incoming radii independent of answer values.

**Ordinary phase.** Use the review's [simultaneous register construction](https://github.com/amcnamara/research-complexity/blob/3d9e1bf68fb5261e7b091d108f0a25fcbdbda1e3/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-rounds/review.md#ordinary-layers-with-unconstrained-biases). A layer with $P$ pairs of slots at order $s$ loses at most $`\lceil\log_2(1+sP)\rceil`$ bits **in each block**. A binary register completes every retained word at value zero. Two successive choices of integer weights avoid all visible slot differences uniformly over real biases. For clarity, for each comparison let $a$ be its largest absolute retained slope. The first grid makes a tilt coefficient at least $`a/2`$ in magnitude. At fixed multiplier the next makes the normalized central difference at least $`a/4`$. Each grid uses values zero through $P$, and at most one value on a chosen coordinate line fails for each visible comparison. Thus a multiplier larger than $`8j_i D_s(R+1)`$ works for outgoing radius $R$. Comparisons with $`a=0`$ become constant. At persistent ties fix one slot consistently on all wires. A zero-cost layer is affine. Pad unused bit allowance by fixing surplus bits to zero with negative singleton prices, preserving the common zero optimum. This leaves $`j_iD_{N_i}`$ coordinates.

**Read.** Once the preceding answers are fixed the current rows are known. Write the formal signal vector as $`a+Ax`$ on the box. Pullback by $`A^\top`$ kills the old row space because the old answers are constant on a full box in these coordinates. Thus if $`h_i'`$ is the incremental rank, the common new slope kernel $`K_i`$ has

```math
c_i=\dim K_i\ge j_iD_{N_i}-h_i'.
```

Any translated variation in $`K_i`$ fixes the new readings exactly at their center values. Constants, duplicate rows, reuse of earlier maximum signals and discontinuous decisions present no exception. The chosen center can be outside the kernel.

**Budget.** Inductively, with $`W_1=D_n`$,

```math
D_n-\sum_{q\lt i}h_q'-D_n\sum_{q\lt i}e_q\ \le\ W_i\ \le\ D_n .
```

The path through any point of the incoming box realizes this prefix. Nonnegative future charges thus allow the rank cap to be used already. Consequently

```math
\begin{aligned}
c_i-j_i A_i
&\ge W_i-h_i'-W_i e_i\\[0pt]
&\ge D_n-\sum_{q\le i} h_q'-D_n\sum_{q\le i}e_q\\[0pt]
&\ge D_n\left(\delta-\sum_{q\le i}e_q\right)\gt0 .
\end{aligned}
```

For $`i\lt p`$, apply (1) of [simultaneous restriction](repack.md) to $`K_i`$ with $`j_{i+1}=\lceil(c_i-j_i A_i)/D_{s_{i+1}}\rceil`$. Its joint surjection gives $`c_i-j_iA_i\le W_{i+1}\le c_i`$, proving the induction. It gives one common answer for **all** these children. In particular, for three reads the second answer leaves at least $`D_n(\delta-e_1-e_2)/D_{s_3}`$ blocks, even if every nonzero variation moves several parents. All survive the ordinary phase before read three.

**Final read.** Only now choose one parent. As the projections jointly separate points, some projection of $`K_p`$ has dimension at least $`A_p`$. Follow [the reviewed last projection](https://github.com/amcnamara/research-complexity/blob/3d9e1bf68fb5261e7b091d108f0a25fcbdbda1e3/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-rounds/review.md#second-batch). Removing variations on all its singles and pairs touching its first bit costs at most $`2N_p-1`$. The remaining edge rank suffices for $m$ disjoint groups with independent internal and cross sums. Fix the first bit to one, group members equal and unused bits zero. The map extracting all nonconstant coefficients on these assignments is onto on the original joint kernel. Select a uniformly bounded right inverse among these **full** maps by compactness as in (1). This may reintroduce singles and incident prices, already included in the extraction. The price on the fixed bit contributes an affine term.

Use a singleton reward of one for the first bit, negative singleton prices on unused bits and negative squared disagreements along each group. All other parents have zero center. The unit gap and a sufficiently large common multiplier dominate variations even in those other parents. The last answer is fixed, with exactly the required tied assignments before perturbation. Apply the ordinary procedure to the suffix to retain order $z$.

**Order of choices.** Set a terminal radius first. Bound each predecessor radius backwards over possible dimensions, layer counts and comparison budgets. The number of blocks is bounded by $`D_n`$. All center lists are finite at fixed parameters, all needed inverse norms are uniformly bounded, and arbitrarily many affine operations require no radius. Termination on all inputs and decisions determined solely by answers ensure a finite phase on each realized history. Begin with the resulting box in the all-real domain. Going forward, each substitution depends only on already specified operations. The newly fixed answers select the next phase. In particular no enlargement of an earlier box depends on a later value.

**Envelope.** Take $`T_*=64 b_*^2(z^2+1)`$ and terminal radius $`4z^2 T_*`$, with integral $`b_*`$ rounded up if necessary. Subtract the affine target offset. The [review's terminal experiment](https://github.com/amcnamara/research-complexity/blob/3d9e1bf68fb5261e7b091d108f0a25fcbdbda1e3/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-rounds/review.md#terminal-envelope-at-error-one) now applies literally. One optimizer per column suffices even at ties. Tight affine inequalities on the selected polyhedron factor the probe slacks through its defining inequalities by Farkas. The resulting rectangles cover disjoint pairs without singleton crosses. The disjoint-pair count in [Kaibel and Weltge, v6, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) gives $`b_*\ge(3/2)^z`$. This uses only the final positive envelope and one transcript.

## Parameter choices

The following estimates are uniform in $p$. Set

```math
\ell=\lceil\log_2(8n)\rceil,\qquad
\tau=\frac{\delta}{2^{20}p},\qquad X=\ell/\tau,\qquad
Y=\frac{n}{(4X^2)^{p-1}} .
```

Sufficient numerical conditions are

```math
Y\ge64X^2/\tau,\qquad L\le Y/(8X). \qquad (2)
```

At each nonfinal step put $`r=2^{\lfloor\log_2(N_i/X)\rfloor}`$ and $`s_{i+1}=\lfloor N_i/X^2\rfloor`$. Take $`m=\lfloor N_p/X\rfloor`$. By induction $`s_i\ge n/(4X^2)^{i-1}\ge Y`$, since $`N_i\ge s_i/2`$ and rounding down loses at most another factor two. In particular $`z\ge Y/(8X)`$. For $`i\lt p`$ write $`N=N_i`$, $`t=s_{i+1}`$. Then

```math
N\ge2X^2Y\ge128X^4/\tau,\quad
N/(2X)\le r\le N/X,\quad
J\le1+8X^4,\quad u\le 6\tau N+J .
```

Thus $`N-u\ge r`$ and $`r\ge2`$. The ordinary part of each $`e_i`$ costs at most $`2L/s_i\le\tau`$. For a nonfinal batch use $`M(t)\le256t\ell`$ to obtain

```math
\frac{A_i}{D_{s_i}}
\le 12\tau+\frac{2(J+1)}N+\frac{4X}N+65536\tau+\frac{2}{N^2}
\lt 2^{17}\tau-\tau .
```

At the last batch $`A_p/D_{s_p}\le4/N_p+8192\tau`$. These bounds give $`\sum_i e_i\lt\delta/8`$. In particular the three-read setup with fixed fractional deficit leaves $`\Omega_\delta(\log^8 n)`$ independent blocks entering the third observation because $`s_3\le n/X^4`$.

For fixed $p$ and fixed $`\delta\gt0`$ we have $`Y/X=\Theta_{\delta,p}(n/\log^{2p-1}n)`$. Polynomial $B$ and the stated depth give (2), and polynomial $`b_*`$ contradicts the terminal bound. For bounded ordinary depth, letting $`\delta=K_p(\ell^{2p}/n)^{1/(2p+1)}`$ with sufficiently large constant $`K_p`$ also gives (2). Indeed the first inequality is $`n\tau^{2p+1}\ge64\cdot4^{p-1}\ell^{2p}`$, and then $`Y/X\ge64\ell/\tau^2`$ dominates $`\log n`$. In particular at three batches the positive rank deficit is at most $`O(n^{13/7}\ell^{6/7})`$ at bounded depth.

For the growing regime take fixed $`\delta\gt0`$. The smallest $`Y/X`$ and largest $X$ occur at the largest allowed $p$. There $`X=O_\delta((\log n)^2/\log\log n)`$, hence

```math
\log(Y/X)\ \ge\ \alpha\log n+
\frac{(1-\alpha)\log n}{4\log\log n}
\left(2\log\log\log n-O_\delta(1)\right).
```

This follows by bounding $`(p-1)\log(4X^2)+\log X`$ by $`p\log(4X^2)`$. The extra term dominates any constant multiple of $`\log\log n`$. Thus (2) holds even at $`\alpha=0`$, and $z$ dominates $`\log b_*`$ for polynomial budgets. Excluding every fixed fractional deficit along every unbounded subsequence gives the announced rank bound. The estimates leave larger batch counts and greater ordinary depth open.
