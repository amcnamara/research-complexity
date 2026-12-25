# The wire cost of a small improvement over local answers

**TIMING · `i20-timing-excess` · 20 December 2026.** Starting revision `26991fc88`. The [wire comparison](i20-timing-wire.md) at `e73cf7042` left a quadratic lower bound and a linear upper bound for small bias gains. Both behaviors occur, with logarithmic corrections. A backward estimate on the projected protocol decides which masks permit a gain proportional to signal amplitude.

## Setting and rates

Use the [two-end layout and wire price](i20-timing-wire.md#model-and-result). The end bits $x,y$ and central word $z$ of length $`n\ge1`$ are independent and uniform. The corresponding $`n+2`$ field columns are binary independent in $`\mathbb F_{2^b}`$. Each gap has $g$ dummy sites with independent flags and $`g+1`$ cuts. Before a fresh uniform linear mask allow local processing and input-independent prior entanglement only. All trials count. After the mask use any finite schedule fixed given that mask. Charge private choices of timing and route on wires. Keep local environments. Each message costs its actual marginal entropy in bits, conditional only on the mask, at every cut crossed. Sum over both gaps and average over the $`N=2^b`$ masks. In particular the costs of a private or shared random switch are included in the message marginals.

At mask $a$, up to separate local terms the cubic exponent is

```math
cxy+xf(z)+yq(z).
```

The [exact no-message bias](i20-timing-wire.md#the-three-party-score-without-messages) at that mask is $`u_a=2^{-k/2}`$ when $`c=0`$, where $k$ counts nonzero forms among $`f,q`$. When $`c=1`$, it is $`1/\sqrt2`$ for $`f=q`$ and $`1/2`$ otherwise. Write $`U=\mathbb E_a u_a`$. As before, local collection **within** the three blocks is allowed. The product of answer signs times the target sign has mean equal to the bias.

Call the following masks **paths**, since after permuting the three groups their nonlocal exponent is $`w(s+t)`$ on three independent fair bits.

- $`c=0`$ and $`f=q\ne0`$.
- $`c=1`$ and exactly one of $`f,q`$ vanishes.

Let $`\rho`$ be their probability. Let $`S(\delta)`$ be the infimum gap entropy at bias at least $`U+\delta`$. Uniformly for $`0\lt\delta\le1/16`$, with absolute comparison constants,

```math
\frac{S(\delta)}{g+1}\asymp
\begin{cases}
\displaystyle\frac{\delta^2}{\rho}\log_2(2+\rho/\delta)
& 0\lt\delta\le\rho,\\[0pt]
\delta & 0\lt\rho\lt\delta,\\[0pt]
\delta\log_2(2+1/(N\delta)) & \rho=0 .
\end{cases}\qquad (1)
```

In particular the cost is linear in excess for $`\delta\gg2^{-n}`$. When paths exist, $`\rho=\Theta(2^{-n})`$, and very small excess benefits from a coherent signal. Without paths, time sharing over public masks reaches the linear order down to one mask. Below that resolution the price for a rare transmission includes an entropy logarithm. These rates concern the two gaps. The constructions need at most $`O((n+2)^2)`$ additional entropy internally.

## Why most masks can gain only linearly in discarded mass

Choose one minimum expected entropy cut in each gap and group the sites into three parties there. Fix a mask. Mark every send crossing either cut once, and let $s$ be their entropy sum. For each marked wire insert the rank-one projection $`P_i`$ onto a leading eigenvector of the true marginal. Put $`L=\sum_i(1-\lambda_i)`$ for the corresponding sum of discarded probabilities. Use the true isometry $W$, projected contraction $T$ and pure initial vector $`\psi`$ including the full input reference. The [forward estimate](i20-timing-wire.md#arbitrary-rounds-and-the-projection-error) gives

```math
\|(W-T)\psi\|^2\le L.
```

Let $O$ be the product answer observable multiplied by the diagonal target sign on the reference. Define $`A=\langle T\psi,O T\psi\rangle`$, $`B=\langle W\psi,O W\psi\rangle`$, and $`d=u_a-A\ge0`$. Projected scores are unnormalized. At every mask $`B-u_a\le 2\sqrt L`$. We prove the stronger bound

```math
B-u_a\le 5L\qquad\text{outside the path masks}. \qquad (2)
```

### A bipartition attaining the local bound

For each nonpath mask there is a grouping of the three parties into two sides with independent uniform inputs such that the sign matrix divided by the square root of its number of entries has operator norm $`u_a`$.

- If $`f,q`$ are both nonzero and distinct, group both ends against the center. The four rows are orthogonal by uniformity of $`(f(z),q(z))`$, regardless of $c$. The norm is $`1/2`$.
- If $`c=1`$ and $`f=q`$, group the left bit against everything else. Its two rows are orthogonal by the independent bit $y$. The norm is $`1/\sqrt2`$.
- If $`c=0`$ with one nonzero form, split off its incident end for two orthogonal rows. When both vanish the norm is one.

Dummy inputs duplicate entries and local signs multiply rows or columns. This uses the same vector-valued norm comparison as [the block proof](i20-timing-blocks.md#converse-allowing-joint-conditional-states). The path masks have a strictly larger two-party ceiling than their three-party optimum.

The projected map factors by party because each marked wire has become a sender bra and a receiver ket. On the above bipartition let $`A_i,B_j`$ be the Hermitian contractions on the initial private work obtained by pulling back the two groups' answer products and taking diagonal blocks at their local inputs $i,j$. Let $`\xi`$ denote the initial shared work vector, including local ancillas. Define

```math
a_1=\mathbb E_i\|A_i\xi\|^2,\qquad
a_2=\mathbb E_j\|B_j\xi\|^2.
```

Both are at most one. The sign matrix bound applied to these vector arrays gives $`A\le u_a\sqrt{a_1a_2}\le u_a(a_1+a_2)/2`$. Moreover

```math
\|T^*O T\psi\|^2\ge\mathbb E_{i,j}\|A_i B_j\xi\|^2
\ge a_1+a_2-1.
```

Indeed the reference keeps distinct input pairs orthogonal. Project each component of the pulled-back vector onto its original physical input ket. This gives the diagonal blocks above, multiplied by a sign. The second inequality uses $`(I-A_i^2)(I-B_j^2)\ge0`$ on separate systems. Since $`u_a\ge1/2`$,

```math
1-\|T^*O T\psi\|^2\le2-a_1-a_2\le4d. \qquad (3)
```

### Charging the interference term

Expand $`W-T`$ by telescoping with the true prefix and projected suffix at each insertion. Write $`V_i`$ for the true prefix and $`D_i`$ for the projected suffix, both excluding $`P_i`$. Define

```math
e_i=(I-P_i)V_i\psi,\qquad b_i=(I-P_i)D_i^*O T\psi .
```

Then $`\sum_i\|e_i\|^2=L`$ and

```math
\sum_i\|b_i\|^2\le\|O T\psi\|^2-\|T^*O T\psi\|^2\le4d.
```

In reverse order each projection discards exactly the indicated squared norm. All intervening adjoints are contractions. This is a mathematical expansion using no access to inverse messages. In particular it assigns no hypothetical wire price to a reverse protocol.

Expand the score around $`T\psi`$. Its quadratic remainder is at most $L$, and the linear term uses both bounds at once.

```math
\begin{aligned}
B&\le A+L+2\sum_i\mathrm{Re}\langle e_i,b_i\rangle\\[0pt]
 &\le A+L+4\sum_i\|e_i\|^2+\tfrac14\sum_i\|b_i\|^2\\[0pt]
 &\le A+5L+d=u_a+5L .
\end{aligned}
```

This proves (2) with no round factor. A forward disturbance estimate alone, such as [Gao v2, Theorem 1](https://arxiv.org/pdf/1410.5688v2#page=2), does not use the near-saturation of the game bound.

## Entropy conversion and finite mask resolution

Write $`v=(B-u_a)_+`$, at most $`1/2`$. Apply the [supervisor's entropy calculation at 93ff0f71c](https://github.com/amcnamara/research-complexity/blob/93ff0f71c/metrics/information-dec20/README.md#0725-utc--controls-for-two-changing-parameters). If any leading loss exceeds a half its message costs at least one bit. Otherwise each entropy is at least the binary entropy of its loss and thus at least twice that loss. For $`L\le1/2`$ the sum is also at least $`H_2(L)`$ by concavity and $`H_2(0)=0`$. Consequently

```math
s\ge
\begin{cases}
H_2(v^2/4)\ge(v^2/2)\log_2(2/v)&\text{on paths},\\[0pt]
H_2(v/5)\ge(v/5)\log_2(5/v)&\text{otherwise}.
\end{cases}\qquad (4)
```

Use continuous values at zero. The mean positive excess is at least $`\delta`$, and $`\mathbb E s\le S_G/(g+1)`$ for the protocol's actual gap entropy $`S_G`$.

If $`\rho=0`$, scale all $v$ down by a common factor to mean $`\delta`$. The right side is increasing and each scaled value is at most $`\min(1/2,N\delta)`$. This gives the third lower bound. If $`0\lt\rho\lt\delta`$, paths contribute at most $`\rho/2`$, so the other masks force a linear cost.

Finally suppose $`0\lt\delta\le\rho`$. If nonpaths carry half the needed gain their linear lower bound suffices, because $`t\log_2(2+1/t)`$ is bounded on $`0\lt t\le1`$. Otherwise the path conditional mean is at least $`\delta/(2\rho)`$. Values $`v\ge\delta/(4\rho)`$ carry at least $`\delta/(4\rho)`$ of that conditional mean. Since $`v\log_2(2/v)`$ is increasing through $`1/2`$, (4) yields the first lower bound after multiplying by $`\rho`$.

## Matching protocols

**Mask sharing.** A fraction $`(1-2^{-n})/2\ge1/4`$ of the masks have $`c=1,\ f\ne q`$ and baseline $`1/2`$. On a public subset, send the two end bits directly to the center for perfect answers. Use the baseline on other masks. Selecting $`\lceil 2N\delta\rceil`$ such masks suffices and costs at most $`2(g+1)`$ per selected mask. There are enough because $`N\ge8`$ and $`\delta\le1/16`$. Pure placeholders allow the same schedule everywhere. This gives order $`(g+1)\delta`$ when $`N\delta\ge1/2`$.

If $`N\delta\lt1/2`$, on one such mask use an input-independent shared switch of probability $`2N\delta`$. It can be generated from prior entanglement. Send the bits on activation and vacuum otherwise. Each wire entropy is at most $`H_2(2N\delta)+2N\delta`$. Averaging over the masks proves the third upper estimate, including its logarithm.

**Coherent path signal.** Suppose $`0\lt\delta\le\rho/4`$. On every path mask write the exponent as $`w(s+t)`$ plus local signs. Start a qubit at the site knowing $s$, with amplitudes $`\sqrt{1-p},(-1)^s\sqrt p`$. Send it to the site knowing $t$, which applies phase $`(-1)^t`$ on the second component and sends it to the site knowing $w$. The last site returns a positive sign when $`w=0`$ and measures Pauli $X$ when $`w=1`$. Include all local sign corrections. Conditional bias on this mask is

```math
\frac12+\sqrt{p(1-p)}.
```

Take $`p\le1/2`$ with $`\sqrt{p(1-p)}=\delta/\rho`$. Each wire has entropy at most $`H_2(p)`$, and the two sends together cross at most $`4(g+1)`$ gap cuts counting repetitions. Since $`p\le2(\delta/\rho)^2`$, this proves the first upper estimate in this range. Use the baseline on nonpaths. For $`\delta>\rho/4`$ with $`\rho>0`$, the desired rate is of linear order and $`N\delta>1/4`$ by integrality of the path count, so rounding up in mask sharing costs only a constant factor. No extra public randomness was assumed.

## How many masks are paths?

Let $`u,v`$ be the exterior columns and $`W_0`$ the center span. Write $`D(s,t)=st(s+t)`$, $`L_u=D(u,W_0)`$, $`L_v=D(v,W_0)`$. The mask applied to $`D(u,v)`$ gives $c$, and its restrictions along these two maps give $`f,q`$. Put $`w_0=\Pr[f=q=0]`$ and $`w_1=\Pr[f=q=0,c=1]`$. Then

```math
\rho=3\cdot2^{-n-1}-w_0-w_1 .
```

Indeed each of $`f=0`$, $`q=0`$ and $`f=q`$ has probability $`2^{-n}`$, independently of the fair bit $c$ individually. Each uses one injective map on the center, for $`u,v,u+v`$ respectively, whose image extends by one dimension when adjoining $`D(u,v)`$. Subtract the overlap as required by the path definition.

If $`L_u=L_v`$, then $`w_0=2^{-n}`$, $`w_1=w_0/2`$ and $`\rho=0`$. Otherwise $`w_0\le2^{-n-1}`$ and $`w_1\le w_0/2`$, so $`3\cdot2^{-n}/4\le\rho\le3\cdot2^{-n}/2`$.

Both cases occur at growing full rank $`b=n+2`$. For $`b=4j+2`$, $`j\ge1`$, take $u=1$ and let $v$ complete a binary basis of the four-element subfield. The kernel of the trace to that subfield complements it because the extension degree is odd. Use this kernel as $`W_0`$. It is closed under squaring and subfield scaling, so both images equal it by injectivity.

Alternatively use $u=1$ and $v$ outside that subfield. The absolute binary trace of $`D(1,w)`$ always vanishes. That of $`D(v,w)`$ is the trace of $`(v^2+\sqrt v)w`$, a nonzero functional. Indeed its coefficient is nonzero and the absolute trace polynomial has degree below the field size and is not zero. Choose $w$ outside the span of $`1,v`$ with trace functional one, possible by counting, and extend it to a center complement. Then the images differ.

## Verification and scope

Run `python3.13 -B metrics/information-dec20/i20-timing-excess.py`. The [exact replay](i20-timing-excess.py) finds zero and five path masks on different bases in each of degrees six and ten. It checks the weak signals at four amplitudes and evaluates forward and reverse discarded vectors on rational rotations through 60 transmissions. The rotation test uses fixed projections, as the vector inequalities do not require eigenvectors. Only entropy conversion needs the leading eigenvalue.

[TimingExcess.saturation and gain](i20-timing-excess.lean) verify (3) from the norm controls and the interference bound from the two sums and score expansion. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`.

```sh
p="$PWD/metrics/information-dec20/i20-timing-excess.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```

The operator identities, finite-field arguments and rate comparison are handwritten. Verification here is by the author. Independent review and literature priority remain open. The constants in (1) are not optimized. This result does not price an externally supplied free public coin as an extra component of the mask. No historical class obligation changes.
