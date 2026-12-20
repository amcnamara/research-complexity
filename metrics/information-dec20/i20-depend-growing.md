# The bounded-interaction lower bound survives polynomial menus

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Fixed-count sweep and threshold lemma](i20-depend-sparse-menu.md) at `1ed3f1281` · [Upper example](i20-depend-moment.md) at `f337fc455`. Author proof with partial formal checks. Independent verification and priority remain open. Class obligations are unchanged.

## A sufficient range

Use the [same assumptions and notation](i20-depend-sparse-menu.md#result). On $r$ disjoint visible triples the target $P$ has a fixed full conditional floor $`s\gt 0`$, absolute alternating log contrast at least $`d\gt 0`$ at every exterior and total expected mixed interaction $`\mathbb E_P W\le1`$. The interaction is the sum over block pairs of the maximum absolute two-block mixed difference of $`\log P`$ at the actual joint exterior. Contrast orientations may change. The proposal $Q$ mixes $K$ arbitrary visible unary and pairwise Gibbs laws of the bits, with no other latent variables, graph or strength restrictions. We measure the component count with no time or representation bound.

For a sufficiently small constant $`c=c(s,d)\gt 0`$, uniformly over

```math
1\le K\le N=\left\lfloor c\left(\frac{r}{(\log r)^5}\right)^{1/31}\right\rfloor, \qquad \log\max_x P(x)/Q(x)\ge L=\log\sum_xP(x)^2/Q(x)\ge\Omega_{s,d}(\sqrt{r\log r}).
```

This covers $`K\le r^\beta`$ for every fixed $`\beta\lt 1/31`$ and large $r$. At $`s=1/28`$, $`d=\log(25/16)`$ the folded example achieves matching upper orders even with $`K=1`$. The exponent is a sufficient range from this proof. A positive $`2^r`$-component control below has zero log costs. We do not identify the first count at which improvement is possible.

## Extract an explicit modulus

Only the proof of the [parent product lemma](i20-depend-sparse-menu.md#product-threshold-lemma) is needed. For product factors $`p_i`$ with floor $s$, perturb each by $`\delta e_i\pi`$, where $`\pi`$ is the parity sign on the triple and $`e_i`$ is any fixed sign. Let $`0\lt \epsilon\le1/4`$. Uniformly over quadratic threshold events on visible bits, the discrepancy between the two product probabilities is at most $`\epsilon`$ provided

```math
0\lt \delta\le c_s\,\epsilon^{15}/\log^2(2/\epsilon). \qquad (1)
```

Here and below the counts of blocks in the product experiment may vary. To see (1), in the regular-leaf estimate $`O_s(\sqrt h+\sqrt\eta/h^3+\delta/h^2)`$ take $`h=c_1\epsilon^2`$, $`\eta=c_2\epsilon^{14}`$, with sufficiently small successive constants. This gives at most $`\epsilon/3`$ after making $`c_s`$ small. The nearly constant case uses $`\kappa=c_3\epsilon`$. The proof by querying blocks of largest influence decreases expected active total influence by a factor $`1-\eta/2`$ per query. A round of $`O(\eta^{-1}\log(2/\kappa))`$ queries reduces active second moment below half the starting moment. The fourth-moment constant depends only on $s$, so $`O_s(\log(2/\epsilon))`$ rounds suffice to stop except on mass $`\epsilon/3`$. Thus the depth is $`O_s(\epsilon^{-14}\log^2(2/\epsilon))`$. Each query while paths agree costs at most $`4\delta`$ in coupling error, giving at most another $`\epsilon/3`$. This uses the same heavy-block restriction argument as the parent, related to [Diakonikolas et al., Theorem 1](https://arxiv.org/pdf/0909.4727#page=2). No improved threshold estimate is assumed.

## Rebalance the shift and the refresh probability

Use natural logs. Set

```math
\epsilon=1/(4N),\qquad \delta=c_s\,\epsilon^{15}/\log^2(2/\epsilon), \qquad b=1/s,\quad A=r^{1/64},\quad t=\frac{1}{8192b}\sqrt{\frac{\log r}{r}},\quad \rho=t/\delta .
```

Write $`m=r\rho`$ for the expected number refreshed. Then $`\delta m=rt`$ still has the desired order. The decisive estimates are

```math
\rho^2=O_s\left(N^{30}(\log r)^5/r\right),\qquad N\rho^2=O_s(c^{31}),\qquad A\rho^2=o(1). \qquad (2)
```

Indeed $`N^{31}(\log r)^5/r\le c^{31}`$ and $`A/N\to0`$. In particular $`\rho=o(1)`$. The last two bounds address distinct errors. The component comparisons will charge the original product approximation up to $N$ times. The shifted output requires only a single path comparison.

### Check the first crossings

Follow the [random sweep](i20-depend-sparse-menu.md#a-sweep-with-controlled-exceptional-mass) from $P$, refreshing independently with probability $`\rho`$ in uniform random order. Use the current conditional shifted by $`\delta`$ times the orientation times the parity sign. Retain the prefix density under the cap $A$ and the product $`T_k`$ of factors $`1+tS_i`$ over processed blocks, where $`S_i`$ is signed parity divided by the actual conditional atom. As before, $`|S_i|\le b`$. All variation estimates are uniform for $`0\lt \delta\le s/2`$, since the conditional density ratio is bounded by two and sign changes cost at least $`d/2`$ in mixed difference.

The [one-step bound (3)](i20-depend-sparse-menu.md#one-step-and-the-two-deletions) and the cumulative change of earlier log factors each cost $`O_{s,d}(\rho A t)=o(1)`$ in expectation. For every fixed prefix the cap $`h_A(u)=Au/(A+u)`$ satisfies

```math
\mathbb E_P h_A(T_k)^2\le 2r^{1/512}.
```

Indeed the doubled-time estimate uses $`A^2 t^2=o(1)`$ and the square comparison costs $`\exp(2rt^2 b^2)=r^{2/8192^2}\le r^{1/512}`$. For the random order the [sampling-without-replacement bound](https://arxiv.org/pdf/1309.4029#page=2) at deviation $`(\log A)/10`$ has exponent at least

```math
\frac{2(\log A/10)^2}{r(4bt)^2}=\frac{8192^2}{8\cdot640^2}\log r\ge8\log r.
```

The union of these exceptional events over prefix pairs under pre-deletion density at most $`2A`$ costs at most $`2Ar^{-6}`$. Outside this exception and cumulative log changes above one, every first hit at $k$ forces $`T_l(X_l)\ge A^{3/4}`$ at every earlier $`0.9k\le l\lt k`$. Their harmonic weight is at least $`1/20`$, since hits require $`k\ge20`$ eventually. The fixed-prefix surviving probability of that event is at most

```math
8A\,r^{1/512}/A^{3/2}=8r^{-3/512}.
```

The harmonic sum over all positions is therefore $`o(1)`$. This verifies the [occupancy proof](i20-depend-sparse-menu.md#crossings-and-earlier-prefixes) with the smaller cap. All first-hit losses together are incurred only once.

## Charge the two product comparisons separately

Condition on the initial word $x$ and random refresh set $S$. As in the [parent coupling](i20-depend-sparse-menu.md#return-to-independent-rows), draw independently on the selected triples from their initial-exterior conditionals, either unshifted ($`Y_0`$) or shifted ($`Y_\delta`$). Keep all other triples fixed. Write $`H=H(x,S)`$ for the unshifted conditional mean of

```math
G(Y)=\log P(x)+\sum_{i\in S}\left[\log p_i(Y_i)-\log p_i(x_i)\right],
```

where the conditionals use $x$. The shifted mean is at least $`H+\delta d|S|`$. Put $`a=\delta dm/16`$. The unshifted sequential sweep is stationary. For each sweep, disagreement with independent draws or an absolute log increment error above one on otherwise surviving paths has probability at most $`C_{s,d}D\rho^2`$, with $`D=1`$ unshifted and $`D=A`$ shifted. Indeed each ordered-in-time pair is charged at most its mixed difference times a fixed constant, the two refresh probabilities and the earlier pre-update density bound $D$. For the shifted sweep also add the deletion probability $`o(1)`$.

The binomial probability of $`|S|`$ outside $`[m/2,2m]`$ is $`\exp(-\Omega(m))`$ by the multiplicative Chernoff bound. Inside this interval $G$ is a sum of independent bounded terms up to an additive constant. The conditional probability of deviating from its respective mean by more than $`a-1`$ is at most $`2\exp(-c'_{s,d}\delta^2m)`$ by Hoeffding. Both terms survive a factor $N$ since $`\delta^2m=rt^2/\rho`$ and $`\rho=o(1)`$, so $`\delta^2m/\log r\to\infty`$. A variance bound alone would lose too much after summing the components. Consequently the unshifted output, outside probability

```math
u=C_{s,d}\big(\rho^2+\exp(-c''_{s,d}\delta^2m)\big),
```

agrees with a stationary word and satisfies $`\log P(Y_0)\le H+a`$. The shifted output, outside probability $`o(1)`$, agrees with a surviving word and satisfies $`\log P(Y_\delta)\ge H+7a`$. The surviving output has subdensity at most $A$ against $P$.

Each positive component $`R_j`$ now obeys

```math
\Pr(\log R_j(Y_0)\ge H+3a)\le u+e^{-2a}.
```

This follows by applying the likelihood tail to the stationary word under $P$. No independence of $H$ and that word is needed. Conditional on $`x,S`$, the event is a quadratic threshold. By (1) and averaging, the probability that **any** shifted component crosses the same threshold is bounded by

```math
K(u+e^{-2a}+\epsilon)\le 3/8
```

for all large $r$ and sufficiently small fixed $c$, by (2). This sum explicitly charges $`Ku`$. Even coincident bad events can occur in every summand when using componentwise comparisons. The shifted deletion and density errors require no such sum. They are at most $`1/8`$ for large $r$. Hence on surviving mass at least $`1/2`$ the shifted word satisfies $`\log(P/Q)\ge4a`$. This gives

```math
P(\log(P/Q)\ge4a)\ge1/(2A),\qquad L\ge4a-\log(2A).
```

The proof is uniform over positive parameters, and components with zeros obtained as limits follow by continuity or infinite cost.

## Where the bound can fail

For one visible triple $`x,y,z\in\{-1,1\}`$ let

```math
P_1(x,y,z)=\frac{1+xyz/4}{8},\qquad R_e(x,y,z)=\frac{(1+ex/2)(1+eyz/2)}8,\qquad e\in\{-1,1\}.
```

Each $`R_e`$ is strictly positive and uses a unary and a pair factor. Their equal mixture is $`P_1`$. The product of $r$ copies of $`P_1`$ has $`W=0`$, conditional floor $`3/32`$ and absolute contrast $`4\log(5/3)`$. Giving all $`2^r`$ sign strings equal weight yields that product exactly from visible pairwise components. Both log costs are zero. This control separates the sufficient polynomial regime from unrestricted growth. The calculation first loses its small error guarantee when $`N^{31}(\log r)^5/r`$ is no longer small. It gives no necessity for this scale.

## Checks

[Lean](i20-depend-growing.lean) checks the exponent accumulation and the final aggregation of probabilities with distinct componentwise and shifted errors. Pinned Lean 4.19.0 at trust zero reports standard axioms only. The probability estimates and extraction of the modulus are handwritten. [Exact checks](i20-depend-growing.py) test the exponents on 64 dyadic budgets and enumerate all 4,680 target rows through four triples against the positive large-menu control. They do not estimate the asymptotic constant.

Run from the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20/i20-depend-growing.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-growing.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
