# A sharp exceptional-cell bound for a fixed column side

This is a separate argument from [the block min-entropy estimate](signed.md). It applies to **any** set of columns. In the range below it replaces the constant in the ordinary local spread requirement by $`1+o(1)`$. A column set fixing $D$ bits can defeat the uniform law on the $D$ opposite singleton demands, so this leading constant cannot be decreased.

Use $`a=\log_2 m`$, $`b=\log_2 a`$, $`k=\lceil m/a\rceil`$, and $`l=\lceil 32kb/a\rceil`$. Assume $m$ sufficiently large and

```math
kb/2\le D\le 2kb,\qquad r=(1+1/b^2)D.
```

Let $B$ be any subset of a finite Boolean cube of density at least $`2^{-D}`$. The ground set size has no upper bound. Form the family of sets of at most $`2k`$ cells on which at least one pattern is missing from $B$.

**Claim.** There are a set of exceptional cells $E$ and a family of nonempty sets $`\mathcal T`$ such that each member of the missing family meets $E$ or contains a member of $`\mathcal T`$, and

```math
|E|\le (1+1/(4b^2))D,\qquad
\sum_{T\in\mathcal T} r^{-\min(|T|,l)}\le 1/(4b^2). \qquad (1)
```

In particular any law of requests of size at most $`2k`$, with inclusion probabilities at most $`r^{-j}`$ for every set of $`j\le l`$ cells, has a supported request on which **all** patterns are realized in $B$. Indeed the probability of the union described in (1) is at most $`|E|/r+1/(4b^2)\lt1`$, testing just $l$ cells in a larger member. This also upgrades the fractional exception bound in [the information argument](entropy.md) in the present parameter range.

## Two marking laws

Pick one missing pattern on each member. Align demands to one, one coordinate at a time. For fixed other bits the union of demands can only shrink in cardinality by coalescing signs, so the avoiding set still has density at least $`2^{-D}`$. Take $Y$ uniform on the avoiding set. In particular its ones contain no member of the initial family. Its binary relative entropy from fair independent bits is at most $D$.

Use

```math
J=\lceil\log_2(2k)\rceil+1,\quad
\alpha=b^{-5},\quad
p=\alpha/J,\quad
\zeta=m^{-(1+\alpha/4)} .
```

Give each cell an independent time, with probability $p$ at each round $`1,\ldots,J`$ and the rest at infinity. The **true** transcript reports at each round only the cells with that time and value one. The times of unreported cells are never disclosed. In the **comparison** experiment first replace each bit independently with probability $`\zeta`$ by a new fair bit, once for the entire experiment. Report marks the same way using the resulting bits. Write $`P_j,\rho_j`$ for the respective prefix laws through round $j$, including the round labels.

Their total variation distances are $`o(b^{-A}/J)`$ for any fixed $A$. To see this, reveal for the estimate the selected indices and all their values, including zeros. The indices form an independent sample of rate $`u=jp\le\alpha`$. The comparison law uses independent replacement on those indices. The [marginal divergence estimate (2)](entropy.md) and data processing bound the divergence of the true prefix from the comparison prefix by

```math
\frac{u\zeta}{1-u}D\le 4\alpha m^{-\alpha/4}.
```

Use Pinsker and $`a/b^5\gg\log(Jb)`$. In particular outside the stated small probability under the true prefix law we have $`P_j(w)\le2\rho_j(w)`$ since the violating set costs at most twice the distance.

## Charge the first exceptional observation

On seeing any prefix $w$ through round $j$, flag every as yet unmarked cell $i$ with

```math
\Pr_\rho[Y_i=1\mid w]\lt\alpha .
```

Here $Y$ is the original string in the comparison experiment. Let $E$ be the union of all flags along the transcript. We show that with probability $`\Omega(1/b^2)`$ even on a true transcript it has the size bound in (1).

Work first under the comparison experiment. Use a base experiment with fair independent input and exactly the same reporting channel including the replacement step. Given the full transcript, the base posterior for the **original input** is product. On a cell unmarked at the end its one probability is

```math
\beta=\frac{1-\alpha(1-\zeta/2)}{2-\alpha}=\tfrac12+O(\alpha).
```

The mean divergence between the two posteriors is at most $D$ by the chain rule. It dominates the sum of expected individual divergences because the base posterior is product.

For each cell partition its flagging event by the prefix at which it is first flagged. Given that prefix the chance of remaining unmarked to the end is at least $`1-\alpha/(1-\alpha)\ge1-2\alpha`$. Indeed conditional even on the replaced bit, a zero cannot be marked and a one has its time conditioned only on not being marked yet. Conditional on this prefix and remaining unmarked, the average terminal posterior probability for an original one is therefore at most $`\alpha/(1-2\alpha)\le2\alpha`$. The reference parameter is always $`\beta`$ on these outcomes.

By convexity the expected terminal one-cell divergence on this conditional event is at least the binary divergence at $`2\alpha`$ from $`\beta`$, hence at least $`1-O(\alpha\log(1/\alpha))`$. This follows directly by subtracting the binary entropy from the cross entropy. Ignore the outcomes marked later. Summing over disjoint first-flag prefixes per cell gives

```math
(1-O(\alpha\log(1/\alpha)))\,\mathbb E_\rho |E|\le D.
```

Since $`\alpha\log(1/\alpha)=o(b^{-2})`$, Markov gives the asserted probability for the size bound. Transfer this event to the true experiment by total variation on the full transcript. Charging all rounds separately would have lost a factor of $J$.

## Count the remainders with two prices

At a true round let $W$ be the new marks and $w$ the whole prefix including $W$. For every current set $S$ choose a smallest $`T\subseteq S\setminus W`$ for which $`W\cup T`$ contains a current set. Use a deterministic tie rule. All current sets live on unmarked cells before this round. The choice exists using $S$ itself. By induction the remaining ones contain no such $T$, since otherwise the witness completed by $W$ was contained before this round. In particular $T$ is nonempty. If the current rank bound is $h$, record every distinct $T$ with $`z=|T|\gt h/2`$. Pass the other remainders to the next round with rank bound $`\lfloor h/2\rfloor`$. Start at $`h=2k`$. Every initial set contains a recorded remainder within $J$ rounds.

For the augmented prefix $Q$ put all of $T$ into the current round of $w$. The history before this round is unchanged, so $Q$ determines the current family. Select a fixed member inside the augmented round. This member contains $T$ by minimality. Thus, for given $Q,z$, there are at most $`\binom hz\le4^z`$ possible pairs $`(w,T)`$. This is the [Park–Pham encoding in Bell, Proposition 4](https://arxiv.org/pdf/2210.03691v2#page=3) with the history retained.

For $`1\le z\le l`$ count only remainders avoiding the current flags at a prefix satisfying $`P_j(w)\le2\rho_j(w)`$. Conditional on $Y$, the likelihood for one additional mark at an unmarked $i$ divided by that for no mark through $j$ is

```math
\frac{p v_i}{1-jp v_i},\qquad v_i=(1-\zeta)Y_i+\zeta/2.
```

Consequently $`\rho_j(Q)/\rho_j(w)`$ is the posterior average of the product of those ratios. Jensen applied to the logarithm gives

```math
\frac{\rho_j(Q)}{\rho_j(w)}\ge
\left[p(\zeta/2)^{1-\alpha}(1-\zeta/2)^\alpha\right]^z
\ge m^{-(1-\alpha/2)z}.
```

Indeed at each unflagged cell the posterior probability of an original one is at least $`\alpha`$, and $`\log(1/p)+1=o(\alpha a)`$. Summing over $Q$ and using the encoding bounds the expected total price of these remainders in one round by

```math
2\sum_{z\ge1}\left(4m^{1-\alpha/2}/r\right)^z=o(b^{-A}/J)
```

for every fixed $A$, since $`\log_2(m/r)=O(b)`$.

For $`z\gt l`$ use the true experiment with **fair independent** input as the reference, with prefix law $`\pi_j`$. Then $`P_j(w)\le2^D\pi_j(w)`$, simply by conditioning the initial string. Also $`\pi_j(Q)/\pi_j(w)=(p/(2-jp))^z`$. Use $`\binom hz`$ for the encoding cost here. Even counting all flags and prefixes, the expected total price per round is bounded by

```math
2^D r^{-l}(1+2/p)^{2k}=2^{-\Omega(kb)} .
```

For large $m$, $`\log(1+2/p)\le2b`$ and $`l\log r\ge16kb`$. Thus the large remainders require only the truncated price $`r^{-l}`$.

By Markov and a union bound, except on probability $`o(b^{-2})`$ all prefix comparisons hold and the recorded remainders avoiding the flags have total price at most $`1/(4b^2)`$. Intersect with the positive probability event for $E$ and keep only remainders disjoint from $E$ to form $`\mathcal T`$. Containment through the successive remainders proves (1).
