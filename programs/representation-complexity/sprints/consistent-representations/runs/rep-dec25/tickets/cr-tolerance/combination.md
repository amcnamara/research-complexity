# Combining pooled and individual measurements

Use the [small-mass lemma](small.md) in its stated physical model. Let $`u=\varepsilon/n`$, $`x=Tu`$ and take a dyadic $`A=2^K`$ for an integer $`K\ge1`$ satisfying $`A^5\max(x,d/n)\le1`$. For every fixed small $`\tau\gt0`$ and sufficiently large $A$ we will estimate the **same** scaled vector $`\lambda\mathcal Pp`$ across all mass scales. Here $`\mathcal P`$ sums sites into the known cells and $`\lambda`$ lies between an absolute positive constant and one. Expected total absolute error will be at most $`2\tau\varepsilon`$ at hard duration

```math
 O_\tau\left(\frac{d}{T^2 u^3}\,\frac{(1+K)^3}{A}\right). \qquad (4)
```

The individual measurements below use the [reviewed blind construction](../cr-late/construction.md) at `e5bcd2f8108c159c16ca6eefec19f525bdfbf503` with three changes. We begin at scale $K$, permit a single top scale larger than one, and allow signed estimates before the final cell projection. The last change lets us use mean-square bounds on differences without a positive lower bound on the weight at the top.

## One unknown scale factor shared by both parts

Write $`q_i=q_{1,i}`$ and $`Q=\sum_i q_i\asymp1`$. Use the following experiment of duration at most $n$. In each of $n$ independent trials draw a uniform label and choose fairly between accepting on a duration-one singleton hit and accepting on a private coin of probability $`1/n`$. Keep only the first acceptance. Call a coin acceptance a dummy. As in the [label calculation](../cr-late/construction.md#paid-calibration-of-one-retained-label),

```math
 \lambda=\frac{1-(1-(1+Q)/(2n))^n}{1+Q},
 \quad
 \Pr(\text{kept label }i)=\lambda(1/n+q_i),
 \quad
 \Pr(\text{first acceptance is a dummy})=\lambda .
```

The second event counts a label irrespective of which kind of trial accepted it. The last probability follows from the same geometric sum with per-trial dummy probability $`1/(2n)`$. These are unconditional probabilities, including failure to keep anything. Thus an independent repetition gives a coin of mean $`\lambda`$ **without estimating** $Q$. Write $`\lambda\ge\lambda_*>0`$ using the uniform bound on $Q$.

Take

```math
 J=\max\{K,\lfloor\log_2(1/\varepsilon)\rfloor\},
 \qquad a_j=2^j\varepsilon,\quad s_j=a_j/n,\qquad K\le j\le J .
```

At a specified label run independent screens. Screen $j$ passes if the mean of $`\lceil C_0(j+1)/s_j\rceil`$ fresh duration-one singleton trials is at least $`s_j`$, where $`C_0`$ here is a large absolute constant. Let $`g_{ij}`$ be the probability that $j$ is the largest pass, and $`g_i`$ the probability of no pass. These are functions of the unknown input. Only sampling from them is required.

* The small-mass lemma estimates the cell totals of $`\lambda g_i p_i`$. For each sampled label require both no pass and a dummy from a separate independent experiment, so $`r_i=\lambda g_i`$. Since $`s_K=Au`$ and $`q_i\asymp p_i`$, a lower-tail bound at $K$ gives $`r_i\le C e^{-cp_i/(Au)}`$, with a constant enlargement when $`q_i\lt2s_K`$.
* Each individual estimate at scale $j$ uses a newly kept label. The desired site weight conditional on label $i$ and assignment to $j$ is $`w_i=p_i/(1/n+q_i)`$. The target contribution in expectation is therefore $`\lambda g_{ij}p_i`$. Only screens $j$ and higher are needed to determine that assignment.

The two targets sum exactly to $`\lambda p_i`$ before aggregation. Replacing the random assignment by a deterministic guess of which sites are small could introduce coherent error across a cell.

### Cost of the small tests

For $`m=\lceil M A^2d\rceil`$ sampled labels the full extra cost is at most $`Cm(n+(1+K)/(Au))`$. This includes rounding since the thresholds are at most one and the reciprocal scales sum geometrically. It is absorbed by $`O(m A^2/(T u^2))`$ from the pilot budget, using $`nTu^2=\varepsilon x`$ and $`x\le A^{-5}`$. This proves (4) for the small part by (1).

## Accuracy for the individual part

At scale $j$ abbreviate $`a=a_j`$, $`s=s_j`$ and omit the label subscript. Call the label in range if

```math
 q\ge s/2,\qquad j=J\ \text{or}\ q\le4s .
```

Here $`p\ge c s`$ and $`w/a\le C`$. For a nonterminal scale use $`w\le np\le Cnq`$. At the terminal scale use $`a_J\ge1/2`$ and $`w\le p/q\le C`$. Also $`Ts\le1`$ and $`D_s=1/(s^3T^2)\ge n`$ at every scale. If $`a\le1`$ these follow from $`T\le n`$. A scale with $`a\gt1`$ can only have $`j=K=J`$. Then $`Ts=Ax`$ and $`n s^3 T^2=A^3\varepsilon x^2\le1`$.

At precision $`l\ge0`$ use a random variable $`U_l`$ in a fixed interval $`[0,C]`$ with cost $`O(4^l D_s)`$ and

```math
 \mathbb E(U_l-w/a)^2\le C4^{-l}\quad\text{in range}. \qquad (5)
```

Here is the specific use of the [three-time inverse](../cr-late/construction.md#uniform-inversion-with-unknown-damping-and-efficiency). Make $`\lceil4^l D_s\rceil`$ singleton trials at each time one and two, $`\lceil4^l D_s/T\rceil`$ at $T$, and $`4^l`$ at each successive floor halving of $T$ down to the last duration at least three. Fresh trials at each duration give independent means. Their cost has the stated bound because $`D_s\ge T`$. Write $y$ for the first mean and $`e_t`$ for the mean errors. Choose the largest listed duration $`h\ge3`$ with $`hy\le c_0/2`$, where $`q\ge c_0 p`$. For $`y=0`$ or no eligible duration use zero.

On $`|e_1|\le q/2`$ in range an eligible duration exists for large $n$ by the mass cap, $`hp\le1`$, and $`hp\ge c`$ if $`h\lt T`$, since the preceding duration was at most $`3h`$. Project the measured ratios to the image of $`f_h`$ on $`[1,2]\times[0,\min(1,h/\sqrt n)]`$, invert and divide the recovered second coordinate by $h$. The uniform Lipschitz bound gives

```math
 \frac{|\widetilde p-p|}{p}
 \le \frac{C}{hp^2}\left(|e_1|+|e_2|+|e_h|/h\right).
```

Take $`U_l`$ to be $`\widetilde p/[a(1/n+y)]`$ clipped to the stated interval large enough to contain the truth in range. The two short errors and $`e_T/T`$ have second moments at most $`Cp s^3T^2 4^{-l}`$. The bad first-mean probability is $`O(4^{-l})`$ since $`p\ge cs`$ and $`Ts\le1`$. For $`h=T`$ the relative squared error on the good event is bounded in expectation by $`C(s/p)^3 4^{-l}`$. For $`h\lt T`$ the short errors contribute at most $`C(s^3T^2/p)4^{-l}`$. The remaining term contributes $`O(4^{-l})`$ by conditioning on $y$, using $`hp\ge c`$ and independence of the longer means. No union bound over durations is needed. The relative first-mean error obeys the same mean-square bound, so $`w/a\le C`$ gives (5). This argument also covers the enlarged top scale.

## Summing the individual estimates

Choose an integer $`L_0`$ large depending on $`\tau`$ and put $`L_j=L_0+j+\lceil(j-K)/4\rceil`$. At each $`0\le l\le L_j`$ form $`Z_l=U_l-U_{l-1}`$ with $`U_{-1}=0`$. Use the same retained label for both estimates with independent fresh calibration. The means telescope even when the different increments are obtained in separate experiments.

For every label, including sites outside the assigned range,

```math
 g_{ij}|\mathbb E U_{L_j}-w_i/a_j|\le C2^{-L_j},
 \qquad g_{ij}\mathbb E Z_l^2\le C4^{-l}. \qquad (6)
```

In range this follows from (5) and boundedness for the initial term. Below range, passing screen $j$ costs probability at most $`e^{-cC_0(j+1)}`$ and $`w_i/a_j\le C`$. Above range, failing screen $`j+1`$ costs at most $`\exp(-cC_0(j+1)q_i/s_j)`$ and $`w_i/a_j\le C q_i/s_j`$. Choose $`C_0`$ sufficiently large after $`L_0`$ to make $`g_{ij}(1+w_i/a_j)\le4^{-L_j}`$ in either exceptional case. Using only the bounded range of all estimates there proves (6). The constants on the right of (6) can thus be kept independent of $`L_0`$.

For each $`j,l`$ independently average

```math
 N_{jl}=\left\lceil d(1+L_j)4^{L_j-l}\right\rceil
```

replicas of a single signed entry $`a_jZ_l`$ in the retained label's cell, zero if no label was kept or the assignment failed. Sum the averages. At each scale the same distribution of kept labels multiplies every increment. Its total mass is at most one. Thus (6) bounds the total absolute bias relative to the individual part of the target by

```math
 C\sum_{j=K}^J a_j2^{-L_j}\le C\varepsilon\,2^{-L_0}.
```

Each replica hits at most one cell. Independence, (6) and Cauchy–Schwarz bound the squared expected total absolute fluctuation by

```math
 C d\sum_{j,l}\frac{a_j^2 4^{-l}}{N_{jl}}
 \le C\sum_{j=K}^J a_j^2 4^{-L_j}
 \le C\varepsilon^2 4^{-L_0}.
```

This gives the other $`\tau\varepsilon`$ of expected error. The two-part estimate is signed until the final normalization.

Each replica costs at most $`C_\tau(1+j)4^l D_{s_j}`$ including retention, screens on this and higher scales, rounded counts and both precisions. Indeed $`D_{s_j}\ge n`$ and $`D_{s_j}\ge1/s_j`$. Dividing the total by $`d/(T^2u^3)`$ gives at most

```math
 C_\tau\sum_{j=K}^J(1+j)^3 4^{L_j}2^{-3j}
 \le C'_\tau\, 2^{-K}\sum_{i\ge0}(1+K+i)^3 2^{-i/2}
 \le C''_\tau\frac{(1+K)^3}{A}.
```

This proves (4). Independent measurements assigned to many scales may revisit a label. Their durations are all charged. No step assumes the tolerance is bounded below as a function of $n$.
