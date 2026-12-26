# Comparing a stopped record to one with extra marks

MIX · rep-dec25 · cr-precision · candidate hand proof

This comparison handles adaptive binary masks with a single independently thinned count per row. It bounds the cost of adding $r$ hidden marks in some of the original cells. All changes to the number of marks and the detection probability occur **only in an auxiliary probability law**. They require no performance guarantee there.

## Statement

Fix $k$ labelled marks and condition on their vector $C$ of cell labels. Within the cells their positions $`X=(X_1,\ldots,X_k)`$ are independent, with arbitrary finite laws given $C$. Multiple marks at a position contribute independently if selected. The application needs a guarantee only on the event that all positions are distinct.

A policy is given the partition but no labels or positions of the marks. With fresh independent detection probability $`0\lt\theta\lt1`$, let $Z$ contain the independent random tape and the full record up to stopping or a fixed horizon $m$, whichever comes first. Include all coins used to produce answers. Pad stopped paths deterministically. Let $N_m$ be the number of rows actually observed. Choose a uniform $r$-element set $J$ of the $k$ indices independently, $`1\le r\le k`$, and write $`\rho=r/k`$.

Define two laws on $`(C,J,X,W,Z)`$. Both draw the same $`C,J,X`$ initially.

* Under $P$, run the policy on the original marks. Draw an independent copy $`X'`$ of the full vector from its posterior given $`(C,Z)`$, conditionally independent of $X$ and $J$. Keep only $`W=X'_J`$. The policy never sees this draw.
* Under $Q$, draw $W$ **before** measurement from the product of the original position laws at the indices in $J$, independently of $X$ given $`C,J`$. Add these $r$ marks to their respective cells. Run the very same policy with independent detections of probability $`q=\theta/(1+\rho)`$. The policy still uses its original settings $`k,\theta`$.

In nats, with $`C_\theta=(1-\ln(1-\theta))/(1-\theta)`$,

```math
 D(P\Vert Q)\le
 \left(C_\theta+\frac{2\theta}{1-\theta}\right)
 \rho\,\mathbb E_P N_m. \qquad (1)
```

No independence of the positions after observing the record is required.

## Cost of the additional positions

Factor the two joint probabilities, conditioning on the common tape when taking path likelihoods. For the same realized path let $s_t$ count original marks in the chosen mask and $a_t$ count additional marks in that mask. Write $`b_{s,p}(y)`$ for the binomial mass. Put

```math
 L_y(s,a)=\ln\frac{b_{s,\theta}(y)}{b_{s+a,q}(y)}.
```

On a $P$-path $`y\le s`$, so the denominator is positive. At each realized prefix both laws choose the same mask and stopping decision. The log ratio for drawing $W$ contributes its posterior to prior divergence. The other terms are the count likelihoods. Thus

```math
 D(P\Vert Q)= I_P(X_J;Z\mid C,J)
       +\mathbb E_P\sum_{t=1}^{N_m}L_{Y_t}(s_t,a_t). \qquad (2)
```

In the first term, $X_J$ denotes the selected subvector of the original positions. It has the same joint law with $`C,J,Z`$ as $W$ under $P$. In the second term, the extra positions are **posterior draws**, so conditioning on them before averaging a row would change its count law.

For fixed $J$, reveal the selected coordinates in increasing index order. Their joint conditional entropy given $`C,Z`$ is at least the sum over selected indices of $`H(X_i\mid C,Z,X_1,\ldots,X_{i-1})`$. Each index is selected with probability $`\rho`$. Without $Z$ the corresponding bound is equality by conditional independence. Subtracting gives

```math
 I_P(X_J;Z\mid C,J)\le \rho I_P(X;Z\mid C)
 \le \rho C_\theta\,\mathbb E_P N_m .
```

The last step is [cr-feedback, equation (1)](../cr-feedback/proof.md#amortized-information-bound) at `c09ca034765a64d29b3920822905749562e9acfb` applied for each $C$. The independent variables there are the $k$ within-cell addresses. A mask restricts to a binary function of each address, even for repeated cell labels.

## Replacing the posterior draw in the likelihood term

Condition now on $`C,Z`$, including the full path and tape. At any live row the mask and $y$ are fixed. The occupancies $S$ in $X$ and $`S'`$ in $`X'`$ are independent with identical conditional law, both at least $y$. Given $`S'=s'`$, the number of selected additions in the mask is distributed as $`A(s')`$, where $A(v)$ counts the elements of a uniform $r$-subset of $`\{1,\ldots,k\}`$ in the first $v$ positions. The same subset couples these counts monotonically for every $v$.

For $`j\ge1`$, the increment

```math
 L_y(s,j)-L_y(s,j-1)
   =\ln\left(1-\frac{y}{s+j}\right)-\ln(1-q)
```

is increasing in $s$ on $`s\ge y`$. Summing the increments between the two ordered values of $A$ gives, for each coupled subset and all $`s,s'\ge y`$,

```math
 L_y(s,A(s'))+L_y(s',A(s))
 \le L_y(s,A(s))+L_y(s',A(s')).
```

Average and use exchangeability. The expected cost with $`A(S')`$ is at most the cost with $`A(S)`$. This replacement is only inside the expectation of each summand of (2). It need not preserve the joint law of the additional positions across rows.

The resulting expression uses just the true path and an independent uniform subset for the occupancy comparison. We can therefore return to conditioning on the true positions, tape and **prefix** before each live count. Given occupancy $s$, the fresh count has its original binomial law and $A$ has hypergeometric law $`A(s)`$ independent of that count. It remains to bound

```math
 \mathbb E_A D\big(\mathrm{Bin}(s,\theta)\Vert
                          \mathrm{Bin}(s+A,q)\big). \qquad (3)
```

## A row with matched mean

For $`s=0`$ the cost is zero. Take $`s\ge1`$. At a fixed number $a$ of additions, move first along the laws $`B_j=\mathrm{Bin}(s+j,p_j)`$ with $`p_j=s\theta/(s+j)`$. They all have mean $`s\theta`$. For $`Y\sim B_0`$ split the log likelihood ratio of $`B_{j-1}`$ to $`B_j`$ at the intermediate law $`\mathrm{Bin}(s+j,p_{j-1})`$.

The first part has expectation at most $`\ln((1-p_j)/(1-p_{j-1}))`$ by the increment formula with $`p_{j-1}`$ in place of $q$, followed by Jensen. The second part has expectation $`-(s+j)D_{\rm Ber}(p_j\Vert p_{j-1})\le0`$, since its log ratio is affine in $Y$ with mean evaluated at $`(s+j)p_j`$. Summing gives

```math
 D(B_0\Vert B_a)\le \ln\frac{1-p_a}{1-\theta}
 \le \frac{\theta}{1-\theta}\frac{a}{s+a}.
```

Moving from $`p_a`$ to $q$ adds exactly $`(s+a)D_{\rm Ber}(p_a\Vert q)`$ by the same affine calculation. Applying $`\ln x\le x-1`$ to both Bernoulli terms bounds this by

```math
 \frac{(s+a)(p_a-q)^2}{q(1-q)}
 =\frac{\theta}{1+\rho-\theta}\frac{(a-\rho s)^2}{s+a}.
```

The hypergeometric variable $A$ has mean $`\rho s`$ and variance at most $`\rho s`$ by nonpositive covariances of inclusion indicators. Using $`s+A\ge s`$ in both upper bounds proves (3) is at most $`2\theta\rho/(1-\theta)`$. Summing only on live rows proves (1).

**Why change the auxiliary detection probability?** In a mask covering all sites, adding $r$ marks without centering changes the mean by $`r\theta`$. With $`r/k`$ fixed positive, the divergence then grows linearly in $k$ by separating the means at their midpoint and applying binomial concentration. The centered law instead has the original mean for that mask. Also, reversing the direction of comparison can give infinite divergence when the added marks permit a count above $s$.
