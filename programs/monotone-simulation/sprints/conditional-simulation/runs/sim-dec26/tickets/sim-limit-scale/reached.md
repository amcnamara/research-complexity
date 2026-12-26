# Reading only the suffix on the reached prefix

## Cost convention

Use a finite law independent of the input. The input has $N$ bits. Charge binary AND and OR, including expansion of larger gates, and every unary NOT including input negations. Constants, wires, sharing and fan-out are free. Let $`\ell=\log_2 N`$ and fix $`C\gt0`$, $`A\ge1`$ and integer $`h\ge3`$. Use an integer cap $`0\le q\le C\ell`$ on the number of NOTs per draw. Write $T$ for their **inputs** in topological order. After replacing earlier NOT outputs by the complements of any earlier answers, each next input admits a positive unbounded-fan-in description of depth at most $h$. Count the total auxiliary description size over the entire frozen tree, including unreachable prefixes. Assume the sum of mean binary size and this mean total is at most $`N^A`$. A short draw can be padded analytically by constant tests, with no physical gates or added descriptions needed for the padding.

Take $`A'=\lceil2A\rceil+10`$ and discard to zero when the total cost exceeds $`V^{A'}`$ with $`N=\binom V2`$. This loses at most $`V^{-10}`$ in any probability. Below, use the truncated law. Fix every input outside a pool of $`L=\Theta(N)`$ positions by constants independent of the draw and of $p$. Take $p$ uniform on $`I=[5/32,3/16]`$ and the pool input $X$ product at bias $p$. Uniform fixed-bias estimates below apply also on $`I'=[1/8,1/4]`$.

Define

```math
M=(A\ell)^{h-1},\qquad b=\lfloor\log_2 M\rfloor,\qquad
a=\min(q,b),\quad m=2^a-1,\quad r=q-a,\qquad
G=m+M\sqrt r . \qquad (1)
```

In particular $`G=0`$ at $`q=0`$. The more precise cost below allows the suffix tree to use the prefix as a promise.

## An interval available before revealing live bits

Put $`w=\lceil(A'+20)\ell\rceil`$. Independently retain each position at rate $`1/4096`$ on the first mask and each survivor at rate $`1/(4096w)`$ on each of the next $`h-1`$ masks. A newly fixed position takes its value from $X$. Use all stages even on failure. Let $`\rho`$ record all masks and exposed bits. Final retention is independent across positions with rate

```math
\theta=4096^{-h}w^{-(h-1)},\qquad
\theta^{-1}=\Theta_h(M).
```

The constants here can be chosen independently of $`A\ge1`$. The size threshold for asymptotic estimates can depend on all fixed parameters.

Use [the adaptive switching code (14)](../sim-limit-adaptive/influence.md#switching-along-the-path) at `dc9018452b80c90e65647525126fa18dd97fe2f2`. The first $`h-1`$ masks simultaneously simplify the lower levels. At the first mask each bottom gate is a width-one DNF or CNF. At each later level list accepting paths for the children of an OR, or exclude rejecting paths for the children of an AND. Conditional on prior simplifications and exposures the widths are at most $w$. Each current gate has probability at most $`8\cdot32^{-w}`$ of failing to reach decision depth at most $w$ under its mask. A union bound over the original polynomially many gates gives failure $`O(N^{-6})`$. Thus before the last mask each frozen test has a fixed DNF or CNF of width at most $w$, with no term-count bound needed. Shorter paths and literals fit in the same representations.

Let $`P(X)`$ be the integer represented by the first $a$ answers, most significant first, zero for $`a=0`$. The first different answer uses the same positive test on ordered inputs, so $P$ increases weakly. Complete all live positions by zeros or ones to obtain $`\rho^-,\rho^+`$. Let

```math
\mathcal T_\rho=[P(\rho^-),P(\rho^+)]\cap\mathbb Z,\qquad
K=|\mathcal T_\rho| .
```

It contains all possible prefix values, and may include impossible ones. Define $`I_a`$ as the mean over the draw and $`p\in I`$ of the sum of probabilities that setting a single pool bit to zero or one changes $P$. Then

```math
\mathbb E K\le 1+\frac{\theta m}{(1-\theta)|I|}=O(1),
\qquad I_a\le m/|I| . \qquad (2)
```

Indeed for the product mean $`f(p)`$ of $P$ in a fixed draw, the mean spread at fixed $p$ equals $`f((1-\theta)p+\theta)-f((1-\theta)p)`$. Integrating this difference leaves at most $`\theta m`$ after changing variables, before the Jacobian. The sum of pivotal probabilities is bounded by $`f'(p)`$ by differentiation coordinate by coordinate, since every strict increase of the integer is at least one. Integrate again. Both estimates precede any conditioning on success or selection.

## Switching even a one-test suffix

For each $`t\in\mathcal T_\rho`$ start the canonical adaptive tree computing the remaining $r$ answers for that prefix, with no earlier query history. For a CNF use the complementary DNF and reverse the result. Let $H$ be the maximum live depth of these suffix trees over the interval. On a simplification failure use trees reading every live bit, and for $`r=0`$ always use $`H=0`$. For $`r\ge1`$,

```math
\mathbb E H=O(r),\qquad \mathbb E H^2=O(r^2),\qquad
\Pr_p(H\gt c_1\ell)=O(N^{-6}) . \qquad (3)
```

The last estimate holds at each $`p\in I'`$ per truncated draw. To see why the first two bounds depend on $r$ even for $`r=1`$, condition on every successful history of the first $`h-1`$ stages at fixed $p$. The final product mask has exactly the hypotheses of [the offset code (3)](../sim-limit-crossover/range.md#a-switching-code-with-a-signed-offset) at `cfe522e7296fa4286cb5f4fd6b0f24b4654a279d`. In particular the signed descriptions obtained from path expansions are selected before this last mask, and the **function** $P$ on this subcube is still increasing. For integers $`j\ge1`$ and $`B\ge0`$ the conditional probability of $`H\ge j`$ with $`K-1\le B`$ is at most

```math
(2B+1)4^r\sum_{i=j}^{j+w-1}32^{-i}.
```

The image $`\rho'`$ of the canonical path encoding only fixes previously live bits. The signed offset $`t-P((\rho')^-)`$ therefore lies in $`[-B,B]`$ and lets the decoder recover the selected tree without knowing the source restriction. No simultaneous favorable path at all initial prefixes is assumed.

Use $`B=2^j`$, restore unsuccessful histories and integrate. By (2) the resulting tail is $`O(N^{-6}+2^{-j}+4^r16^{-j})`$. Sum with weights one or $`2j-1`$ up to $L$, using the trivial bound through $`j=r`$. Failure contributes at most $`O(L^2N^{-6})`$ to the second moment. This proves both integrated estimates. With $`B=m`$ and $j$ a sufficiently large multiple of $`\ell`$, the conditional bound also proves the fixed-bias tail. For the canonical tree computing the first $a$ tests, the direct path bound uses $`4^a`$ in place of $`(2B+1)4^r`$, so the same fixed-bias tail holds.

## Pay for the tree that actually runs

Condition on $p$, the truncated draw and $`\rho`$. The live bits are independent at bias $p$. For each $`t\in\mathcal T_\rho`$ allow any decision tree $`B_t`$ on live bits, exact for the suffix **only on the fibre** $`P(X)=t`$. It must specify a finite tree on all completions. It may use the index $t$ but receives no live answers from a prefix computation. Elide repeated queries. Let $`J_{B_t}`$ be its actual length. Define

```math
j_*=\mathbb E_{p,\mathrm{draw},\rho}
 \min_{(B_t)} \mathbb E_{X\mid p,\mathrm{draw},\rho}
              J_{B_{P(X)}}(X),\qquad
F= I_a+\theta^{-1}\sqrt{j_*}. \qquad (4)
```

The finite minimum can be chosen measurably by tie-breaking among finitely many polynomials in $p$ on each fixed restriction. The canonical family is allowed. Hence $`j_*\le \mathbb E H=O(r)`$, including zero, and $`F=O_h(G)`$.

The minimizing tree can be deep on some inputs. On **each** index run the chosen tree for at most $H$ reads. If unfinished, restart the canonical suffix tree for that index at the original restriction, supplying any earlier answers from a cache. This is a valid tree for the fibre and uses at most $`2\min(J_{B_t},H)`$ distinct reads on every completion. Let $`J_t`$ be this new length, $`Q_t`$ the set read, and $`Z_t=\sum_{e\in Q_t}(X_e-p)`$. In particular $`\mathbb E J_{P(X)}\le2j_*`$. This uses the maximum depth after restriction, known before exposing the live bits. No query tree is required in the output circuit.

**Selection bias.** On two live bits take $`P=x_1+x_2`$, and a single remaining answer $`x_1`$. A minimum tree reads $`x_1`$ only on the middle fibre. There its mean squared centered answer is $`(p^2+(1-p)^2)/2`$, strictly above $`p(1-p)`$ when $`p\ne1/2`$. Thus even for a minimizing family the selected second moment can exceed the variance per bit times the selected mean length.

**Exponential bound.** For any fixed index in the conditioning above and all real $l$,

```math
\mathbb E_\rho\exp(lZ_t-l^2 J_t)\le1 .
```

Here $`\mathbb E_\rho`$ averages **all** product completions, whether or not $`P=t`$. At any new query let $`Y=X_e-p`$. For $`|l|\le1`$ use $`\exp(lY)\le1+lY+l^2`$ from the exponential remainder on $`[-1,1]`$. The next answer is centered in this history and $`1+l^2\le\exp(l^2)`$. For $`|l|\gt1`$ simply use $`lY\le l^2`$. Induction on the tree proves the bound. Correctness away from the fibre has no role.

Pointwise $`l|Z_{P(X)}|-l^2 J_{P(X)}`$ is bounded above by the sum over all $K$ indices and both signs of $`\exp(\pm l Z_t-l^2J_t)`$, using $`u\le\exp u`$ on the chosen term. Thus, averaging twice and optimizing over $l$,

```math
\begin{aligned}
l\,\mathbb E|Z_{P(X)}|&\le l^2\mathbb E J_{P(X)}+2\mathbb E K,\\[0pt]
(\mathbb E|Z_{P(X)}|)^2&\le8\,\mathbb E K\,\mathbb E J_{P(X)}
=O(j_*) .
\end{aligned}\qquad (5)
```

Length zero gives zero directly. The penalty inside the exponential uses the length at that same leaf and index. This is what lets the first term on the right charge just the selected length. A bound on the sum of the expected lengths over all indices would miss the promise saving.

## Marking and the signed estimate

Use the [prefix-pivot correction (5)](../sim-limit-crossover/marked.md#conditional-bias-and-a-replacement-for-the-read-set) with the restarted trees above. Put

```math
\begin{aligned}
U&=\{e\text{ live}:P(X^{e=0})\ne P(X^{e=1})\},\\[0pt]
Q&=U\cup Q_{P(X)},\qquad
b_e=\Pr(e\in Q\mid X,p,\mathrm{draw})/\theta .
\end{aligned}
```

Here $`X^{e=i}`$ sets a bit to $i$. Each weight lies in $`[0,1]`$. For each fixed mask a fixed position is absent. At a live bit where the prefix changes, membership is forced in both settings. If the prefix stays the same, **both** settings belong to its fibre. They run the same tree through the decision to query this bit or stop, and a change of suffix forces that query. Consequently membership is invariant under flipping the bit itself, and a full transcript pivot has $`b_e=1`$. These conclusions include restarts. The combined set need not be a stopped process.

From (3), the prefix pivot set being contained in the canonical prefix reads, and the deterministic $2H$ bound on the restarted suffix,

```math
\Pr_p(|Q|\gt c_2\ell)=O(N^{-6}),\qquad
\mathbb E_p|Q|=O(\ell) \qquad (p\in I'). \qquad (6)
```

These estimates hold per truncated draw, with the threshold constant allowed to depend on the fixed parameters. On the smaller integrated interval $`\mathbb E|U|=\theta I_a`$ by independence. Thus $`\mathbb E\sum_e b_e\le I_a+2j_*/\theta`$.

For any response $`|Y(X)|\le1`$ independent of the masks given $`X,p`$ and the draw, denote its difference across the two bit settings by $`\Delta_eY`$. Pairing these settings gives

```math
\theta p(1-p)\,\mathbb E_p\sum_e b_e\Delta_eY
=\mathbb E_p\left[Y(X)\sum_{e\in Q}(X_e-p)\right].
```

Adding $U$ changes the centered sum by at most $`|U|`$. Take absolute values at fixed bias and draw, then average using (5). This proves

```math
\mathbb E_{p,\mathrm{draw}}
  \left|\mathbb E_{X\mid p,\mathrm{draw}}\sum_e b_e\Delta_eY\right|
 \le O(F)\le O_h(G). \qquad (7)
```

In particular neither (4) nor (7) has an added constant cost at zero suffix length.

## Checks

[Reached.lean](Reached.lean) checks the elementary exponential inequality and the stopped tree induction, the two-sign finite selection inequality and optimization including zero. All six printed axiom sets use only propext, Classical.choice and Quot.sound under Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero with warnings as errors.

[reached.py](reached.py) uses exact probabilities on four-bit product cubes. It minimizes on the promised fibres and uses minimum-depth full trees as a finite surrogate for the canonical fallback. In 6,480 subcube tests it found 4,425 fibre costs strictly below those of the fallback on that fibre, 222 failures of the variance shortcut, and checked 40,960 toggles. It probes all earlier restart cutoffs too, with 10,532 restarts and 2,401 reused reads. The general switching, circuit semantics and masking arguments are hand proofs.
