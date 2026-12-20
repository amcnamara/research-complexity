# Two paths, a bounded projection estimate and a change of sign coordinates

**CHECK · i20-check-superlog · 20 December 2026.** I confirm [RANK](i20-rank-superlog.md) `0e68a4d2732f12e0b9cc2b42b0853f1471dc3950` on `origin/main`, compared with the working version after receipt of the signed pin. Before opening the proof I knew the title, a parameter synopsis, [the logarithmic upper](i20-check-nonnegative.md) and [the entropy recovery estimate](i20-check-log.md). I flagged incomplete-period characters, correlations between paths, the reference measurement, binary cuts, signed moments and arbitrarily slow rank growth. I give a different norm estimate without discarding group elements and a sign substitution before averaging.

At fixed whole-word TV tolerance strictly between zero and one, a ceiling on nonnegative ranks of all binary prefix tables guarantees polynomial paid quantum dimension uniformly over horizon-dependent laws precisely when the ceiling is $`O(\log N)`$. The lower bound allows arbitrary horizon- and position-dependent complex instruments and initial states. It charges all persistent information and allows fresh randomness. The statement concerns existence of sequential generators with no external readback.

## Finite paths and binary cuts

Use the pin's $`n=1024t`$, increasing powers of two $`m\le n`$, $`T=2^{24n}`$ and $`J=2^{40n}`$. Parallel edges retain distinct signs. The first path supplies connectivity. For the balanced expansion requirement encode a set in a given order by its initial membership and its changes. At most $`2\cdot 2^{nH_2(1/128)}`$ sets have at most $`n/128`$ changes. Counting these across **all** sizes in the first path, the chance that any one of balanced size also has few changes in an independent order is at most this same bound divided by $`2^{n/4}`$, since $`\binom nk\ge(n/k)^k`$. The resulting expected number is below one since $`2H_2(1/128)\lt1/4`$. Thus the required pair exists.

For terminal signs $`b_v=\tau_v\prod_{e\ni v}z_e`$ with $`\prod_v\tau_v=-1`$, the number of negatives is odd. Hence $`F=(\#\{v:b_v=-1\}-1)/n`$ is a probability. Zero terminal probabilities are allowed. In an active path, a prefix of vertices has just one crossing active edge except at the two ends. The product $`B_i`$ of its vertex signs cancels all active internal signs. Every incident edge from the other path is fully known to one side of the bit cut. In the active path each individual digit is already a signed permutation, even partway through encoding a shift. The final slot-zero sign in a crossing row is therefore one earlier slot selected and signed by the suffix. For either value of $`B_i`$, summing over these $`2m`$ possibilities gives a nonnegative separated expansion. This also covers the initial and final cuts with constant indicators.

The string of prefix signs goes from positive to negative. Each change from negative to positive has a matching downward change, with one unmatched downward change overall. Thus $`nF`$ is twice the upward count, and $`n(1-F)`$ is one plus the unchanged count. These require respectively one and two products of neighboring indicators per vertex, plus the constant. The terminal-bit indicators belong to the suffix, giving total rank at most $`12nm^2+1`$. Independent copies on either side and fair digit factors only rescale the two sides. The copy boundary itself is a product cut.

## A finite recovery calculation

Consider a complete segment from any initial memory of dimension $q$, with each emitted transformation marginal within TV $`\epsilon`$ of uniform. A full group element has one composed outcome map $`\mathcal C_g`$ obtained from the individual instruments, with trace-preserving sum. No conditional uniformity is assumed. Use the uniform-array reference densities $`R,S`$ before a step and $`R',S'`$ after it as in the pin. The mean relative entropy starts at most $`\log q+\log|\Omega|`$ since a density has trace at most $`|\Omega|`$. At each step the intermediate densities are $`A_g=|G|\mathcal C_g(R)`$ and $`B_g=|G|\mathcal C_g(S)`$. The change $`y=gx`$ preserves uniform measure for every fixed $g$. Thus the two entropy decreases are the channel decrease followed by erasure of the classical group element. The second comparison uses the field $`B_g`$ independent of $y$.

The linear half-power estimate at [RANK](i20-rank-log.md) `67922f1b0` applies with finite reference measures. At a step of total decrease at most $`(\log q+\log|\Omega|)/T`$, integrate both inequalities with the same phase measure from [the prior check](i20-check-log.md#the-actual-state-fields). The forward map follows by Stinespring dilation, the adjoint of the support isometry and keeping outcome blocks. Scaling by $`|G|^\zeta`$ costs exactly the reciprocal of the uniform weight in squared norm. For erasure use left multiplication by $`C_g=B_g^\zeta(S')^{-\zeta}`$. Choosing one phase $`\zeta=1/2+iu`$ gives (3) in the pin with total squared error at most $`\Delta=2(\log q+\log|\Omega|)/T`$. All inverse powers are on supports. In particular $`\mathbb E_g C_g^*C_g`$ on the memory space is the support projection of $`S'`$.

### Direct estimate including exceptional transformations

Write $`Y=R^\zeta`$, $`Y'=(R')^\zeta`$, $`Z_g=A_g^\zeta`$. Let $P$ be the high-character projector from the pin and $V$ the span of scalar entries of $`PY`$, of dimension at most $`q^2`$. Uniform sign multiplication makes the group average of the conjugated projector onto $V$ diagonal in characters. Independent shifts make its entries constant on each orbit. Every high orbit contains at least $`m^{t+1}`$ elements. Positivity and trace therefore give

```math
 v_g=\|\Pi_V (PY')(g\cdot)\|_2^2,\qquad \mathbb E_g v_g\le q^2/m^{t+1}.
```

All squared norms here integrate squared Hilbert–Schmidt norm in the array. Set $`U_g=C_g(PY')(g\cdot)`$ and let $`a_g,b_g`$ be its parallel and perpendicular squared norms relative to $V$. Then $`\mathbb E_g(a_g+b_g)=\|PY'\|_2^2`$ by the support projection and uniformity after change of variables. The projection in functions commutes with matrix multiplication. The high projection of the forward approximation belongs entrywise to $V$, so $`\mathbb E_g b_g\le2\Delta`$ by (3). If $`p_g=\|Z_g\|_2^2`$ is the simulator density of $g$ and $`e_g`$ the second squared error in (3), then

```math
 a_g+b_g\le2p_g+2e_g,\qquad a_g\le c_g v_g,\qquad c_g=\|C_g\|_{\rm op}^2,\qquad \mathbb E_g c_g\le q .
```

The last bound uses the trace on the original memory space. Bound $`a_g`$ by $`\min(2,c_gv_g)+2(p_g-1)_++2e_g`$. Use $`\min(2,x)\le\sqrt{2x}`$ and Cauchy–Schwarz, with no independence between $`c_g`$ and $`v_g`$. This gives

```math
 \|PY'\|_2^2\le 4\Delta+2\epsilon+\sqrt{2q^3/m^{t+1}} .
```

For $`q\le d^2\le m^{t/16}`$ the last term is at most $`\sqrt2\,m^{-13t/32-1/2}`$. Both this and the pin's estimate using a bad set suffice eventually with $`\gamma=2^{-16n}`$. For the pin's last term a sufficient condition is $`\log_2 m\ge 131072/3`$. This is a very large **fixed** threshold. Any divergent sequence eventually meets it. The entropy term is $`O(n^2 2^{-24n})`$. Deleting high characters thus costs $`O(\sqrt{\gamma+\epsilon})`$ in integrated trace norm for the density, by factoring the difference of the two matrix products and using the unit bound on both integrated squared norms.

## Two applications and the delayed reference

Suppose one-copy TV is at most $`\gamma`$. After the first application, global normalization of the retained amplitude $U$ costs at most the same order again, $`O(2^{-8n})`$. For $`\omega=\mathbb E UU^*`$ the columns of each $U$ lie on its support since null vectors have zero squared overlaps on average. Use an eigenbasis there and let $`C(x)=\omega^{-1/2}U(x)`$. On a purification of $`\omega`$ the reference measurement with density $`D(x)=\overline{C(x)}C(x)^\top`$ prepares $`\omega^{1/2}D(x)^\top\omega^{1/2}=U(x)U(x)^*`$. Its integral is identity. This is the deferred construction at [RANK](i20-rank-lifts.md) `bb8bc6534`, now on a finite array.

The remaining first list acts on memory alone. The target current array is uniform by the first independent sign transformation, independent of both future transformation lists before terminal readout. For the joint law retaining the terminal bit, conditional TV averaged against the comparison list marginal is at most twice joint TV by insertion of that marginal times the target conditional kernel. Thus one positive-probability list can be fixed at conditional cost $`O(2^{-8n})`$. This does not assume every rare list works. Delay the reference observation and condition on the chosen list. The second calculation uses at most $`d^2`$ dimensions including the reference. Forgetting the delayed outcome bounds the second segment marginal errors, so the second application costs $`O(2^{-4n})`$.

For the remaining second list $h$ and bit one, use its effect density $`E_{h,1}`$ on memory. Together with both bit outcomes this is a complete measurement integrated over uniform lists. On the reference use the amplitude factor $`C(x)^\top`$ whose adjoint product is exactly $`D(x)`$. This preserves the low-character property. The integrated error after both measurements is bounded by trace contraction with no inverse eigenvalue loss. Fix $h$ by averaging the absolute density error and absorb the two remaining signed permutations by changes of variables. This verifies (5) even if the actual simulator gives highly nonuniform list probabilities. The analysis reference is included in the dimension estimate for the second application. It never supplies extra resources to the original generator.

## Slot substitution and signed moments

There is a direct change of variables avoiding a sum over character baselines. In each row write $z$ for slot zero. Replace slot $`m/2`$ by $`z w_{m/2}`$, leaving all other unobserved slots at independent uniform signs $w$. This is a bijection on the unobserved signs at each fixed $z$. A character now uses $z$ precisely when membership differs at zero and $`m/2`$. For a power of two, every proper cyclic period divides $`m/2`$. A mismatch therefore forces full period. At **each fixed** $w$ every resulting real or imaginary amplitude has degree at most $t$ per segment and at most $`2t`$ overall in the observed edge signs. Averaging squares over $w$ gives a sum of squares $H$ with $`\mathbb E|H-F|=O(2^{-4n})`$ by Jensen.

Use an explicit signed test density

```math
 \Phi(z)=\sum_{|S|\lt n/4}\prod_{v\in S} b_v(z).
```

Its absolute value is at most $`2^n`$. Under fair edge signs, pairing a character with this density selects its unique small shore whenever its mask is an edge boundary with that shore, and gives zero otherwise. This uses cancellation of all internal edges and connectivity. For degree at most $`2t`$ masks, group together those differing by a boundary. Pairwise differences in a group have size at most $`4t=n/256`$, hence have shores smaller than $`n/4`$. Around a triangle of members the three chosen shores have symmetric difference of empty boundary. They cannot cover all vertices, so that symmetric difference is empty. Their signs multiply to one. Relative to a fixed representative each group's quadratic form is therefore a single real square, with no terms between groups. Thus $`\mathbb E\Phi H\ge0`$. The empty shore and individual singleton shores give $`\mathbb E\Phi F=-1/n`$. This requires $`\mathbb E|H-F|\ge2^{-n}/n`$, contradicting the approximation.

Every initial state consequently incurs one-copy TV above $`\gamma`$. Conditional affinity at each common earlier history is at most $`1-\gamma^2/2`$ by Cauchy–Schwarz. The next copy is independent in the target, and conditioning leaves some simulator state of the same dimension. Multiplication over $`J=2^{40n}`$ copies gives overlap at most $`\exp(-2^{8n-1})`$.

For an unbounded ratio $`r_L/\log L`$ take a subsequence where it diverges. Rounding $`(\log_2 L)/66`$ down to a multiple of 1024 gives $n$. Rounding $`\min(n,\sqrt{(r_L-1)/(12n)})`$ down to a power of two gives a divergent $m$ within the allowance. The binary length $`2^{64n}\mathrm{poly}(n)`$ fits eventually and fair padding preserves all cuts and the prefix lower bound. Then $`\log d`$ required is at least of order $`n\log m`$, superlinear in log length. Conversely [the checked upper](i20-check-nonnegative.md) at `98af541fc` gives polynomial dimension under a logarithmic ceiling. This argument does not determine matching rates above that ceiling or guarantee efficient preprocessing.

## Verification

Run `python3.13 -B metrics/information-dec20/i20-check-superlog.py` with NumPy 2.3.4. The [independent checks](i20-check-superlog.py) test a rank-two reference support inside dimension three and a filter outcome of probability about $`1.58\cdot10^{-30}`$. Conditional delayed steering agrees to $`2.23\cdot10^{-16}`$, while replacing transpose by conjugate transpose changes the probability by 0.6. Exact tests cover the slot substitution through eight slots and a 16-vertex pair of paths with 466 masks in 416 classes. Integrating along the first path supplies independent class labels. Direct and grouped evaluation of one integer square both give 4,727. The finite examples test identities only.

The parent and `bb8bc6534` Python and Lean checks passed. [TwoPathReview.cap](i20-check-superlog.lean) checks the pointwise capped bound with $`x=\lambda c_g`$ and $`y=v_g/(2\lambda)`$ for positive $`\lambda`$, allowing minimization after averaging. Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and `lean --trust=0 -DwarningAsError=true` report only `propext`, `Classical.choice` and `Quot.sound`. Recovery, probability, rank, measurement and asymptotic arguments here are hand proofs. No priority claim.
