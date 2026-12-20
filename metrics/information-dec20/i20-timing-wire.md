# A linear separation between wire entropy and receiver information

**TIMING · `i20-timing-wire` · 20 December 2026.** Starting revision `4765ca48d`. This compares two prices on the very same [two remote inputs](i20-timing-ends.md#exact-statement), following `2c3ec7cdd`. At fixed bias strictly between $`1/2`$ and $`1/4+1/(2\sqrt2)`$, the two gap prices separate by order $g$ even allowing arbitrarily many rounds. The difference comes from correlations carried by a single maximally mixed qubit.

## Model and result

Use $`h=n+2`$ independent binary columns in $`\mathbb F_{2^b}`$, with one bit $x$ at the left end, one bit $y$ at the right end, and $n$ bits $z$ in one contiguous central block. Each gap has $g$ zero columns and $`g+1`$ cuts. All input bits, including the unused ones, are independent and fair. Permit prior input-independent entanglement, only local input processing before a fresh uniform linear question $a$, and any finite schedule fixed given $a$ thereafter. All private timing and routing must be encoded. Every site returns a sign. Their product times the requested cubic sign has expectation $`\beta`$ over all trials. Keep every local environment and purify the input.

Sum over both gaps, including every crossed cut of every send, with the same public mask average for both prices. Charge $`S_G`$ by [true wire entropy](../../branches/the-entropy-of-the-messages-after-a-cubic-challenge.md), the von Neumann entropy in bits of the message at that send. Charge $`C_G`$ by [receiver information](i20-timing.md#result-and-model), half the conditional mutual information of the message with the full reference given the receiving side's previous holdings. The total prices $`S,C`$ include internal cuts as well.

As in [the parent](i20-timing-ends.md), write the nonlocal exponent after separate local terms as

```math
cxy+xf(z)+yq(z).
```

Here $`P(s,t)=a(st(s+t))`$, the end columns are $`u,v`$, the center sum is $`w(z)`$, and $`c=P(u,v),\ f=P(u,w(z)),\ q=P(v,w(z))`$. Let $k$ count the nonzero forms among $`f,q`$. Compare the optimum $`t_a`$ at zero gap receiver information with the optimum $`u_a`$ when no messages cross either gap.

| Mask condition | $`t_a`$ | $`u_a`$ |
|---|---|---|
| $`c=0`$ | $`2^{-k/2}`$ | $`2^{-k/2}`$ |
| $`c=1,\ f=q`$ | $`1/\sqrt2`$ | $`1/\sqrt2`$ |
| $`c=1,\ f\ne q`$ | $`1/\sqrt2`$ | $`1/2`$ |

Put $`T=\mathbb E_a t_a`$, $`U=\mathbb E_a u_a`$ and $`p=(1-2^{-n})/2`$. Then

```math
T-U=p(1/\sqrt2-1/2),\qquad
\beta\le U+2\sqrt{\frac{(\ln 2) S_G}{g+1}}.\qquad(1)
```

Thus $U$ is also the exact zero gap entropy optimum. One protocol achieves $T$ with $`C_G=0`$ and $`S_G=p(g+1)`$. It uses $`O(h^2)`$ more under either price on internal cuts.

The parent gives $`T\to1/4+1/(2\sqrt2)`$, so $`U\to1/2`$. If $`g/h^2\to\infty`$, the largest limiting bias at $`S=o(g)`$ is $`1/2`$. For fixed $`1/2\lt\beta\le1/4+1/(2\sqrt2)`$ the optimal totals are $`S=\Theta_\beta(g)`$ and $`C=\Theta_\beta(h^2)`$. The latter lower bound follows from the [all-cut bound](i20-timing.md#overlapping-spans-and-large-dimensions) on the central block. The upper protocol attains both orders simultaneously. Thin the expected sign by an independent local flip if equality at the requested bias is needed. The result concerns marginal entropy and receiver information, without any free signaling through the schedule.

## The three-party score without messages

Group the sites into left, center and right by one cut in each gap. Grant arbitrary interaction within each group. For the converse the resulting game permits an arbitrary fixed shared state and local Hermitian contractions indexed by $x,z,y$ respectively. Average out local independent dummy bits. The upper bounds allow all finite dimensions. For achievement collect the center locally and place each group's shared resource at its answering site.

If $`c=0`$, [the parent proof](i20-timing-ends.md#controlling-responses-to-a-common-center) with zero error gives the bound, attained with independent CHSH pairs for the nonzero forms. This includes identical nonzero forms. In particular the three-bit path with exponent $`s(x+y)`$ for a fair independent center bit $s$ has value $`1/2`$.

If $`c=1`$, the same parent gives the ceiling $`1/\sqrt2`$. The center alone can always get $`1/2`$ by returning $`(-1)^{f(z)q(z)}`$ while both ends answer positively, since the two-bit Hadamard sum has sign $`(-1)^{f(z)q(z)}`$ and magnitude two.

- For $`f=q`$, put $`s=f(z)`$. The exponent $`xy+s(x+y)`$ gives the Svetlichny sign. Share $`(\lvert000\rangle+\lvert111\rangle)/\sqrt2`$. Use the equatorial observables $`X\cos\theta+Y\sin\theta`$ at angles $`\pi x/2,\pi y/2,\pi s/2-\pi/4`$. The product expectation is the cosine of their sum, giving the required sign divided by $`\sqrt2`$ for every triple, even if $`s=0`$ always. See [Jebaratnam et al., equation (26)](https://arxiv.org/pdf/1701.04363#page=10) for this correlation.
- If exactly one form vanishes, permuting the players gives the three-bit path. Average over the center input conditional on its one relevant bit. This leaves a valid local contraction. The value is $`1/2`$.
- Otherwise distinct nonzero binary forms give a uniform pair $`(s,t)=(f(z),q(z))`$. With a shared unit vector $`\psi`$ and end observables $`A_x,B_y`$, form the four vectors

```math
V_{st}=\frac14\sum_{x,y}(-1)^{xy+sx+ty}A_x B_y\psi.
```

For this last case each center response contributes at most $`\|V_{st}\|`$ by Cauchy–Schwarz. Walsh orthogonality gives $`\sum_{s,t}\|V_{st}\|^2=\frac14\sum_{x,y}\|A_xB_y\psi\|^2\le1`$. The uniform average norm is therefore at most $`1/2`$. This establishes every entry of the table.

The last row of the table has probability $p$. Indeed, $`c=P(u+v,u)`$ and $`f+q=P(u+v,w(z))`$. Multiplication in the polar expression sends $`r\mapsto (u+v)r(u+v+r)`$ linearly and injectively on the span of $u$ and the center columns, since the kernel in the field is $`\{0,u+v\}`$. A uniform mask thus gives $`n+1`$ independent coefficients there. This proves the first identity of (1).

## A common schedule for the two prices

Use center collection and one fixed qubit slot from the center directly to the right end. Supply a prior Bell pair between the left end and the center, as well as independent resources for the no-message cases. On all but the last row of the table, send a fixed pure placeholder and use the no-message strategy. In the last row the center applies $`H^{q(z)}Z^{f(z)}`$ to its half of the Bell pair and sends it in the slot. Here $H$ is Hadamard. By transposing the $Z$ on a Bell pair the resulting two-end state is exactly

```math
(Z^{f(z)}\otimes H^{q(z)})\frac{\lvert00\rangle+\lvert11\rangle}{\sqrt2}.
```

Apply the [parent measurements](i20-timing-ends.md#sending-a-correlation-at-zero-gap-charge). At every right gap cut the receiver holds neither the other half nor the center word. The center keeps the word in orthogonal computational basis states. Tracing it out makes the center labels diagonal on the reference, and at every label the sent half is maximally mixed and independent of the receiver and reference jointly. Unused prior resources are independent factors. Thus the wire costs one bit of entropy and zero receiver information per right gap cut on these masks. No wire crosses the left gap. All conditional charges are computed for the actual transmitted state.

Using the slot on just $L$ of the improving masks yields bias $`U+2^{-b}L(1/\sqrt2-1/2)`$ for gap entropy $`2^{-b}L(g+1)`$ at zero gap receiver cost. This gives a linear upper estimate in excess bias up to one mask of rounding. The quadratic lower estimate in (1) does not settle the rate at vanishing excess.

## Arbitrary rounds and the projection error

Select a minimum mask-averaged entropy cut in each gap. For each fixed mask mark every message crossing either selected cut, once even if it crosses both. Let $s$ sum the entropies of the marked messages on the true run. Then $`\mathbb E_a s\le S_G/(g+1)`$.

Insert on each marked message the rank-one projection onto a leading eigenvector of its true marginal. For largest eigenvalue $`\lambda`$ the failure mass on the true state is $`1-\lambda\le-(\ln\lambda)\le(\ln 2) H(M)`$. Compare [Gao v2, Theorem 1](https://arxiv.org/pdf/1410.5688v2#page=2), which bounds disturbance of normalized sequential postselection and the overall failure probability. One can pull the projections back through padded unitary implementations to apply that theorem. Here a direct calculation on **unnormalized** vectors suffices, including when all projected amplitude disappears.

At a marked send let $`\psi,\phi`$ be the true and previously projected vectors, including the reference, and $P$ the new projection. Orthogonality gives

```math
\|\psi-P\phi\|^2=\|(I-P)\psi\|^2+\|P(\psi-\phi)\|^2
\le 1-\lambda+\|\psi-\phi\|^2.
```

All other isometries preserve the distance. The final squared distance is therefore at most $`(\ln 2)s`$ regardless of the number of rounds. Testing the signed product, including the diagonal target on references, costs at most twice the vector distance since both norms are at most one.

Each rank-one projection replaces a transmission by its sender bra and receiver ket. The projected map factors into three local contractions on the initial shared state and local inputs. Its unnormalized score is a valid no-message score. Pull the answer observable on each group back by its contraction, then take its diagonal block at the local input. This yields a Hermitian contraction and so a valid two-outcome observable. There is no conditioning on success and no information exchange between groups. Hence at this mask the score is at most $`u_a+2\sqrt{(\ln 2)s}`$. Average and use concavity to obtain (1).

## Evidence and limitations

Run `python3.13 -B metrics/information-dec20/i20-timing-wire.py`. The [exact replay](i20-timing-wire.py) checks the one-qubit Bell identity, center signs, GHZ angle signs, scalar Walsh identity, mask counts at widths three through eight and 1,024 alternating projections. At width eight, 126 of 256 masks improve. The projection stress is a vector test with noncommuting projections, without a claim that the test projectors arose from marginal eigenvectors.

[TimingWire.project and walsh](i20-timing-wire.lean) verify the single projection recurrence and four-vector norm estimate in a real inner product space. Use the realification of the physical Hilbert space. Lean 4.19.0 at trust zero reports `propext`, `Classical.choice` and `Quot.sound` only.

```sh
p="$PWD/metrics/information-dec20/i20-timing-wire.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```

The remaining reasoning is handwritten and uses the parent for the zero receiver information optimum. Author checks only. Independent review and priority are open. No historical class obligation changes.
