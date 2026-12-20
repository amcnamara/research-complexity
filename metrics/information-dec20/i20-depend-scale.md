# The least log reverse moment has order of the sign error exponent

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Starting interval](i20-depend-typical.md) at `9b94cee65` · [fixed orientations](i20-depend-orientation.md) at `dbcc5b19e`, [independently checked](i20-check-orientation.md) at `08ed8bf3b`. Author derivation with partial formal checks. Independent review of this result and priority are open. Class obligations are unchanged.

## Result

Suppose $`\log r=o(t)`$ and $`t=o(r)`$. On $r$ binary triples, consider all positive targets $P$ satisfying

1. At each block and every exterior the minimum conditional atom is at least $`s=1/28`$. The absolute difference between even and odd sums of log conditional probabilities is at least $`d=\log(25/16)`$.
2. Under $P$, the probability that **any** of those contrasts has the wrong sign is at most $`e^{-t}`$. Choose one sign per block before sampling. Relabel to make each preferred sign positive.

For $`C(P,Q)=\sum_x P(x)^2/Q(x)`$ and $`B(P,Q)=\max_x P(x)/Q(x)`$, the sharp orders are

```math
\inf_{P,Q}\log C(P,Q)=\Theta(t),\qquad \inf_{P,Q}\log B(P,Q)=\Theta(t).
```

These orders hold both when $Q$ must be uniform and when it may be any single pairwise Gibbs law on all visible bits, including arbitrary cross-block edges. No hidden variables or mixture choices are available to the proposal. A zero proposal atom gives infinite cost. All logs are natural. No separate mixed-interaction bound is imposed. The target is a fixed finite table, with no restriction on its description length or computational cost.

The previous channel gave $`O(\sqrt{rt})`$ in both upper bounds. Its independent output fluctuations can be suppressed by reweighting the **whole** output around one likely log weight. The resulting proposal remains uniform. The argument bounds the worst ratio above and the reverse moment below. The inequality $`C\le B`$ then gives both orders, without a claim about leading constants.

## Lower bounds

Write $`L=\log(1/s)`$ and leave $`m=\lfloor t/(2L)\rfloor`$ blocks free. Discard exteriors for which any completion has an incorrect orientation at a free block. Every completion has conditional probability at least $`s^m`$ by sequential conditioning, so discarded mass is at most $`s^{-m}e^{-t}\le e^{-t/2}`$.

**Arbitrary visible pairwise proposal.** On each retained section with positive proposal mass, apply the fixed-orientation theorem to the two conditional laws. The proposal stays pairwise after conditioning. Affinity on that section is at most $`e^{-cm}`$ for large $m$, with $`c\gt 0`$ from the [explicit constants](i20-depend-orientation.md#constants). Integrating with the geometric means of exterior masses and applying Cauchy–Schwarz gives affinity at most $`e^{-cm}+e^{-t/4}`$. Missing sections contribute zero. The reverse moment is at least the inverse squared affinity by Jensen, proving $`\log C=\Omega(t)`$.

**Direct local test against uniform.** Let $U$ be uniform on the free triples and $`F=\log P_z`$ on a retained section. Move each product marginal from uniform to $`1/8+h(-1)^{|x_i|}`$ with $`h=d/128`$, giving a product $V$. Every replacement increases expected $F$ by at least $`hd`$ since the orientation holds at all intermediate exteriors. Relative entropy $`D(V\Vert U)`$ is at most $`64mh^2`$ by the sum of the single-block chi-squared bounds. Thus

```math
D(U\Vert P_z)\ge D(V\Vert P_z)+m(hd-64h^2)\ge mhd/2.
```

This is the opposite direction to the needed divergence. But $F$ changes by at most $L$ on a block replacement. Couple $`P_z`$ sequentially to $U$, maximally coupling each successive conditional to a fresh uniform triple. Pinsker, the chain rule and Cauchy–Schwarz bound the expected number of mismatches by $`\sqrt{mD(P_z\Vert U)/2}`$. Consequently

```math
D(U\Vert P_z)+D(P_z\Vert U) =\mathbb E_{P_z}F-\mathbb E_U F \le L\sqrt{mD(P_z\Vert U)/2}.
```

This gives $`D(P_z\Vert U)\ge m h^2 d^2/(2L^2)`$. Integrate by the chain rule under the target and use $`\log C(P,Q)\ge D(P\Vert Q)`$ for uniform $Q$. The perturbation only needs sections of size proportional to $t$.

## An upper bound by damping the log weight

### Channel and choice of a likely value

Set $`a=5/3`$, $`b=11/3`$. A center letter designates one odd triple. Give each even triple raw weight $a$, the designated odd triple $b$, and each other odd triple one. The row sum is $`8a`$ and a uniform odd center gives mean raw weight $a$ at every output, because $`b+3=4a`$.

For a center word $j$, write $`F_j(x)=k\log a+m_j\log b`$ for the raw log weight. Here $k$ counts even triples of $x$ and $`m_j`$ counts matches to that center. Denote by $Y$ one letter's log weight under the normalized raw row. Its law gives probabilities $`1/2,11/40,9/40`$ to $`\log a,\log b,0`$. In particular $`\nu=\mathbb E Y\gt \log a`$, since the difference is the relative entropy of this nonuniform row from uniform.

Choose a common value $u$ of $`F_j`$ having maximal probability under its product row. There are at most $`(r+1)^2`$ count pairs, so its mass is at least $`(r+1)^{-2}`$. The value does not depend on the center. Hoeffding places every such mode at $`u=\nu r+o(r)`$, since for each fixed positive deviation per block, the whole tail has exponentially small probability.

Define

```math
\phi(f)=f-|f-u|/128,\qquad Z_*=\sum_x e^{\phi(F_j(x))},\qquad D_j(x)=e^{\phi(F_j(x))}/Z_* .
```

The same normalizer works for every center by translation. At the mode the penalty vanishes, so $`Z_*\ge (8a)^r/(r+1)^2`$. With $`H=512t`$ we have

```math
D_j\{|F_j-u|\gt H\}\le(r+1)^2 e^{-4t}.
```

This is the change that removes the square-root scale. It permits dependent outputs in $`D_j`$. It does not assert improved coding performance on a fixed memoryless channel.

### The target and its conditional constraints

Choose a list of $M$ centers, to be fixed below, and let $`m_*=\max_j m_j`$. For $`K=e^{u+H+2}`$ put

```math
\ell(k)=\left\lfloor\frac{\log K-k\log a}{\log b}\right\rfloor,\quad f(x)=k\log a+\min(m_*,\ell(k))\log b,\quad w(x)=e^{\phi(f(x))},\quad P(x)=w(x)/Z.
```

Here $`Z=\sum_x w(x)`$ and $`K\ge a^r`$ for large $r$. Since $`\phi`$ is increasing and no larger than the identity,

```math
w(x)\le K,\qquad w(x)\le \max_j e^{\phi(F_j(x))}\le \sum_j e^{\phi(F_j(x))}.
```

Before damping, every conditional row, up to a common factor, has even weights $a$ and odd weights in $`\{1,b\}`$. In fact let $`k_0,m_0`$ be the exterior even and best match counts. The even exponent of $b$ is $`\min(m_0,\ell(k_0+1))`$. Odd completions have best count $`m_0`$ or $`m_0+1`$ and cap $`\ell(k_0)`$. Since $`1\lt a\lt b`$, the cap changes by at most one and each odd exponent is the even exponent or one more. This includes ties.

If $j$ odd weights are enhanced, the raw contrast is $`4\log a-j\log b`$. For $`j\le1`$ it is at least $`\log(625/297)`$, and for $`j\ge2`$ it is at most $`-\log(1089/625)`$. Damping changes the correction across this row by at most $`\log(b)/128\lt 1/64`$. Pair the four even entries with the four odd entries to bound the contrast change by $`1/16`$. Since $`\log(1089/625)-1/16\gt \log(25/16)`$, the absolute gap survives and every sign is unchanged. Before damping the atom floor is at least $`1/(4a+4b)=3/64`$. Afterwards the floor is at least $`(3/64)e^{-1/64}\gt 1/28`$.

### Finding the list and normalizing

Set $`M=\lfloor e^{u-r\log a-H-4-4t}\rfloor`$, exponentially large because $`\nu\gt \log a`$. Sample centers independently with independent uniform odd letters. Choose a uniform index $j$ and draw from the **damped** law $`D_j`$. Require $`|F_j-u|\le H`$ and every competitor score strictly below $`u-H-4`$. Conditional on the sending center, index and output, each other center still gives that output expected raw weight $`a^r`$. Markov and a union bound give probability of competition at most $`(M-1)a^r e^{-u+H+4}\le e^{-4t}`$. Thus some fixed list has failure probability at most

```math
\epsilon=((r+1)^2+1)e^{-4t}.
```

Success identifies a unique index. Changing one triple changes every raw score by less than two. Hence at every successful output and all its one-triple variations, the same center wins and the cap is inactive. Every full conditional there has just one enhanced odd weight before damping and therefore positive contrast after damping.

On these outputs the target weight equals the damped sending weight. Summing over successful pairs without duplication gives $`(1-\epsilon) M Z_*\le Z\le M Z_*`$. The target probability of an output outside the successful set is at most $`2\epsilon\le e^{-t}`$ eventually because $`\log r=o(t)`$. Thus the simultaneous sign condition holds. With $Q$ uniform and the floor in $M$ costing at most a factor two,

```math
B(P,Q)\le\frac{2\cdot 8^r K}{M Z_*} \le 4(r+1)^2 e^{1028t+6}.
```

This proves the matching upper order. The list and the auxiliary sending law serve only to establish existence of the target. The proposal uses neither.

## Verification and prior steps

The rounded exponent and random list argument adapt the [earlier balanced channel](i20-depend-typical.md#a-balanced-channel-and-a-common-cap). The new choice of channel leaves room for a Lipschitz correction at ties. The competition estimate only uses the first moment for an independent competitor. [Altuğ and Wagner, Theorems 2.1 and 2.2, v1 (2012)](https://arxiv.org/pdf/1208.1924v1#page=3) study moderate deviations for a discrete memoryless channel with positive dispersion. The damped conditional output here is reweighted jointly at each length, so the fixed memoryless hypothesis does not apply.

Run from the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout as in the [previous checks](i20-depend-typical.md#verification-and-related-arguments).

```sh
python3.13 -B metrics/information-dec20/i20-depend-scale.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-scale.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

[Exact checks](i20-depend-scale.py) use 128th powers to compare damped probabilities without rounding. They cover 10,032 rows across all five counts of enhanced odds. Separate arithmetic tests at 400,000 and 800,000 triples use the multinomial mean type and rounded powers of two in the cap and list size. They check parameter feasibility without constructing the list. [Lean](i20-depend-scale.lean) verifies monotonicity, local correction oscillation, contrast slack, atom-floor transfer and the exponential tail penalty. Pinned Lean 4.19.0 at trust zero with prebuilt libraries reports only standard axioms. The remaining arguments are handwritten.
