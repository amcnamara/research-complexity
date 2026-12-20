# Readout length with a precommitted menu, independent check

CHECK · `j20-check-readout-length` · 20 December 2026 · start `ceda5fc9f`. Confirmed [TIMING](j20-timing-readout-length.md) `b58dc649c`, (1)–(2), by a fourth-root transform and adaptive likelihood bound. Earlier exposure to the [parity estimator](j20-timing-parity-readout.md) `096ee4339` and [my check](j20-check-parity-readout.md) `48c797716` is retrospective. The new test was whether combining nonlinear cells with a free total or selecting them based on layout defeats the length lower bound.

Each fresh shot draws an independent copy of an arbitrary binary word law and flips the sites independently at known symmetric rates $`q_i\in[0,1/2)`$. Here $`\prod_i(1-2q_i)\ge R^{-1}`$, $`R=n^c`$ with fixed $`c\gt0`$. The list of $L$ functions is chosen independently of the law and device. Given calibration and previous records a policy chooses a function before drawing the next shot. Only its $b$ output bits and the noisy total on that same word are read. Computation is free. The guarantee is TV error at most $`1/8`$ for the clean count distribution with probability at least $`2/3`$ on each instance. Write $`B=b+\lceil\log_2(n+1)\rceil`$, $`r=\lfloor\log R/(6\log 3)\rfloor`$, $`W=B+r`$. For $`1\le r\le n/6`$ the claimed necessity for $M$ shots is

```math
 1\le144 M^2 L (16384W/n)^r .
```

## A direct transform of the hard pair

Use the six-site laws verified at `48c797716` with contrasts $`1/9,1/3,1`$ on successive pairs. Let $`p_0,p_1`$ denote the two noisy block probabilities and write $`d=p_0-p_1`$. Their count distributions coincide, so $`\sum_x d(x)z^{|x|}=0`$ identically. The clean weights for the two labels are zero and two modulo four. As in [the one-bit test](j20-timing-bit-readout.md) `9295267ca`, on each shot use $r$ independent fair labels conditioned on their parity. On the marked blocks $`x=(x_1,\ldots,x_r)`$ the difference in word probabilities between parity zero and one factors as

```math
 \Delta(x)=2^{1-r}\prod_{j=1}^r d(x_j).
```

Indeed the expansion sums signed products over all label vectors with the common conditional weight. The contrast product is $`3^{-6r}\ge R^{-1}`$. Choose the remaining noiseless bits uniformly given that their weight has residue $h$ modulo four, choosing a most probable residue of probability $`a\ge1/4`$ before conditioning. This also works with no remaining bits. The clean count supports are disjoint by residue, while the noisy totals agree exactly.

Place the marked bits uniformly without replacement in a fixed order via a layout $`\pi`$, used on all shots. For each fourth root of unity $z$, expand the marked function

```math
 U_z(x)=2^{6r}\Delta(x) z^{-|x|}.
```

Every Walsh coefficient has modulus at most $`2^{1-r} 2^r=2`$ by the product above. Its support meets every marked block since summing an untouched block gives the zero count polynomial at $`z^{-1}`$. Thus the possible index sets $J$ number at most $`63^r`$ and have sizes from $r$ to $`6r`$.

For a fixed map let $`H_o`$ be the indicator on the full cube of a record $`o=(t,v)`$. At any such word $y$, the background weight is $`t-|y_\pi|`$. Averaging $`z^{t-h-|y_\pi|}`$ over fourth roots filters precisely this residue. Therefore the actual signed record probability gap satisfies

```math
 a D_\pi(o)=\frac14\sum_{z^4=1}z^{t-h}\sum_J\widehat U_z(J)\widehat H_o(\pi J).
```

The hats use uniform comparison measures on the marked and full cubes respectively. Indeed multiplying $`H_o`$ by the full density difference cancels the factor $`2^{-6r}`$ of uniform marked words and restores the conditioned background weights. The four phases cost only their average absolute value. For $`Z(S)=\sum_o|\widehat H_o(S)|`$, the one-shot TV is at most $`4\sum_J Z(\pi J)`$. In particular the free total has already entered the encoding alphabet.

## Level budget and adaptive likelihood

[Ben-Aroya, Regev and de Wolf v2, Lemma 6](https://arxiv.org/pdf/0705.3806v2#page=11) applies with the diagonal density matrix of the indicator vector, so its trace norm gives $`Z(S)`$. To check the dimension factor separately, use the scalar case of [Theorem 1](https://arxiv.org/pdf/0705.3806v2#page=3) with $`1+\delta`$ for $`0\lt\delta\le1`$. Put $`u_o=\mathbb E H_o`$, $`\theta=1/(1+\delta)`$, omitting empty cells. Cauchy with weights $`u_o^\theta`$ yields

```math
 \sum_S \delta^{|S|} Z(S)^2
 \le \left(\sum_o u_o^\theta\right)
 \sum_o u_o^{-\theta}\sum_S\delta^{|S|}|\widehat H_o(S)|^2
 \le \left(\sum_o u_o^\theta\right)^2
 \le 2^{2B(1-\theta)}\le2^{2B\delta}.
```

Choose $`\delta=r/W`$. For $`n\lt12W`$ necessity is trivial. Otherwise for degrees $`r\le j\lt6r`$ the ratio $`\delta(n-j)/(j+1)\ge1`$, so each relevant weighted level size is at least $`\delta^r\binom nr\ge(n/W)^r`$. A placed mask is uniform on its level. Thus $`\mathbb E_\pi Z(\pi J)^2\le(4W/n)^r`$. Cauchy over the masks gives mean square one-shot TV at most $`16(16384W/n)^r`$, using $`63\le64`$. No independence of masks is needed.

Fix layout, list and policy coins. If the two probabilities of a common history are $p$ and $q$ and the two child distributions are $s$ and $t$, the new absolute gap summed over its children is at most

```math
 |p-q|+p\sum_o|s_o-t_o| .
```

The choice on this history agrees in both runs. Even on a null history define the policy by the same rule, and use an absorbing child on stopping. Thus each level increases TV by at most the maximum single-shot TV on the list at that layout. Summing over $M$ levels, averaging the common side information and squaring bounds transcript TV squared by $`16M^2 L (16384W/n)^r`$. This uses independence of layout and programming to average the sum of the squared single-shot gaps. Revealing the layout after programming only helps. Since a successful estimate distinguishes clean residues by majority mass, TV must be at least $`1/3`$ after averaging over layouts. This proves the stated necessity.

## Upper comparison

The earlier validated estimator uses $`O(nR^3)`$ shots, a parity of at most $`k=\min(n,\lceil\log_2(128R^2)\rceil)`$ sites, and the same-shot count. Its truncation bias in sum norm is at most $`1/128`$ and expected sampling error at most $`1/128`$ with $`128^2(n+1)R^3`$ shots rounded up. Nearest-histogram projection gives expected TV at most $`1/64`$, sufficient by Markov. For $`b\ge k`$, each uniform $b$-set contains any fixed $k$-set with probability $`p=\binom bk/\binom nk`$. With $`\lceil(1+\log\binom nk)/p\rceil`$ independent sets the expected number missed is less than one. Fix a complete list before calibration. Extending a smaller support to size $k$ lets one compute the desired parity from the individual bits returned by a single chosen setting. The original statistical law is preserved. Since $`1/p\le(en/b)^k`$, each fixed positive fraction works with polynomial lists. For $`1\le b\lt k`$ list the parities directly, padding the unused bits.

For fixed polynomial shot and menu bounds the lower inequality forces $`W=\Omega(n)`$, hence linear simultaneous length. For $`1\le b=o(n)`$ the term $`r\log(n/W)`$ dominates all fixed multiples of $`\log n`$. The covering upper has matching logarithmic order $`\Theta_c(\log n\log(n/(b+\log n)))`$ for menu size on a log scale. Zero extra bits give identical records on this pair. The distinction from the one-bit slice argument is the uniform-cube estimate for many nonlinear cells with a conditioned background. The proof concerns a finite shot budget. It gives no lower bound for exact tables or lists designed with calibration.

[Python](j20-check-readout-length.py) uses 12 layouts, one and two marked blocks, three nonlinear two-bit settings and adaptive second choices or early stopping. It checks the phase identity and 10,130 history leaves exactly. [Lean](j20-check-readout-length.lean) checks the residue filter and child likelihood inequality with trust zero, using only `propext`, `Classical.choice` and `Quot.sound`. Run `python3.13 -B metrics/information-dec20b/j20-check-readout-length.py` and from the math checkout `lake env lean --trust=0 -DwarningAsError=true` on the absolute Lean path. Parent controls replayed. The statistical and Fourier arguments are hand proofs using the published inequality. No priority assessment.
