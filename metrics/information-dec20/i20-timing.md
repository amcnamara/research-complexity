# The price of two distant copies of a basis

**TIMING · `i20-timing` · 20 December 2026.** Starting revision `00598945b`. The [receiver information bound](../../branches/information-received-after-a-late-cubic-parity-challenge.md) used one ordered independent subset. Keeping every cut gives a growing separation even between permutations of the same columns. There is also a sharp bias threshold for using the sum of smaller span dimensions on *all* layouts.

## Result and model

Use independent uniform bits $`w_i`$ at $m$ ordered sites, public field columns $`v_i\in\mathbb F_{2^b}`$ of binary rank $h$, and $`x=x_0+\sum_i v_i w_i`$. After local input processing and no communication of input data, broadcast an independent uniform binary linear functional $a$. The answers are one bit per site. Require the expected product of their signs times $`(-1)^{a(x^3)}`$ to be at least $`0\lt\beta\le1`$. This counts all trials, with success probability at least $`(1+\beta)/2`$. Allow arbitrary finite shared entanglement independent of inputs. Keep local purifications and a finite wire schedule fixed given $a$, encoding all private routing and timing on those wires.

For each cut $j$, group sites by side. Every crossing contributes $`I(M:R\mid B)/2`$ bits for the message $M$, reference $R$ purifying the input and receiving side $B$ just before arrival. Include all sends, both directions, at every cut crossed. Sum and average over $a$. Write $`C_\beta`$ for the infimum total. There is no correlated filter or advance joint advice.

Let $`d_j\le D_j`$ be the two span dimensions of the columns on the two sides of cut $j$, ordered by size. Write

```math
W=\sum_{j=1}^{m-1}d_j,\qquad
k=\left\lfloor2\log_2(1/\beta)\right\rfloor,\qquad
W_{>k}=\sum_{j:d_j>k}d_j.
```

For fixed bias and sufficiently large $h$, uniformly over layouts,

```math
c_\beta W_{>k}\le C_\beta\le W,\qquad c_\beta>0. \qquad (1)
```

The cutoff is sharp for a bound charging every cut above it. For each $`1\le d\le k`$, a gap of arbitrary length with smaller span dimension $d$ can cost zero across that gap. In particular $`C_\beta=\Theta_\beta(W)`$ on **every** growing-rank layout exactly when $`\beta>1/\sqrt2`$. At lower bias this order still holds whenever $`W_{>k}=\Omega(W)`$.

### Equal inputs and changed layouts

Take $`m=2h+g`$, one common array of independent flags, the same field basis of size $`b=h`$, offset and mask law. Write $E$ for the ordered basis and $`0^g`$ for $g$ zero columns with ordinary fair input bits. The following costs hold even for varying bias if $`\log(1/\beta)=o(h)`$.

| Layout | Sum of smaller span dimensions | Information cost |
|---|---|---|
| One run $`E,0^{h+g}`$ | $`\lfloor h^2/4\rfloor`$ | $`\Theta(\beta^2 h^2)`$ |
| Two runs $`E,0^g,E`$ | $`h(h+g)`$ | $`\Theta(\beta^2 h(h+g))`$ |
| Each basis vector twice consecutively, then $`0^g`$ | $`\Theta(h^2)`$ | $`\Theta(\beta^2 h^2)`$ |

All field totals are uniform. The single run changes the public linear map. The third layout controls even for multiplicity, since a permutation of the same flagged sites converts it to the second with exactly the same field total under this coupling. In the second layout the profile goes from one to $`h-1`$, has $`g+1`$ cuts of dimension $h$, then descends. Each layout has at least the triangular profile on the cuts immediately after the first $`h-1`$ distinct basis columns. Thus $`g/h\to\infty`$ gives unbounded separation. Two adjacent runs have only a constant factor change.

## A common collection site

Use the first site at which the prefix dimension including that site reaches or exceeds the remaining suffix dimension. The dimensions move monotonically in opposite directions. Toward this site from either end, each edge need only carry the partial field total in a public basis of the smaller span. This takes $`d_j`$ bits, including zero on unused edges. A reversible implementation can retain local inputs and work. Compute the requested bit at the meeting site and answer zero elsewhere. Since each charge is at most the message entropy, this proves the upper bound in (1).

For small bias use the [coherent return](../../branches/the-entropy-of-the-messages-after-a-cubic-challenge.md#a-coherent-return-attains-the-order) from **both** ends. Share the input-independent control $`\sqrt{1-t}\lvert0^m\rangle+\sqrt t\lvert1^m\rangle`$ with $`t=(1-\sqrt{1-\beta^2})/2`$. On branch zero send vacuum. On branch one collect the partial totals, apply the requested sign as a phase at the meeting site, and reverse every collection step and send. The edge register can be extended reversibly into the next span since each incoming span is contained in the enlarged one. Keep each control local. The product of local Pauli $X$ outcomes has expectation $`2\sqrt{t(1-t)}(-1)^{a(x^3)}`$ for each input and question. Each transmitted marginal is a mixture because the controls distinguish the branches. The active register has at most $`2^{d_j}`$ values even on return. This gives

```math
C_\beta\le 2\sum_{j:d_j>0}\big(H_2(t)+t d_j\big). \qquad (2)
```

Here $`H_2`$ is binary entropy. Each active edge uses at most $`d_j+1`$ physical qubits per direction regardless of bias. In the three layouts, $W$ divided by the number of positive cuts is of order $h$, so (2) gives the claimed upper orders.

## Overlapping spans and large dimensions

Fix a cut, suppress its index, and let $`U,V`$ be its spans in increasing dimension order. Write $`l=\dim(U\cap V)`$. At mask $a$ the only nonlocal exponent is the binary bilinear form $`a(uv(u+v))`$ on their two totals. Denote its rank by $`r_a`$. Pullback along both surjective maps from the raw site bits preserves this rank. Even if the spans intersect, the two strings of flags are independent.

For each nonzero $`u\in U`$ the map $`v\mapsto uv(u+v)`$ on $V$ is binary linear with kernel consisting of zero and, only if present, $u$. Thus its image is annihilated with probability $`2^{-D}`$ or $`2^{1-D}`$ respectively. Counting the expected kernel size gives

```math
\mathbb E_a 2^{d-r_a}
=1+(2^d+2^l-2)2^{-D}\le3. \qquad (3)
```

Apply [family 885, equation (2)](../../branches/information-received-after-a-late-cubic-parity-challenge.md#a-cut-of-binary-rank) to the actual protocol at that cut, with conditional correlation $`\alpha_a`$ and $`s=\mathbb E_a\alpha_a^2\ge\beta^2`$. This step uses the archived distributional information theorem, including its channel simulation and low-degree norm estimate. Jensen with mask weights proportional to $`\alpha_a^2`$ gives $`\mathbb E_a[(d-r_a)\alpha_a^2]\le s\log_2(3/s)`$. Concavity of binary entropy now gives, writing $`C_j`$ for that protocol's mask-averaged charge on the cut,

```math
C_j\ge\frac{s}{8}(d-\log_2(3/s))-\frac12 H_2(s/4)
\ge\frac{\beta^2}{8}\left(d-\log_2(12e/\beta^4)\right)_+. \qquad (4)
```

For the last step use nonnegativity, $`H_2(y)\le y\log_2(e/y)`$, and monotonicity after truncation. Summing (4) proves the three lower orders since the subtracted term per positive cut is $`o(h)`$ in the stated regime.

## A bound that detects small dimensions

A separate exponential moment catches every integer dimension above $k$. At a fixed mask put $`\delta_a=2^{-r_a/2}`$. Then

```math
C_j\ge\frac{(\beta-\mathbb E_a\delta_a)_+^2}{2\ln 2}. \qquad (5)
```

To prove this, take $`c`$ strictly above the charge at that mask. Simulate the two sides' aggregate answer channel on $n$ copies with $`q\le cn`$ qubits, to any fixed positive marginal tolerance for sufficiently large $n$, as in [family 885, simulation and equation (3)](../../branches/information-received-after-a-late-cubic-parity-challenge.md#a-cut-of-binary-rank). The underlying [Touchette v1, Theorem 2](https://arxiv.org/pdf/1404.3733v1#page=16) concerns amortized channel simulation at positive tolerance. It does not require that this protocol compute the parity without error. Measuring input references in the computational basis gives independent inputs with possibly correlated correctness signs $`Z_i`$. The archived factorization gives for every subset $J$

```math
\left|\mathbb E\prod_{i\in J} Z_i\right|\le2^q\delta_a^{|J|}.
```

For $`u\ge0`$, expand the product of $`\cosh u+Z_i\sinh u`$. All subset coefficients are nonnegative. With $`\mu=n^{-1}\sum_i\mathbb E Z_i`$, Jensen and this expansion give

```math
\exp(nu\mu)\le\mathbb E\exp\left(u\sum_i Z_i\right)
\le2^q(\cosh u+\delta_a\sinh u)^n
\le2^q\exp(nu\delta_a+nu^2/2).
```

The last logarithmic moment has derivative $`\delta_a`$ at zero and second derivative the variance of a tilted sign, at most one. Thus $`c\ln 2\ge u(\mu-\delta_a)-u^2/2`$. The tolerance can be arbitrarily small so $`\mu`$ can approach $`\alpha_a`$. Optimize at $`u=(\alpha_a-\delta_a)_+`$, let $c$ decrease to the charge, and use convexity over masks to obtain (5). Compare the noncommunicating XOR product in [Cleve et al. v2, Theorem 1](https://arxiv.org/pdf/quant-ph/0608146v2#page=4). Its product rule alone does not account for a simulator exchanging messages.

By (3) and Cauchy–Schwarz,

```math
\mathbb E_a\delta_a\le\sqrt{2^{-d}+2^{1-D}}.
```

Since $`D\ge h/2`$, for fixed bias and $`d>k`$ this stays uniformly below $`\beta`$ once $h$ is large enough. Use (5) up to twice the logarithmic subtraction in (4) and (4) above that constant. This proves (1).

## Why the cutoff cannot be lowered

Take two contiguous blocks of $d$ and $`h-d`$ independent columns separated by $g$ zero sites. Collect each block internally. The residual cross exponent on the two summaries is a sum of at most $d$ products of one bit from each side, by binary matrix factorization. Compute local signs directly. For each product $`xy`$ use a separate Bell pair with left observable $Z$ or $X$ according to $x$, and right observable $`(Z+(-1)^y X)/\sqrt2`$. Each correlation is $`(-1)^{xy}/\sqrt2`$, the [CHSH strategy in Cleve et al. v2, Section 3.1](https://arxiv.org/pdf/quant-ph/0404076v2#page=4). Multiplying replies gives bias at least $`2^{-d/2}`$, with no crossing of the gap. The total internal cost is $`O(h^2)`$. For $`1\le d\le k`$ and $`g/h^2\to\infty`$ this is $`o(W)`$. The same argument applies to one isolated gap between two internally collected spans of arbitrary overlap.

The remaining issue at lower bias is simultaneous avoidance of several low-dimensional gaps. Separate cut strategies need not give one protocol. A distinct test would place one isolated independent bit at each end of a high-rank block and require bias strictly between $`1/2`$ and $`1/\sqrt2`$.

## Evidence

Run `python3.13 -B metrics/information-dec20/i20-timing.py`. The [exact check](i20-timing.py) covers 125,868 mask-cut combinations over four binary fields, including every four-column layout in widths two and three. It checks (3), the collection site, the layout sums and the Bell sign calculation. It does not simulate channel compression.

[Timing.tilt](i20-timing.lean) checks the subset-moment expansion for arbitrary finite weights and real arrays. It takes the moment inequalities as hypotheses. The pinned Lean 4.19.0 build at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. With the matching Mathlib checkout on this host, run from the repository root

```sh
p="$PWD/metrics/information-dec20/i20-timing.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```

The other steps are handwritten. The simulation, factorization and large-dimension information bound are reused from family 885. These are author checks. Independent review and literature priority remain open. No historical class obligation changes.
