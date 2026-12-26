# Where must the original order change?

Use [the layers and ranks (1)–(3)](order.md) and [the placements for (7)](transfer.md). There is a second sufficient test. It can ignore the size of a large jump and can improve the width when the selected layers are far apart. Its converse concerns **distinct positions** at which the global rank changes, even if it can skip many ranks at once.

## Two small intervals around a reference

Use any fixed ignored order and a proposed width $`\ell\le m+1`$. At graph $G$ and weight $w$, put $`t=w-c-|G|`$. Use the following loss according to its label.

```math
\begin{aligned}
L_w(G)&=\min(k_w,r_G(t+\ell-1)-r_G(t-1)) &&\text{on a no},\\[0pt]
L_w(G)&=\min(k_w,r_G(t+1)-r_G(t-\ell+1)) &&\text{on a yes},\\[0pt]
A_y&=\max_{G:\,y(G)=y}\sum_{w\in I} L_w(G).
\end{aligned} \qquad (15)
```

Here $`m\le Q`$, and even a shift by $`Q+1`$ in either direction fits because the active length is at most $`3n/16`$ and $`Q\le n/16`$. In the positive conclusion of (7) and in its price one may replace $`\Gamma`$ by

```math
\Gamma'=jh-R-j\min(A_0,A_1). \qquad (16)
```

It suffices to maximize over the graphs arising as the corresponding stages on the requested band. The old and new tests are alternatives. The new one includes a possible extra end charge.

**Proof.** Shift a reference before summing. For the no bound use the lower pivot weight in [the actual tests (10)](transfer.md#the-price-of-restoring-comparability). Change the even reference of each no to $`E_w(r_G(t-1))`$, leaving yes references unchanged. Write $E'$ for these even counts and $O'$ for the odd counts at the actual placements. Then

```math
O'(Y_i)\ge E'(Y_i)+1,\qquad
O'(N_i)\le E'(N_i)+L_w(N_i),\qquad
E'(N_i)\le E'(Y_{i+1}).
```

Indeed the no odd tests move up by at most $`\ell-1`$ positions, the even ones down by one. Both counts agreed at the reference, and by unit slope their combined difference is at most the rank increase over the interval. It is also at most $`k_w`$, the maximum possible odd count. The transition now compares identical ignored prefixes.

For the yes bound use the upper pivot weight and move just the yes even references up one position. Again the transition is free. Now $`O'(N_i)\le E'(N_i)`$ and $`O'(Y_i)+L_w(Y_i)\ge E'(Y_i)+1`$. At the original yes reference the odd count exceeded the even by one. The lost difference is bounded both by the interval increase and by $`k_w`$ since $`E'(Y_i)\le k_w-1`$.

Telescope at each layer separately. Write $`G_i^0=N_i`$, $`G_i^1=Y_i`$. For either choice $b$ the actual odd gap at this layer obeys

```math
\sum_i (O'(Y_i)-O'(N_i))
\ \ge\ j-(k_w-1)-\sum_i L_w(G_i^b). \qquad (17)
```

Summing over the layers, taking the better side and using [the original averaging and rounding](transfer.md#one-circuit-independent-of-the-input) proves (16).

## Sparse layers and large jumps

Write $`\rho_I(\ell)`$ for the largest count of selected weights among any $`\ell`$ consecutive integers, $`k=\max_w k_w`$ and $`d_G(a)=r_G(a+1)-r_G(a)`$. For fixed graph and label each step lies in at most $`\rho_I(\ell)`$ intervals of (15). Thus

```math
A_y\le \rho_I(\ell)
\max_{G:\,y(G)=y}\sum_{a=0}^{D-1}\min(k,d_G(a))
\ \le\ \rho_I(\ell)\min(D_y,kJ_y), \qquad (18)
```

where $`J_y`$ is the maximum number of distinct positive steps on one such graph. The first bound follows by splitting a truncated interval increase into the sum of truncated steps, then exchanging the sums. For instance, at two runs per layer with two placements, $`2\rho_I(\ell)\min(\Delta,2J_0,2J_1)\lt h`$ suffices. Even a few jumps of unbounded size cost only two per affected layer. If every pair of selected weights differs by at least $`\ell`$, the overlap factor is one.

## One law works at every layer

For a converse take a target $g$ with both labels on the given band. Suppose its minimum positive size on this band exceeds $`Ts+T(T-1)`$, where $`0\lt\eta\le1`$ and $`T=\lceil 8(m+1)/\eta^2\rceil`$. The contrapositive of the rounding proof gives **one** law on yes/no pairs against which every positive test of size at most $s$ has expected gap less than $`\eta`$. Otherwise the rounding with advantage $`\eta`$ works for every reweighting.

Draw independent pairs from that law, take a uniform stage, and let $`\mu_b`$ be the law of its graph $`G_i^b`$. These laws involve no selected layer, ignored order, branch words or circuit of size at most $s$. For either choice of label and any layer separately, condition on all pairs outside the pivot. Each actual odd test costs at most $s$ and its pins are independent of the pivot. Thus the expectation on the left of (17) is at most $`jk_w\eta`$. Consequently

```math
\begin{aligned}
\mathbb E_{\mu_b} L_w(G)&\ge 1-(k_w-1)/j-k_w\eta,\\[0pt]
\Pr_{\mu_b}[L_w(G)\gt0]&\ge 1/k_w-(k_w-1)/(jk_w)-\eta .
\end{aligned}\qquad (19)
```

Both marginal laws come from the same tuple and stage distribution. The individual witnesses may differ. For fixed circuit, cylinder and ignored order, let $`\bar k=1+R/h`$. Sum the first inequality, then sum the second using $`\sum_w1/k_w\ge h/\bar k`$. With (18) and its analogue counting hit intervals, for **each** label we obtain

```math
\begin{aligned}
\rho_I(\ell)D_b&\ge h-R/j-\eta(h+R),\\[0pt]
\rho_I(\ell)J_b&\ge h(1/\bar k-1/j-\eta).
\end{aligned}\qquad (20)
```

A witness for the second line is one graph whose chain has that many distinct changes after division by the overlap. The maxima in the two lines need not use the same graph. If $`k_w\le k\le j/2`$ and $`\eta j\le1/3`$, each layer is hit with probability at least $`1/(3k)`$. Even one fixed list of $`O(k\log(h+1))`$ graphs per label can then hit all the layers, by independent sampling and a union bound.

## A quantitative control

For this paragraph use the **separate** [sparse matching input (4)](https://github.com/amcnamara/research-complexity/blob/b03f74276f81e6e1d1985d2787419d966db3a1df/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/caps.md#ignored-inputs-with-the-source-exponent-fixed-first). The pinned [Cslib Frontier statement](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L92-L107) concerns all pairs on subgraphs of the given host. Reading just its actual edges suffices, as explained in [the external input audit](https://github.com/amcnamara/research-complexity/blob/b03f74276f81e6e1d1985d2787419d966db3a1df/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-padding/caps.md#external-inputs). I checked the pinned theorem statement, without repeating that build. Assume the resulting positive lower bound $`2^{\lambda r}`$ on $`r\le m\le3r`$ flags and polynomial ordinary size at side $r$. This applies with no ordinary assumption on K3.

At signed size $`s\le n^B`$, $`B\ge1`$, take
```math
r=\left\lceil(B+20)\log_2(n)/\lambda\right\rceil,\qquad
j=\left\lfloor n/(4096(m+1))\right\rfloor,\qquad
\ell=m+1,\qquad\eta=n^{-3}.
```
The ordinary size is polylogarithmic in $n$ and $`2\sqrt{j(m+1)}\le\sqrt n/32`$, so (6) holds. Now $`T\le n^7`$ eventually and the lower bound exceeds the required price. With $`\bar k\le j/2`$ and $`\eta j\le1/3`$, (20) forces

```math
\Delta\ge\frac{h}{3\rho_I(m+1)},\qquad
\min(J_0,J_1)\ge\frac{h}{3\bar k\,\rho_I(m+1)}. \qquad (21)
```

For $`\bar k\le k`$ with fixed $k$, this needs $`\Omega_{B,k}(h/\log n)`$ distinct jumps for each label, and $`\Omega_k(h)`$ when selected weights are separated by at least $`m+1`$. In particular $`h/M=O_B(\log n)`$ whenever the premise of (21) holds. It leaves the entire range of slowly growing ratios open. The upper extraction is independent of this external input.

## Checks

[Drift.lean](Drift.lean) proves both truncations, the list telescope with variable losses, a weighted overlap lemma given the bound per step, and the inequality for splitting a truncated sum. Lean 4.19.0 at trust zero uses just `propext` and `Quot.sound`. [drift.py](drift.py) uses [the score counts](order.py) and [the two-copy example](transfer.py). It checked 268,800 tracks, 262,080 telescopes, 42,474 truncations and 31,486 tight inequalities. In 873 parameter choices including direction, (16) certified positivity while (7) did not. The interpretation as circuits, law argument and asymptotics are hand proofs.

```sh
dir=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-band-interior
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$dir/Drift.lean")
python3 -B "$dir/drift.py"
node graph/github_math.cjs "$dir/drift.md"
```
