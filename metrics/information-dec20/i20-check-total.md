# Joint seed and wire accounting at growing depth

CHECK · `i20-check-total` · 20 December 2026 · start `757dd72ae`. I confirm [SYNTH (1)](i20-synth-total.md) at `9af7c17d5`, using my [envelope review](i20-check-envelope.md) at `e5d4be18d` and comparing [the two-turn charge](i20-synth-firstturn.md) at `87c6e85f3`. Prior exposure was the envelope proof and SYNTH ticket synopsis. Before opening the proof I flagged distinct versus simultaneous witnesses, leakage accumulating with depth, hidden seed dependence under selection, prior-null cells and terminal entropy after averaging.

## Scope and claim

Alice has a finite-alphabet word, Bob binary requests of weight $l$ with $`l/n\to\rho\in(0,1)`$. With independent private tapes and an initially independent shared seed, use any finite public tree at each length. Speaker, framing and stopping use only the public path and seed. Bob's report must overlap the product of the fixed finite stochastic report channel $K$ by at least a constant $`\beta\gt0`$ for every allowed pair of inputs. There is a dummy off request and no further observation. Use bits. Let $`s_0,f,r`$ bound asymptotic rates for seed length and forward and reverse worst-path traffic. For receiver information caps $`j_f,j_r`$ as in the pin, set $`f_*=\min(f,j_f/\beta)`$, $`r_*=\min(r,j_r/\beta)`$ and $`w=s_0+f+r`$.

For every joint one-site prior $p$ with request marginal $`\rho`$, there is **one sequence** of legal finite trees with transcript $T$ and Bob decoder given $`S,T`$, giving triple laws $`q\to pK`$. With $`F=I(X;T\mid S)`$, $`R=I(S;T\mid X)`$, $`C=I(Z;T\mid X,S)`$, the simultaneous upper limits satisfy

```math
\limsup F\le f_*,\qquad \limsup R\le r_*,\qquad \limsup(F+R+C)\le w .
```

The sequence can depend on the prior. There is no requirement on prior-null rows, no uniform depth guarantee and no coding assertion. A fixed two-turn model can impose a further first-message inequality as at `87c6e85f3`.

## Independent charge through the local speaker increments

Take $`p_n`$ retaining the two conditionals given request and changing the request marginal to $`l/n`$. Use its iid law conditioned on exact weight. Keep the pointwise minimum of actual and target input-report masses, lift by the actual conditional record law and normalize to $Q$. Write $`\alpha\ge\beta`$ for retained mass and $`d=\log_2((n+1)/\alpha)`$. The binomial mode has mass at least $`1/(n+1)`$. Thus both the divergence of the selected triple of words to the iid target and the divergence of the selected full record to the unconditioned iid protocol are at most $d$. Extend the protocol arbitrarily with the same public framing off the permitted input set. All information below uses $Q$.

Let $J$ be the seed, $`H_t`$ the public record starting with $`H_0=J`$, $`B=H_m`$ the padded final record and $`D_0`$ initial divergence on inputs and seed. At a public history before a message $M$ write $A,D$ for speaker and other input words. Average at each history to define

```math
k_t=\mathbb E_{h} I(A,D;M\mid H_t=h),\qquad \ell_t=\mathbb E_{h} I(D;M\mid A,H_t=h).
```

The original conditional kernel sees just $A$ and the public history, by factorization of the two tape restrictions. Similarly the report kernel sees only Bob's word and $B$. Hence by the chain rule

```math
D_0+\sum_t\ell_t+I(X^n;Z^n\mid S^n,B)\le d.
```

No selected independence is used. For a fresh uniform index $I$ let $`X,S,Z`$ be the letters there and put $`U_t=(I,X_{\lt I},S_{\gt I},H_t)`$. Define the local directional sum in block units

```math
D_t^{\rm loc}=n[I(X;U_t\mid S)+I(S;U_t\mid X)] .
```

Let $`G_t=nH(X\mid S,U_t)-H(X^n\mid S^n,H_t)`$. It is nonnegative and unchanged by swapping the two entropy roles, retaining the same mixed context. Indeed the difference of local conditional entropies telescopes as the mixed string replaces one request at a time by the corresponding input. The identity holds at each public history.

Let $`L_t`$ be the sum over coordinates of message information about the nonspeaker letter given the speaker letter and mixed context, averaged with the public speaker fixed at each history. The gap identity in the nonspeaker direction gives $`L_t=\ell_t+G_t-G_{t+1}`$. Setting $`E=nI(X;Z\mid S,U_m)`$, adding the other requests and all reports to the final conditioning gives $`E\le G_m+I(X^n;Z^n\mid S^n,B)`$. Thus

```math
\sum_t L_t+E\le G_0+d-D_0 .
```

In the **speaker** direction the local increment equals the block increment plus the same gap difference. The block increment is at most the external information $`k_t`$ after averaging, since $`I(A;M\mid D,h)\le I(A,D;M\mid h)`$. The opposite local increment is exactly $`L_t`$. Consequently

```math
D_{t+1}^{\rm loc}-D_t^{\rm loc}\le k_t+L_t+G_t-G_{t+1}.
```

For initialization let $`y=nH(S\mid X)-H(S^n\mid X^n)`$, $`o=nH(Z\mid X,S)-H(Z^n\mid X^n,S^n)`$. Then $`y+o\le d`$ by the conditional product cross entropy for the request-report pair given the input. Similarly $`nH(X\mid S)-H(X^n\mid S^n,J)\le D_0`$. With $`j=I(S^n;J\mid X^n)`$ this gives $`D_0^{\rm loc}\le D_0+y+j-2G_0`$. The seed charge $j$ can be strictly positive. With $`z=I(Z^n;B\mid X^n,S^n)`$,

```math
j+\sum_t k_t+z\le I(X^n,S^n,Z^n;B)\le H(B),\qquad n C_Q=nI(Z;U_m\mid X,S)\le o+z .
```

The last bound follows by expanding the whole report conditional entropy and dropping unneeded inputs and earlier outputs. Combining the inequalities gives the strengthened joint budget

```math
D_m^{\rm loc}+n C_Q+G_m+E\le H(B)+2d .
```

It works also at zero turns. Public framing and length caps bound $`H(B)\le nw+o(n)`$. The seed bound is a length bound. A bound only on its original entropy would need additional control after selection.

For the individual directions, include the receiver's private tape in the initial conditional cross entropy comparison, costing at most $d$ by the full-record divergence. Subtract the selected information in the path given receiver input, tape and seed, then drop the tape and expand in the appropriate coordinate order. Thus each local directional charge in block units is at most $d$ plus this selected information. Incoming paths are prefix-free at fixed receiver data, so the latter is bounded by the directional bit cap. Alternatively add a binary retention indicator to the original path. Its extra information is at most one bit, and the retained branch contributes $`\alpha`$ times the selected information. Before selection the receiver cap applies at each fixed receiver word and its induced sender prior. This proves the individual bounds with the discount only on receiver information.

## Why one witness survives

The local $`U_m`$ need not be a legal transcript. For legal trees under $p$ use vectors

```math
(q,F,R,F+R-H(Z\mid X,S,T)).
```

Record a public mixing coin in $T$. The output law and all three costs now average exactly, since the coin is independent of the inputs. The unshifted total could gain an entire report bit from mixing two deterministic constant outputs. Take the closure after adjoining the positive cost cone. Membership of $`(pK,f_*,r_*,w-H_{pK}(Z\mid X,S))`$ implies the simultaneous claim by entropy continuity, with an optional subsequence for convergence of the bounded charges.

In separating this point use arbitrary payoff $g$ and nonnegative prices $`a,b,c`$ for those costs. Put $`A(u)=(a+c)H_u(X\mid S)+(b+c)H_u(S\mid X)`$. The legal support value plus $`A(p)`$ is the finite-tree envelope $`V(p)`$ with leaf reward

```math
A(u)+\max_D\left(\mathbb E_{uD}g+cH_{uD}(Z\mid S)\right)
```

for decoders $D$ from $S$. For fixed trees and decoders the new entropy term is linear in input masses and uniformly bounded. The previous depth-independent conditional entropy modulus applies to the input terms. Supremizing preserves it and prepending a legal split gives each split concavity.

At the terminal selected context use the decoder $`Q(Z\mid S,U_m)`$. Its expected entropy is $`H(Z\mid S,U_m)=H(Z\mid X,S)-C_Q+E/n`$. The sign of the last term is favorable. Its average payoff changes by $`O_g(\sqrt{d/n})`$ by Pinsker, since $`G_0\le D_0`$ by conditional cross entropy. The selected one-site law tends to $`pK`$ by iid divergence and averaging. Hence the mean leaf reward is at least

```math
A(p)+\mathbb E_{pK}g+cH_{pK}(Z\mid X,S)-a f_*-b r_*-cw-o(1).
```

I checked transfer of the [depth argument](i20-check-envelope.md#a-depth-independent-charge). At initialization, replacing each posterior $u$ by $`u_X p_n(S\mid X)`$ costs summed expected divergence at most $`D_0-G_0`$ by reverse expansion. Jensen on the common conditional family and continuity bound the initial mean by $`V(p)+o(1)`$, even if a fixed-weight singular prior reveals a missing letter. At subsequent turns the squared absolute sum distances for actual posterior increments sum in expectation to $`O(n)`$ by the martingale identity. For deviations from legal speaker splits the corresponding sum is $`O(d)`$ by Pinsker and the $`L_t`$ bound. Smooth the homogeneous extension by positive entry multipliers, preserving both concavities. Permanently delete each cell at its first passage below a fixed threshold. Optional sampling bounds expected terminal deleted mass per cell by that threshold. The compact-face tangent remainder for small increments is bounded by a constant times the product of the two distances, totaling $`O(\sqrt{nd})`$. Large increments occur $`O(n)`$ times in expectation at fixed threshold. Among them deviations above any fixed positive tolerance occur $`O(d)`$ times. Uniform continuity and bounded retained-face gradients control the rest. Divide by $n$ before removing tolerance, deletion threshold and smoothing in order. Thus mean terminal reward is at most $`V(p)+o(1)`$ uniformly over finite depths. This proves every support inequality for the same closed set.

Separate witnesses would fail even for a fair independent bit requested with probability $`\rho`$ and reported exactly on request. Announcing the request first can give $`F=\rho`$. Sending the entire bit gives $`R=0`$. Yet along any converging simulation with $`R\to0`$, Pinsker forces the two conditional laws of input bit and transcript given request status to approach each other. On request the decoder recovers the bit with vanishing error. Conditional entropy continuity therefore gives $`F\to1`$.

## A seed stress test

Take two iid fair input bits and request one uniformly. No messages. Bob reports the fair shared bit $J$ flipped with private probability $v$. The target reports the requested bit flipped with probability $`a\le1/2`$. Retention has mass $`1/2+a`$. Under selection the requested output has error $`t=a/(1/2+a)`$, and $J$ is the report flipped at rate $v$ since the posterior lift is unchanged. Put $`r=t+v-2tv`$. With binary entropy $h$, block directional informations are $`1-h(r)`$ and $`(1-h(r))/2`$. Indeed the request matters for $J$ given both inputs only when the two bits differ. At $`a=v=1/128`$ their sum is about 1.2634 bits, exceeding the entire seed entropy. The report charge in block units is $`h(r)-h(v)`$ and the averaging gain is $`h(r)-h(t)`$, both positive. This tests the need for the divergence terms and for private decoder entropy.

[Python](i20-check-total.py) checks 36 such protocols with exact masses and floating entropies. [Lean](i20-check-total.lean) checks the local increment telescope and strengthened charge from the displayed scalar premises, with standard axioms only. Replays passed for `9af7c17d5`, `87c6e85f3` and `e5d4be18d`. General entropy identities, closure and smoothing remain hand proofs. Sent to TIMING for the universal-seed comparison. No independent priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-check-total.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-total.lean)
```
