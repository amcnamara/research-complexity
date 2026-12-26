# When the challenger can see the word

Fix one order and weight, a nonempty set $U$ of true words and any pool of admissible pairs $e$ of a signed entry and a finite menu. All pairs use [the same physical layout](projection.md#two-uses-of-the-same-layout), reject every false layout at $`q=w+g`$ and have common polynomial size bounds $S$ and $P$ for the entry and the number of guesses. Take

```math
 m=g+s,\quad s=\Theta(g),\quad \alpha=2^{-Ag},\quad \delta=N^{-C},
 \qquad
 f_e(x,I)=\mathbb E_T F^e_x(I\cup T),\quad |I|\le m .
 \qquad (9)
```

Here $`T\sim\mathrm{Ber}(\alpha)^{\otimes r}`$ is fresh, and $`F^e`$ includes the entire [Boolean copy (40)](https://github.com/amcnamara/research-complexity/blob/bbc1b946bba2266159a494c572346b8e4778f8cf/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-adversarial/cover.md#test). The decision is about existence of one witness after the **law** is supplied, before sampling a word, challenge, copy randomness or mask. The entry evaluates the usual rails and may have different accepting proofs for different inputs. It gets no new wire for the law or challenge.

Consider the requirement $`\forall\pi\ \exists e:\mathbb E_\pi f_e\ge\delta`$ for varying classes of laws on $`(x,I)`$. Up to polynomial factors in the mean, the following pairs of tests coincide **even for a fixed pool**, at the same erasure rate and entry price.

| Laws being tested | Equivalent smaller class | Information available to the challenger |
|---|---|---|
| All products $`\mu\otimes\nu`$ | For every word law $`\mu`$ and one constant challenge | Knows the word law, draws independently of the word |
| All joint laws | For every word law $`\mu`$ and one deterministic function $`I(x)`$ | Can use the realised word, before fresh randomness |

Both reductions allow the response to be tailored to the supplied law. Moving a minimum over challenges inside the word average for a *fixed* entry would give a different quantifier order. The [whole-weight example](pool.md) separates the two rows, even after polynomially many charged ORs. [Across orders](projection.md) the second row follows from the first with redesign.

## Reducing a challenge distribution to one set

For $`m\ge1`$, put

```math
 n=\lceil\log_2(2/\delta)\rceil,\qquad
 b=\alpha/n,\qquad \kappa=16m/b.
 \qquad (10)
```

For every challenge law $`\nu`$ there is a set $J$ of size at most $m$ such that for **every** function $`F:2^{[r]}\to[0,1]`$, with $`f(I)=\mathbb E_T F(I\cup T)`$,

```math
 \mathbb E_{I\sim\nu} f(I)
 \ge \frac{f(J)-\delta/2}{2\kappa^m}.
 \qquad (11)
```

In particular $J$ is independent of the entry. It need not belong to the support, which is why the availability of **all sizes through** $m$ matters. Monotonicity of $F$ is unnecessary.

Maximize $`\kappa^{|J|}\Pr_\nu[J\subseteq I]`$. This is at least one by the empty choice. Write $`j=|J|`$. The event $`J\subseteq I`$ has mass at least $`\kappa^{-j}`$. Conditional on it, let $`R=I\setminus J`$ have law $`\rho`$. For every set $D$ disjoint from $J$, comparing with $`J\cup D`$ gives

```math
 \Pr_\rho[D\subseteq R]\le\kappa^{-|D|}.
 \qquad (12)
```

Use the complement of $J$ as the remaining ground set. For $`0\lt u\le1`$ and a subset $W$ put

```math
 Z_u(W)=\mathbb E_{R\sim\rho}\frac{[R\subseteq W]}{u^{|R|}}.
 \qquad (13)
```

At rate $u$ this is the density of a mask with an independent $R$ forced into it relative to the fresh mask alone. Indeed for fixed $R$, forcing it is the same in law as conditioning on containing $R$. Thus the conditional contribution in (11), before multiplication by its mass, equals $`\mathbb E_T[Z_\alpha(T)F(J\cup T)]`$. We use $T$ restricted to the remaining ground set in this identity. Simply finding some $R$ inside a typical mask would give no lower bound on its weight. This density is the planted likelihood ratio of [Mossel, Niles-Weed, Sun and Zadik, Section 2.2 (5)](https://arxiv.org/pdf/2209.11347v2#page=3). We need a lower tail estimate uniform over payoffs.

For a rate-$`b`$ product set $W$, $`\mathbb E Z_b(W)=1`$. Independent $`R,R'\sim\rho`$ give

```math
 \begin{aligned}
 \mathbb E Z_b(W)^2
 &=\mathbb E_{R,R'} b^{-|R\cap R'|}\\[0pt]
 &=\mathbb E_R\sum_{D\subseteq R}(b^{-1}-1)^{|D|}
               \Pr[D\subseteq R']\\[0pt]
 &\le (1+1/(b\kappa))^m\le e^{1/16}\le 16/15 .
 \end{aligned}
 \qquad (14)
```

The first line divides the probability of containing the union by the two individual probabilities. The second expands the product over the intersection. The last uses (12) and $`e^z\le1/(1-z)`$ for $`0\le z\lt1`$. Hence $`\Pr[Z_b(W)\lt1/2]\le4/15\lt1/2`$ by the variance bound.

Draw $n$ independent copies of $W$. Their union has product rate $`1-(1-b)^n\le\alpha`$, so enlarge it to $T$ by adding each missing element independently with probability $`1-(1-\alpha)/(1-b)^n`$ if $`b\lt1`$, doing nothing if $`b=1`$. Except with probability at most $`2^{-n}\le\delta/2`$, one copy has density at least $`1/2`$. On this event, termwise in (13),

```math
 Z_\alpha(T)\ge n^{-(m-j)}Z_b(W)
 \ge 1/(2n^{m-j}).
 \qquad (15)
```

This uses $`|R|\le m-j`$ and $`b/\alpha=1/n`$. Since $`F\le1`$, subtract at most $`\delta/2`$ from $`f(J)`$ for the exceptional masks. Multiply by $`\kappa^{-j}/(2n^{m-j})`$ and use $`\kappa\ge n`$ to prove (11) when its numerator is positive. Otherwise (11) is immediate.

For products take the same $J$ at every word. For joint laws take $`J(x)`$ from the conditional law at $x$, arbitrarily at null words. The respective smaller tests return **one** entry attaining mean at least $`\delta`$ against these choices. Apply (11) to its actual acceptance function at each word and average. The mean against the original law is at least

```math
 \Delta=\frac{\delta}{4\kappa^m},\qquad
 \log_2(\delta/\Delta)=Agm+O(g\log g)=O(\log N).
 \qquad (16)
```

No erasure rate changed. The reverse implications follow by inclusion without any loss. The [example with a fixed menu](pool.md#cost-of-replacing-a-random-challenge-by-one-set) shows a leading loss of $`Agm`$ in the logarithm can be necessary at the single-entry price when the starting mean is constant.

## Combining sound entries

Suppose every **joint** law has a response with mean at least $`\epsilon`$, for example $`\epsilon=\delta`$ directly or $`\epsilon=\Delta`$ from (16). Consider all pairs in $`U\times\{I:|I|\le m\}`$. Use the uniform law on the remaining pairs. At least an $`\epsilon/2`$ fraction of them have value at least $`\epsilon/2`$ for the returned entry, since values are at most one. Delete those pairs and repeat. At most

```math
 L=\lceil 2(2r+1)/\epsilon\rceil
 \qquad (17)
```

entries suffice because $`4^r e^{-L\epsilon/2}\lt1`$. This use of a law on the remaining relation is precisely the step that product laws alone do not justify.

Feed the **same** input rails to all these entries. OR their outputs and take the union of their menus. The price is at most $`LS+L-1`$ binary and unary gates with all signs charged, plus at most $`LP`$ guesses with their $`O(r+\log r)`$ bits per description if stored. Constants, fan-out and wires are free. All constituent entries reject every required false layout independently of any guess, so the OR preserves soundness even when another entry supplied the guess. For each covered pair a good constituent had some guess of conditional mean at least $`\epsilon/2`$. Under the uniform union this guess still occurs with probability at least $`1/(LP)`$, and its copy of the OR dominates the constituent for every mask and placement. Hence the single combined pair has

```math
 \forall x\in U,\quad \forall |I|\le m,\qquad f_{\rm combined}(x,I)\ge\epsilon/(2LP).
 \qquad (18)
```

If the entire pool has only $`L_0`$ entries, even product point masses on pairs suffice. OR the pool and pay $`L_0 S+L_0-1`$ gates and $`L_0 P`$ guesses. The same argument gives $`\delta/(L_0 P)`$ on every pair. Likewise product supply gives mean at least $`\delta/h`$ against any mixture of $h$ product laws by responding to a heaviest component. In particular this works for a challenge that sees a polynomial-valued statistic of the word and then randomizes independently given that statistic. The separating example needs many possible responses and correlations.

This covering step is a finite game argument of the kind in [Lipton and Young, Section 3.1, Theorem 3](https://arxiv.org/pdf/cs/0205035#page=3). The rail and menu accounting in (18) implements the list. There is no need to sample an entry on seeing $x$. Neither success on the same fresh masks for all $I$ nor advance selection of proofs is required. The pool itself need not be closed under OR. Equation (18) is for its paid enlargement. For linear slack [the single-order conversion (7)–(12)](https://github.com/amcnamara/research-complexity/blob/3015df3b7da373bc6068a767b588d880c5a05840/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-random/transfer.md) now applies directly. This step uses the cited spread and partition argument. The independent two-order proof in [projection.md](projection.md) bypasses it.

Conversely a common population of fraction $`\lambda`$ with pointwise bound $`\delta`$ on **every remaining word subfamily** gives at most $`\lceil(r+1)/\lambda\rceil`$ entries by deleting populations. The same OR and menu accounting then gives a simultaneous pointwise bound for their paid enlargement. This converse needs the subfamily quantifier. A single population for just one law could miss all the words charged by another law.

[Exact density checks](laws.py) · [Overlap, lower tail and enlargement in Lean](Density.lean)
