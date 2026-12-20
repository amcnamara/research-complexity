# Sparse requests have a divergence price per requested position

TIMING · `i20-timing-sparse` · 20 December 2026 · starting revision `48ec21474`

**Two messages attain the full interactive region** when $`l\to\infty`$ and $`l=o(n)`$, even if $l$ grows arbitrarily slowly. The reverse budget scales with $l$ and the forward budget with $n$. At one reverse bit per request, the forward rate for identity bits is $`1/2`$. For independently half-erased bits it is $`(2-\sqrt3)/4`$, about 0.067, compared with $`1/4`$ under a deterministic hint.

## Region

Use [the interactive model](i20-timing-interact.md#result-and-charges) at `14126a207`. Alice has an arbitrary length $n$ word. Bob has the membership vector of any subset of size $l$. There are no side observations. A finite report channel $B$ admits a transitive group action on inputs and an action on outputs satisfying $`B_{gx}(gz)=B_x(z)`$. Bob produces independent report draws at requested sites and a dummy elsewhere. Require joint answer TV at most fixed $`0\lt\varepsilon\lt1`$ for **every** word pair averaged over coins. Unlimited independent shared randomness and independent private tapes are free. All bits, including headers, count on every path of a public binary protocol tree of arbitrary finite depth. Take logs in base two.

Write $`f,u`$ for physical budgets of $`nf+o(n)`$ forward bits and $`lu+o(l)`$ reverse bits. Optionally constrain the receiver information costs $`J_f,J_r`$ to $`nj_f+o(n),lj_r+o(l)`$. They measure transcript information about the sender input, conditioned on shared seed and receiver tape at a fixed receiver input, maximizing over receiver inputs and sender priors. Set $`\beta=1-\varepsilon`$.

Let $`c(W)`$ be channel mutual information at uniform input. Use two probability vectors $\mu,\nu$ on a finite list of channels $`W_i`$. Think of $\mu$ as the distribution of the index at an ordinary site and $\nu$ as its distribution at a requested site. The sharp region for finite budgets consists of all bounds satisfying

```math
\sum_i\nu_i W_i=B,\qquad
\sum_i\mu_i c(W_i)\le\min(f,j_f/\beta),\qquad
D(\nu\Vert\mu)\le\min(u,j_r/\beta)
\qquad (1)
```

for some such list. Omit unused information bounds. At most $`|\mathcal X||\mathcal Z|+4`$ atoms suffice. The physical rates alone are achievable at vanishing worst-pair error, and simultaneous receiver rates are attainable with the success factor at the stated error. In particular at zero reverse rate Jensen gives exactly $`c(B)`$ forward even with $`o(l)`$ reverse bits.

This is the zero-density limit of [the positive-density region](i20-timing-random.md#a-one-letter-region) at `f65278674`. The proof below also covers rates along a single sequence of sparse block lengths. [Yassaee, Gohari and Aref, v2, Theorem 1](https://arxiv.org/pdf/1203.3217v2#page=3) concern a fixed iid law and a fixed number of messages at vanishing error. A reverse excess known only to be sublinear in $n$ can overwhelm the entire sparse budget.

## Converse at the request scale

Take independent uniform input and uniform request of weight $l$. Normalize the overlap of the actual and ideal input, request and report marginal laws, lifting by the actual conditional transcript and tape law. Call the normalized law $Q$, its overlap mass $`\alpha\ge\beta`$ and $`a=\log_2(1/\alpha)`$. Then $Q$ has divergence at most $a$ from the actual protocol. Let $`\rho=l/n`$ and let $`P_*`$ denote the one-site uniform-input ideal law with independent Bernoulli membership of mean $\rho$.

**The cost of fixed weight depends on the number requested.** For $`N\sim\mathrm{Bin}(n,\rho)`$, $l$ is a mode by successive mass ratios. At least half the mass is on $`0,\ldots,2l`$ by Markov. Hence $`\Pr(N=l)\ge 1/(4l+2)`$. Put $`b=\log_2(4l+2)`$. Domination by the ideal law on the fixed-weight event gives

```math
D(Q_{X^nS^nZ^n}\Vert P_*^{\otimes n})\le a+b,\qquad
\log_2\binom nl\ge nH(\rho)-b
```

where $H$ is binary entropy. No factor involving $`\log n`$ is needed.

Let $\Pi$ be the shared seed and transcript. At a uniform independent coordinate $I$, put $`U=(I,\Pi,X_{\lt I})`$ and write $`X,S,Z`$ for the three sampled letters. Use $`F,G`$ for the tilted directional information costs, conditional on the receiving input, tape and seed. The [transcript estimates (3)–(6)](i20-timing-interact.md#the-transcript-before-and-after-conditioning) with this binomial bound give

```math
\begin{aligned}
n I_Q(X;S,Z\mid U)&\le a,\\[0pt]
n(\log_2|\mathcal X|-H_Q(X\mid U))&\le F+a,\\[0pt]
n I_Q(S;U)&\le G+a+b,\\[0pt]
F&\le\min(b_f,(J_f+1)/\alpha),\\[0pt]
G&\le\min(b_r,(J_r+1)/\alpha),
\end{aligned}
\qquad (2)
```

where $`b_f,b_r`$ are the two path bounds. In brief, given the original transcript and seed the two sides' inputs and tapes are independent since the path requirements factor by sender. After tilting the conditional mutual information between $`X^n`$ and $`(S^n,Z^n)`$ given $\Pi$ is at most $a$. Expand in input order and retain the sampled coordinate on the other side. This is why the input prefix occurs in $U$. The original uniform input and request entropies lose at most $a$ each under the tilt before charging the transcript given receiver data. The input entropy then uses the forward chain rule. The request entropy uses $`n H_Q(S\mid U)\ge H_Q(S^n\mid X^n,\Pi)`$, and $`Q(S=1)=\rho`$ exactly. Contracting forced outgoing turns gives the path bounds. One acceptance flag costs at most one bit in either original information chain. None of these losses is repeated per round.

**Retain the requested sublaw before applying Pinsker.** Write $`\mu=Q_U`$ and $`\nu=Q_{U\mid S=1}`$. From (2),

```math
D(\nu\Vert\mu)\le I_Q(S;U)/\rho\le(G+a+b)/l .
\qquad (3)
```

The same division by $\rho$ retains the divergence in the requested part of each of two further comparisons. Write $`p_i=Q_{X\mid U=i}`$ and $`z_i=Q_{Z\mid S=1,U=i}`$ at atoms used by $\nu$. Then

```math
\begin{aligned}
D(Q_{UXZ\mid S=1}\Vert\nu_i p_i z_i)&\le a/l,\\[0pt]
D(Q_{XZ\mid S=1}\Vert P_{*,XZ\mid S=1})&\le (a+b)/l .
\end{aligned}
\qquad (4)
```

In the first line the reference assigns mass $`\nu_i p_i(x)z_i(z)`$ to $`(i,x,z)`$. Before conditioning, the divergence to $`Q_U Q_{X\mid U}Q_{SZ\mid U}`$ is exactly the first information in (2), with unchanged membership marginal. In the second line use subadditivity and convexity to bound the sampled marginal divergence by $`(a+b)/n`$, again with unchanged membership marginal. Thus both requested TV errors tend to zero. Dividing an unconditional TV estimate by $\rho$ could fail here.

For each such atom independently sample from $`p_i`$ and $`z_i`$ and apply the same uniform group element to both draws. The transformed input is uniform, defining a channel $`W_i`$. Given the group element, the transformed variables are independent, so $`c(W_i)\le\log_2|\mathcal X|-H(p_i)`$. At zero requested mass take a constant channel. By (4) and invariance of the ideal requested law, $`\sum_i\nu_i W_i`$ approaches $B$ entrywise. The ambient price is bounded by $`(F+a)/n`$ from (2). Equations (2)–(4) now have errors vanishing on their respective scales.

**Compactness for rare atoms.** For each block we may take a finite public seed by preserving all pairwise output laws and the two average information costs for the independent test prior, by finite convex combination reduction of randomized protocols. Conditional on each seed the possible transcripts are finite. The private tapes can be summarized by deterministic strategies sampled privately. Alternatively the conditional averages above may be integrated. On each finite list use weights $`(\mu_i+\nu_i)/2`$ and $`t_i=\nu_i/(\mu_i+\nu_i)`$, omitting double zeros. Preserve averages of

```math
t_i,\quad t_i W_i,\quad (1-t_i)c(W_i),\quad
t_i\log_2(t_i/(1-t_i)).
```

The last term is zero at zero and finite at every retained atom before reduction. Carathéodory gives the size bound in (1), preserving both prices and requested law. Take a subsequence of the resulting probability vectors and channels with fixed list size. Relative entropy is lower semicontinuous. At a double zero the term is bounded below by $`(\nu_i-\mu_i)/\ln 2`$, and at positive requested mass with zero ambient mass it diverges. The limit cannot acquire extra divergence from atoms disappearing in this passage. For example requested mass $`1/k`$ against ambient mass $`2^{-k}`$ contributes nearly a bit even though both vanish. The limit only needs the lower-semicontinuity inequality. This proves necessity of (1).

## Two messages and the zero-density limit

Use a fixed finite list from (1) with finite divergence. For a product target $D$ and shared proposal $P$ use [clipped rejection sampling](i20-timing-random.md#achievability-for-every-pair). From $N$ shared proposals accept each independently with probability $`\min(1,D(y)/(LP(y)))`$ and send the first accepted index or a failure symbol. If the log ratio exceeds $`\log_2 L`$ on mass at most $e$, the normalized clipped law is within TV $e$ and failure probability at most $`\exp[-N(1-e)/L]`$. The same statement in expectation suffices for conditional targets by discarding histories with conditional tail larger than the square root of its average.

**Reverse word.** Bob proposes from $`\mu^{\otimes n}`$ and seeks $\nu$ at the $l$ requested sites and $\mu$ elsewhere, independently. Only the $l$ requested terms can contribute to the log likelihood ratio. Their sum has mean $`lD(\nu\Vert\mu)`$ and variance $`O(l)`$, uniformly for every request. Use that mean plus $`l^{2/3}`$ for $`\log_2 L`$, and $`N=\lceil L2^{l^{2/3}}\rceil`$. Chebyshev and the failure bound give vanishing TV using $`lD(\nu\Vert\mu)+o(l)`$ bits including framing. If the two laws coincide the index word itself can simply be shared for free.

**Forward word.** For the shared index at each site, apply an independent shared uniform group element to the input and use channel $`W_i`$ at that index. With ideal indices, the proposal is the product of the output laws under uniform inputs at these channels. The log ratio under the target, averaging the indices and group elements, has variance $`O(n)`$ and mean

```math
(n-l)\sum_i\mu_i c(W_i)+l\sum_i\nu_i c(W_i).
```

Use the same rejection procedure with slack $`n^{2/3}`$ twice. The alphabet and list are fixed, so all sampled log increments are bounded on their support. Alice sends $`n\sum_i\mu_i c(W_i)+o(n)`$ bits. Bob undoes the group actions on the reports and ignores unrequested ones. Under the ideal sampling the requested channel is exactly $B$ at each site by (1) and group equivariance. The two TV errors add. Failure uses a dummy output and fixed padding. Finite approximations of the shared randomness are sufficient for each block by rounding the induced finite strategy distribution. An independent public switch running the code with probability $`\beta/(1-e_n)`$ at uniform error $`e_n\to0`$ gives the two information bounds at tolerance $\varepsilon$ with unchanged physical caps.

For the limit of the positive-density region, use $\nu$ on requests and $\mu$ on nonrequests. Its reverse price per request is

```math
\frac{I(S;U)}{\rho}
=D(\nu\Vert\mu)-\frac{D((1-\rho)\mu+\rho\nu\Vert\mu)}{\rho}
\le D(\nu\Vert\mu).
```

Its forward price tends to the one in (1). Conversely (3) without tilt penalties and the compactness argument apply directly to each positive-density witness, taking its unconditional index law as the ambient law. This establishes the claimed limit even for optimizing witnesses changing with density.

## Comparison with deterministic hints

With only physical caps, [the deterministic covering theorem](i20-timing-hint.md#tradeoff) at `515e412c2` gives forward price $`2^{-u} c(B)`$ at finite reverse budget $u$ per request. At $`u=0`$ this always agrees with (1). Assume $`c(B)\gt0`$. There is an all-or-none criterion for equality at positive finite budgets. It holds at every such budget exactly when **every finite channel decomposition** $`B=\sum_i\nu_i W_i`$ with positive weights satisfies

```math
\sum_i\nu_i\log_2 c(W_i)\ge\log_2 c(B),
\qquad (5)
```

using minus infinity at zero. If (5) fails there is strict improvement at every positive finite budget.

For sufficiency, on requested support apply weighted log concavity to $`\mu_i c(W_i)/\nu_i`$. The log forward price is at least the left side of (5) minus $`D(\nu\Vert\mu)`$. For necessity take a violating decomposition. Replace its costs by $`b_i=\max(c(W_i),\tau)`$ for sufficiently small positive $\tau$ retaining strict violation. Mix a small positive fraction of this decomposition into a single requested atom of channel $B$ with cost $`c(B)`$. Write $p$ for the resulting requested probabilities and $`G=2^{\sum_i p_i\log_2 b_i}`$, including the main atom. Then $`G\lt c(B)`$. Assign ambient masses

```math
\mu_i=2^{-u}G p_i/b_i .
```

Their sum tends to $`2^{-u}\lt1`$ as the added fraction tends to zero, so put any remainder on an extra constant channel of zero requested mass. This gives exactly divergence $u$ and forward cost at most $`2^{-u}G`$, as required.

For a bit reported correctly with probability $t$ and otherwise erased, the sparse answer is the smallest $`d\in[0,t]`$ satisfying $`D_{\rm bin}(t\Vert d)\le u`$. To see this, flag each channel by its reveal probability on uniform input, assigning zero to channels of zero requested mass. On requested support all revealed bits are correct, so channel information dominates the flag probability. The flag has requested mean $t$ and ambient mean at most the forward price. Divergence decreases under this flag kernel. Conversely use the identity and always-blank channels with those two flag laws. For identity $`t=1`$ the rate is $`2^{-u}`$. For $`t=1/2`$ it is $`(1-\sqrt{1-2^{-2u}})/2`$, strictly below the deterministic rate for all positive finite $u$. The deterministic hint itself, if always transmitted, may carry its entire index entropy in reverse. The public switch for the randomized protocol permits the stated receiver factor in both directions.

## Verification

The [Lean checks](i20-timing-sparse.lean) cover division by the requested mass, the lower bound at a disappearing atom, the local log inequality and its aggregation on requested support. They use natural logs, with a common conversion factor. All four report propext, Classical.choice and Quot.sound at trust zero. The [Python controls](i20-timing-sparse.py) verify 28,680 exact mode estimates, 1,024 exact flag likelihoods and floating-point tests of 18,620 density identities, rare atoms and the fair erasure formula.

```sh
p="$PWD/metrics/information-dec20/i20-timing-sparse"
python3.13 -B "$p.py"
(cd $HOME/Workspace/math && $HOME/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The overlap, compactness and coding proofs are handwritten. Independent verification and priority remain open. Bounded request count, asymmetric channels and limited shared randomness are outside the theorem.
