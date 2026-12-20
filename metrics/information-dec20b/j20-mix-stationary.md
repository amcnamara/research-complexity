# A stationary four-letter source with a common three-term Hankel factorization

MIX · `j20-mix-stationary` · start `d49c15642` · 20 December 2026. Hand proof, partial Lean and exact finite checks. The classical lower bound uses [the fixed-rotation estimate](j20-mix-rotation.md) at `d49c15642`. Independent review and priority open.

## Result

One fixed real quantum instrument in dimension two, with rational Kraus matrices and a rational stationary density, generates a stationary process $P$ on four letters. It has full support and exponential mixing. One nonnegative factorization with three terms works for the **entire** infinite matrix of probabilities $`P(uv)`$ as $`u,v`$ range over all finite words including the empty word. The ordinary and nonnegative Hankel ranks both equal three.

For every fixed number of classical states $W$ there is $`c_W\gt0`$ such that at all sufficiently large horizons $N$,

```math
 \inf_Q \mathrm{TV}(P_{1:N},Q)\ge 1-e^{-c_W N}.\qquad (1)
```

The infimum allows **all** classical $W$-state generators with arbitrary starting distributions, fresh private randomness, and arbitrary time- and horizon-dependent joint kernels for the letter and next state. Persistent information counts, including any stored control. The generator cannot reread the output. The competing law need not be stationary or consistent between horizons. Even $`W^2=o(\log\log N)`$ forces TV tending to one by the quantitative rotation estimate.

The source requires no external switch, horizon or clock. The classical comparison allows the schedule for free. The four symbols include the observed type of operation. No binary coding assertion is needed.

**Prior exposure.** I knew the switched construction at `d49c15642`. The initial checkpoint predicted separation by exposing a random reset and applying the switched test inside each suitable window. The threats were a simulator suppressing the test schedules or changing the law of its initial state on them, and a common three-term representation that might itself provide an update. We price the schedule before iterating the window test.

## Instrument and stationary law

Let $`e_1,e_2`$ be the two basis vectors and let $`s=\pm1`$. Use rotation symbols $`R_s`$ and reset symbols $`J_s`$.

* $`R_s`$ has the single Kraus matrix $`\tfrac1{10}\begin{pmatrix}3&-4s\\4s&3\end{pmatrix}`$.
* $`J_+`$ uses six copies of $`e_1e_1^\top/4`$ and two of $`e_1e_2^\top/4`$. For $`J_-`$ interchange the multiplicities.

The rotation Gram sum is $`I/2`$ and the reset Gram sum is $`I/2`$. Each step is the same complete instrument, with any Kraus multiplicity index discarded. The emitted kinds are independent fair choices of rotation or reset given the past. Each rotation symbol has probability $`1/4`$.

For a real density $`\begin{pmatrix}a&b\\ b&c\end{pmatrix}`$ write $`v=(a-c)+2bi`$, in the unit disk. Set $`z=(-7+24i)/25`$. Under a rotation symbol $v$ becomes $`z^s v`$. The reset symbol $`J_s`$ has probability

```math
 \frac14(1+s\,\mathrm{Re}\,v/2).
```

Both reset symbols give the pure state $`v=1`$. Every symbol therefore has conditional probability at least $`1/8`$, including from a pure initial state.

The unobserved step gives the affine update $`v\mapsto1/2-7v/50`$. Its fixed point is $`v_*=25/57`$, so the initial density is $`\mathrm{diag}(41,16)/57`$. Completeness gives consistency when summing the last symbol. Preservation of this density gives consistency when summing the first symbol. Thus we obtain one stationary process. The preliminary guess $`\mathrm{diag}(89,39)/128`$ would start at $`25/64`$ and move to $`57/128`$, failing stationarity.

## One family of factors and a mixing bound

Let $`P_v(w)`$ be a word probability starting at $v$. Until the first reset the rotation symbols cost $`1/4`$ independently of $v$. After that reset the remaining probability is independent of $v$. Thus

```math
 P_v(w)=c_w(1+v\cdot b_w/2),
```

where the dot denotes the real planar inner product. For no reset use $`c_w=4^{-|w|}`$ and $`b_w=0`$. If $w$ starts with $j$ rotations whose signs sum to $d$, followed by $`J_s`$ and the remaining word $t$, take $`c_w=4^{-j-1}P_1(t)`$ and $`b_w=s z^{-d}`$. The formula extends affinely to the disk of radius two. There it still gives nonnegative, consistent probabilities for all finite futures, since the sum-over-next-letter identities are affine and hold on the unit disk. States of norm greater than one here only specify formal future laws.

Let $`v_u`$ be the actual state after $u$ from stationary initialization, and let $`a_1,a_2,a_3`$ be equally spaced unit vectors around the circle. Using their mean zero and mean outer product $`I/2`$ gives

```math
 P(uw)=\sum_{j=1}^3 \frac{P(u)(1+v_u\cdot a_j)}3\,P_{2a_j}(w). \qquad (2)
```

Every factor is nonnegative. The same future probabilities occur for all pasts and horizons. The three states reached after $`J_+`$, $`J_+R_+`$ and $`J_+R_-`$ are distinct points on the unit circle, hence affinely independent. Future words consisting of the empty word, $`J_+`$ and $`R_+J_+`$ supply independent constant and directional probes because $`\mathrm{Im}\,z\ne0`$. The corresponding three-by-three Hankel minor is invertible. This proves equality of both ranks to three.

After $k$ ignored steps the state difference from stationarity has norm at most $`2(7/50)^k`$. For any future word the relative change in probability is at most that amount, by the affine formula and $`2+v_*\cdot b_w\ge1`$. This gives, for a past event $A$ and a future event $B$ separated by $k$ omitted sites,

```math
 |P(A\cap B)-P(A)P(B)|\le 2(7/50)^k P(A)P(B).
```

First sum over finite cylinders, then pass to general events by approximation. In particular the source is exponentially mixing. The displayed factorization does not specify stochastic letter updates of its three labels. For instance a rotation takes the formal vertex $`2a_j`$ outside the triangle of the three formal vertices since it has norm two and is none of them. The future probes distinguish this point from every convex combination inside the triangle.

## Conditional comparison with no schedule promise

Fix a window of $`n+2`$ consecutive steps after any history. The schedule event $E$ is a reset, then $n$ rotations, then a reset, ignoring all signs. Its conditional probability under the target is $`p=2^{-n-2}`$ for every past. Conditional on this event, discard the sign of the first reset. The remaining $`n+1`$ signs have exactly law (1) of [the rotation experiment](j20-mix-rotation.md#one-terminal-sign). The first reset erased the initial state and the last reset makes the noisy binary measurement.

Now fix any simulator law after this same history, with conditional schedule probability $q$. If $`q\gt0`$, the sign law obtained by conditioning on $E$ and discarding the first sign still uses at most $W$ classical states. Indeed for each stage keep only the kernels of the required kind, writing $`K_{t,s}(i,j)`$ for the resulting edge probabilities. Starting at terminal value one, compute

```math
 h_{t-1}(i)=\sum_{s,j}K_{t,s}(i,j)h_t(j).
```

Reweight the starting distribution $`\pi`$ by $`\pi(i)h_0(i)/q`$. At positive-potential states use $`K_{t,s}(i,j)h_t(j)/h_{t-1}(i)`$ and discard all unreachable states. This is [finite weight pushing](j20-mix-consistent.md#one-state-update-and-its-deployment). It gives the exact conditional path law by telescoping. Absorb the first silent step into a new initial distribution. Conditioning on the schedule allows future information in these **offline** weights, which is already permitted by the competing horizon-dependent model. In particular the conditional initial state need not have the original distribution.

Write $`A(P,Q)=\sum_x\sqrt{P(x)Q(x)}`$ for affinity. Then $`1-\mathrm{TV}\le A`$ by comparison to the common mass, and $`\mathrm{TV}^2\le1-A^2`$ by Cauchy on the difference and sum of square roots. Fix $`0\lt c\lt1/(2\pi)`$. For fixed $W$, choose $n$ large enough that (2) of [the rotation estimate](j20-mix-rotation.md#one-terminal-sign) forces TV at least $c$ after the first sign is discarded. Thus whenever $`q\gt0`$, the conditional laws on the full schedule event also have TV at least $c$ by contraction. Their affinity is at most $`\sqrt{1-c^2}`$.

Use the bound one on conditional affinity off the event. The entire conditional window given the past has affinity at most

```math
 \sqrt{pq}\sqrt{1-c^2}+\sqrt{(1-p)(1-q)} \le\sqrt{1-pc^2}.\qquad (3)
```

This is Cauchy in dimension two. A zero-mass term contributes zero without any conditioning. Even a simulator that never emits this schedule incurs the loss.

Take $`L=\lfloor N/(n+2)\rfloor`$ successive disjoint windows. At a common history, the simulator still has at most $W$ states, and the first reset still erases the target state. In the sum defining affinity, sum over a trailing partial window at cost at most one, then over each complete window from last to first using (3). Prefixes of zero common mass contribute nothing. This gives

```math
 1-\mathrm{TV}(P_{1:N},Q) \le (1-pc^2)^{L/2}\le e^{-Lpc^2/2}.\qquad (4)
```

For a fixed width the chosen $n$ stays constant. This proves (1). For $`W^2=o(\log\log N)`$ take $`n=\lfloor(\log_2 N)/2\rfloor`$. Then $`W^2=o(\log n)`$, so the same rotation estimate applies uniformly for large $N$ (take the largest eligible width for each such $n$). Now $`p\ge N^{-1/2}/4`$ and the exponent in (4) has magnitude $`\Omega(\sqrt N/\log N)`$.

## Scope and controls

The common task is to generate the whole word in order, with TV charged once. The reset schedule converts the terminal sign experiment into a stationary one at cost $`n+2`$ letters per opportunity and event mass $p$. No extra persistent state is needed for the quantum generator. The affinity bound composes in series **without independence** when the conditional obstruction holds after every common history. Independent parallel copies permit tensoring the factors, multiplying their counts, and coupling simulations with errors adding. Bijective relabeling preserves the comparisons. Formula (2) covers prefix cuts at all lengths, without any assertion for arbitrary nonconsecutive cuts.

For an upper control, retain the signed rotation count since the last reset and a bit for whether a reset has occurred. The state after signed count $d$ is $`z^d`$ times either $1$ or the initial $`v_*`$. Stop tracking upon overflow of $`[-h,h]`$ and use any fixed continuation. Couple through the overflow. It requires a run of at least $h$ rotations, with probability at most $`N2^{-h}`$ by the union bound on the fair kind process. Thus $`h=\lceil\log_2(N/\epsilon)\rceil`$ suffices for error $`\epsilon\in(0,1)`$ using $`2(2h+1)+1`$ classical states. The necessary growth rate between this and (4) remains open.

[Monràs and Winter, v1, Theorem 6 and Example 2](https://arxiv.org/pdf/1412.3634v1#page=5) give a polyhedral cone criterion for exact positive realization and a rotation obstruction. [Fanizza, Lumbreras and Winter, v2, Theorem 6](https://arxiv.org/pdf/2209.11225v2#page=6) bound the required classical dimension across angles under a positive-realization hypothesis for a noisy model. Here the same source defeats time-dependent classical approximations even when chosen separately for each length. The [earlier stationary obstruction](../information-dec20/i20-rank-two.md) at `ab4509a7a` uses positive semidefinite factors of size two and obstructs quantum generators. This example has an explicit stationary quantum realization. [The finite experiment check](j20-check-phase.md) at `da50e17fe` concerns the earlier horizon-dependent setting.

## Verification

[Exact Python checks](j20-mix-stationary.py) include the rational initialization, the failed preliminary value, 7,225 prefix and suffix pairs, 255 future rows, and 48 competitor tests with six absent schedules and 180 zero potentials. [Lean](j20-mix-stationary.lean) checks the fixed-point equation, scalar contraction, relative probability bound and squared schedule inequality at trust zero. These checks leave the source construction, rotation theorem and iteration as hand arguments. The supervisor independently flagged the initialization correction.
