# Separate successful trials can charge one initial record

CHECK · `j20-check-timing` · 20 December 2026 · start `10b170b2e`

**Confirmed.** For each fixed $`0\lt\beta\lt1`$ there exists a finite channel with $`(r,f)\in\mathcal W_\beta`$ but $`(\beta r,\beta f)\notin\mathcal R_\beta`$, as in [TIMING (2)–(9)](j20-timing.md) at `e98782f44`. The example can depend on $`\beta`$ and then stays fixed across lengths. No opposite inclusion is assessed.

I knew the assignment synopsis and had checked the [wire menus](../information-dec20/i20-check-intersection.md) at `c43c15223`. Before opening this proof I froze the risks from private tapes, disjoint selections, latent parity leakage and moving between the first charge and different conditional trials. I reconstruct the leakage estimate by orthogonal projections of the acceptance probability before selection, and bound the selected decoder defect by one joint divergence. [Tian and Diggavi v2, Theorem 1 and (13)](https://arxiv.org/pdf/cs/0605001v2#page=6) characterize successive rates for prescribed reconstruction distortion with degraded observations. Here the short-payload constraint itself has to follow from the reply price under separately retained trials.

## One record and several possible continuations

Use the parent's notation and bits. Bob has the fixed-weight request pattern $`S^n`$, sends $B$ given that pattern and the independent shared seed $C$, then Alice replies $M$ from $`X^n`$ and $`J=(C,B)`$. Bob returns $`Z^n`$. There is no earlier Alice header. The full report after averaging all coins must have overlap at least $`\beta-o(1)`$ with the specified product channel at every word pair. The wire costs are worst-path lengths. Receiver prices use the two separate suprema over sender priors at each fixed receiver input, conditioning on its tapes.

At a fixed Alice input, discarding her own reply leaves the mutual information $`I(S^n;J)`$ since her private tape is independent of the first transmission and seed. At fixed membership and seed, the first word and Bob's private tape are independent of Alice's input. Even given $J$ and membership the remaining Bob tape is independent of the input and reply. Thus $`J_f\ge I(X^n;M\mid S^n,J)`$ by testing the input prior conditional on membership and averaging. The report kernel given membership, first record and reply uses no input or latent bits. All these claims concern the unselected protocol. They also follow by the [finite-record reduction](../information-dec20/i20-timing-compress.md#first-reduce-one-block-to-two-channels), with arbitrarily small per-length errors. Revealing all hidden strategies to both parties could change the conditional prices.

Under uniform membership of weight $`\lfloor n/2\rfloor`$ draw the sitewise degraded chain, independent of $J$ given membership. The Markov property gives
```math
I(S^n;J)=I(V_1^n;J)+\sum_{j=1}^L I(V_{j+1}^n;J\mid V_j^n).
```
These summands are fixed before choosing any Alice trial. For one summand write $`D^n=V_{j+1}^n`$ and $`V^n=V_j^n`$. Alice's type $A$ is the noisy version of $V$ at flip probability $`0\lt\eta\lt1/2`$. Draw its payload independently and uniformly at each site. Let $P$ be this protocol trial.

At fixed input and request words, retain the common submeasure of actual and ideal report, thinned to the same mass $`\beta_n`$ equal to the smaller of $`\beta`$ and worst-pair overlap. This uses only the words, report and a new coin. Write $Q$ for the accepted law. Then $`\beta_n\to\beta`$, and $`D_{\rm KL}(Q\Vert P)\le d_*=\log_2(1/\beta_n)`$. The accepted joint word, membership and report law has at most that divergence to its ideal counterpart. Replacing fixed-weight membership in the reference by independent fair bits adds at most $`\log_2(n+1)`$. The average marginal divergence to the fixed site ideal tends to zero by subadditivity. The latent and input marginal including membership is unchanged since acceptance is equally likely at every word pair and uses no latent information there.

For any conditional mutual information append this flag to the observed variable. Its increase is at most one bit, yet by expanding the flag first the result dominates $`\beta_n`$ times the accepted conditional information. Apply to the reverse summand and forward reply separately as in (5). The forward charge is reused as an upper bound in every trial. The reverse charges add because **each selected comparison returns to its own original summand**. No pair of acceptance events has to intersect.

## Alternative to the concealed-coordinate estimate

Fix membership and $J$ under $P$. Then $`X^n`$ has a product law. Put
```math
h(X^n)=P(\text{accept}\mid S^n,J,X^n),\qquad \theta=(1-2\eta)^2.
```
Conditionally on these variables acceptance is independent of the latent chain. In particular the density is handled before dividing by a possibly tiny probability at this record.

For a centered function of $`X_i`$, conditional expectation onto $`V_i`$ contracts its squared norm by a factor at most $`\theta`$. First average the payload given type. For a latent probability $p$ of one, the noisy probability is $`q=\eta+(1-2\eta)p`$. The squared norm ratio for a nonconstant centered function of type is $`\theta p(1-p)/(q(1-q))\le\theta`$ because the noise moves the probability toward one half. Constant latent bits also satisfy this.

Decompose $h$ into orthogonal components $`h_T`$ by tensoring the constant and centered subspaces at each site, with $T$ the centered coordinates. Write
```math
G_i=\mathbb E_P[h\mid X_i,V_{-i}]-\mathbb E_P[h\mid V_{-i}]
```
with membership and first record understood. Only supports containing $i$ contribute. Other coordinates in their support contract as above. Different supports remain orthogonal because conditional expectation preserves means and acts coordinatewise. Thus
```math
\sum_i\mathbb E_P G_i^2\le\sum_{T\ne\varnothing}|T|\theta^{|T|-1}\|h_T\|_2^2\le\frac{\mathrm{Var}_P(h)}{1-\theta}.
```
The last step uses $`a\theta^{a-1}\le1+\theta+\cdots+\theta^{a-1}`$ for positive integer $a$.

Let $I$ be independent uniform. In the accepted law keep $`I,S^n,J,V_{-I}`$ and refresh $`X_I`$ by its original law given $`S_I`$. Relative to the corresponding unselected marginal, the difference of densities is precisely $`G_I/\beta_n`$ because that letter was independent of the other latent bits at fixed membership and record. Integrate over unselected membership and record. The averaged conditional variance is bounded by $`\beta_n(1-\beta_n)`$ since $`0\le h\le1`$. Cauchy–Schwarz gives TV at most

```math
\frac12\sqrt{\frac{1-\beta_n}{n\beta_n(1-\theta)}} .
```

Now generate $`(D_I,V_I)`$ by the posterior given the current membership and letter. This is still the correct posterior under selection, even with other latent observations and record, by conditional independence before retaining. Thus the same bound holds when replacing the **entire current triple** $`(X_I,D_I,V_I)`$ by its original conditional draw. Retain any fixed membership pins in $W$ with $J$, set $`U=(I,W,V_{-I})`$ and drop other memberships. This proves the protection needed from (6), including freshness of the noisy type. In the original proof of (6) the refresh mixture is valid since each type likelihood is at least $`\eta`$, and summing conditional divergences on the unrevealed independent-reference coordinates is bounded by their joint conditional divergence. The projection proof uses no random concealment.

## Selected reply and short-payload mark

Before selection, $`S^n`$ and $`(X^n,M)`$ are independent given $`J,V^n`$. Under $Q$ their conditional information costs at most $`d_*`$ by conditional divergence to that product. Draw a sequence of independent uniform membership indices. Telescoping the conditional information drop upon adding a true membership bit shows that among the first $`\lceil (d_*+1)\sqrt n\rceil`$ steps some fixed history of indices leaves mean information of the next uniform bit at most $`n^{-1/2}`$. Only indices are fixed, never their values. Include the corresponding pins in $W$. Write $`T'=(U,V_I)`$, $`L'=(M,X_{\lt I})`$ and suppress site indices. This proves the first part of (7).

Given $`W,V^n,M`$ before selection, $`X^n`$ is independent of $`(S^n,Z^n)`$. Indeed pinning constrains only membership, while the reply constrains only Alice's input through $J$ and her private randomness. The conditional report uses no further input once membership is known. Hence, with all following quantities under $Q$,
```math
\sum_i I(X_i;Z_i\mid S_i,W,V^n,M,X_{\lt i})\le I(X^n;S^n,Z^n\mid W,V^n,M)\le d_* .
```
For the first inequality add $`S_i`$ to the observed side before enlarging to the two words and summing. This improves the second allowance in (7) to $`d_*/n`$.

Let $Y$ be the payload with length $`m_A`$. Under selection the latent word is still independent of $M$ given $`S^n,J,X^n`$, because the posterior of the latent chain at fixed inputs is unaffected by the transcript, report and flag. Thus appending $`V^n`$ on the conditioning side cannot increase $`I_Q(X^n;M\mid S^n,J)`$. Split off the type and discard its nonnegative information. The pre-reply entropy of payloads conditional on $`S^n,W,V^n,A^n`$ is at least $`n\mathbb E_Q m_A-d_*`$ by comparison with the uniform product. Expand posterior entropy in input order and drop conditions to get

```math
I_Q(X^n;M\mid S^n,J)\ge n[\mathbb E_Q m_A-H_Q(Y\mid A,S,T',L')]-d_* .
```

This is (8). On requested long letters adding the report changes the weighted residual entropy by $`o(1)`$ by (7) and the chain rule separating type from payload. Dropping the other observations and using the one-site report limit charges at least $`Nt(1-\bar a)/2-o(1)`$, where $`\bar a=\eta+(1-2\eta)a_j`$. On requested short letters the report determines the payload on the retained support, so residual entropy is negligible even on the subset with $`V=1`$.

Set $`z(u)=1-H_Q(Y\mid U=u,V=1,A=1,L')/m`$ and take zero on null cells. This averages over $`L'`$ and is a function of $U$ alone. Draw $K$ with that probability. To compute weighted residual entropy on $`S=h,V=A=1`$, replace the joint law given $`T'`$ by the product of the membership and $`(X,L')`$ conditionals. This costs vanishing TV by the first part of (7). Give the payload a dummy value off the cell and include the cell indicator in conditioning. Splitting off common mass bounds the change in conditional entropy by $`h_2(u)+u\log_2(|\mathcal Y|+1)`$ at distance $u$, independent of context size. The product replacement leaves the law of $`(U,V,A)`$ unchanged, so freshness above permits replacing $`Q(A=1\mid U,V=1)`$ by $`1-\eta`$ in weighted mean. Applying freshness again to $`(S,U,V)`$ shows that the weighted residual is

```math
\frac{m(1-\eta)}2 P(V=1\mid S=h)\left(1-Q(K=1\mid S=h)\right)+o(1).
```

Since $`a_j\gt0`$, the vanishing requested residual forces vanishing miss probability. With any limit $q$ of the nonrequest inclusion probabilities, the short information contribution from these two cells and the long cost imply, by (5) and (8),

```math
2f\ge m(1-\eta)(a_j+g_j q)+Nt(1-\bar a).
```

## Adding the increments and fixing the channel

The membership and latent words have their original law under $Q$. Their total correlation across sites is at most $`\log_2(n+1)`$ by the fair product comparison and data processing. In particular $`H_Q(D^n\mid V^n)\ge nH_Q(D\mid V)-\log_2(n+1)`$ using exchangeability of these marginals. Pins cost $`O(\sqrt n)`$ bits. Conditional subadditivity after observing $W$ yields
```math
I_Q(D^n;J\mid V^n)\ge nI_Q(D;U\mid V)-o(n)\ge nI_Q(D;K\mid V)-o(n).
```
By freshness the limiting mark is generated from membership alone alongside the original chain. It includes every request and a fraction $q$ of nonrequests. Its conditional information is exactly $`F_j(q)-F_{j+1}(q)`$ by the degraded chain. This difference decreases weakly in $q$ since adding positives is a stochastic degradation of the mark.

First send block size to infinity at fixed noise. Apply the argument to a subsequence realizing the lower limit for each original summand, extracting a further subsequence for the mark probability. Now decrease noise to zero. Feasibility demands $`2f\ge ma_j+Nt(1-a_j)`$, and every limiting inclusion probability is bounded by the parent's $`w_j`$. Continuity on fixed finite alphabets, followed by (5) in each original summand, proves
```math
r\ge\sum_{j=1}^L\big(F_j(w_j)-F_{j+1}(w_j)\big).
```
The initial term $`I(V_1^n;J)`$ can be dropped. Only finitely many flag costs were paid and $`\beta\gt0`$ is fixed.

For each desired overlap below one, take $`k\ge3`$ with $`1-1/k\gt\beta`$. Use the [verified menu](../information-dec20/i20-check-intersection.md#uniform-service-on-the-covered-pairs) with $`c=1/2`$, $`m=b^3`$, $`N=b(1+b)m`$, $`t=1/b`$, $`2f=6+(1+b+c)m`$. For grid values $`d_j`$ the transition thinning from $`g_{j+1}`$ to $`g_j=c/d_j`$ also thins $`a_{j+1}`$ to $`a_j=g_j/b^2`$. Substitution gives $`w_j=\min(1,d_j+1/b+6/(mg_j))`$. This is the same chain lower bound as for vanishing error in that menu proof. For each of finitely many disjoint omitted intervals the limiting saving is strictly positive. Fix a sufficiently fine finite grid and then sufficiently large finite $b$ so the largest arm cost is strictly below this lower bound. The worst-input wire lottery covers each pair on all but at most one arm. The channel is now fixed before the operational limit. This proves the claimed failure of success scaling for each overlap, with no intersection-of-flags hypothesis.

## Checks and limits

[Python](j20-check-timing.py) enumerates every binary function of three observed bits in five regimes. Bob sends a fair private first bit, Alice replies with the function subject to private noise, and Bob outputs the XOR of both messages and another private bit. Acceptances selecting either report value have probability one half at every input and never intersect. The exact checks cover skew and deterministic latent rows. On a fair parity function with combined private flip probability $e$ the refresh TV is $`|1-2e|\,|1-2\eta|^{n-1}/2`$. It stays one half with no noise and no private flips. This is a control on selection alone.

[Lean](j20-check-timing.lean) checks the variance inequality, geometric attenuation and averaged Cauchy bound with standard axioms at trust zero. The parent's four Lean declarations and numerical diagnostics replayed, including the two-test price interval. Tensor projections, conditional information, asymptotic bounds and the menu interface remain hand proofs. Reopen if the first record may depend on Alice's input before Bob acts, or success is defined using the latent chain. No priority claim.

```sh
python3.13 -B metrics/information-dec20b/j20-check-timing.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-timing.lean)
```
