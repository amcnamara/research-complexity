# What exterior counts can decide with a tied answer

**GUARD · reuse · candidate.** One fixed admissible matrix and one pair of laws defeat every choice after the laws of a count on at least $`\lceil 2M/(g-1)\rceil`$ retained bits, even with a perfect answer at equality. On fewer bits a perfect answer can beat the target on every pair of laws. The price of computation on almost the entire mask at equality determines whether the small exterior works. Below are a sharp single-count estimate, a simultaneous obstruction on linearly many parts, and explicit sufficient prices for escaping them. Using [the separately reviewed positive trial](../l3-review-middle/review.md), a counted partition now gives [one full decision at the upper endpoint](paid.md) under the literal cap. Whether the single test can cost just $`O(M^3)`$ remains open.

## Scope and quantifiers

Use exactly [statement (1)](../../reports/2026-12-29-044629-masks.md#the-sufficient-statement) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2`. Put $`\ell=\log_2 P`$, $`L=\log_2\ell`$, $`M=16P`$, $`h=g`$, $`16\le g\le\ell`$ integral and diverging, $`m=M+2g`$, $`N=2M`$ and $`d=g-1`$. The binary augmented matrix $`[B\mid t]`$ has $m$ rows and $`N+1`$ columns, full row rank, both nonzero row combinations and nonzero dependences of weight above $`M/32`$, and every subset $J$ has rank at least $`\min(m,|J|)-P-3g-\lceil3\sqrt M\rceil`$. A binary positive AND/OR circuit on just the ordinary permissions $T$ must answer

```math
    f(T)=[t\in\mathrm{span}(B_T)]\quad\text{for}\quad
        M\le |T|\lt M+g,\qquad g\le |T|-\mathrm{rank}(B_T)\le7g .
```

Both signs are required with zero error and no advice on weight, rank, flags or bases. To refute a proposed universal test, [choose a single matrix](slices.md) at each sufficiently large order. Take $\mu$ uniform on successful masks of weight $M$ and $\nu$ uniform on failures of weight $`M+d`$, both at nullity $g$. The estimates also hold conditioning on any nonempty selection of allowed nullities on each side. The choices of exteriors, cutoffs and circuits may know the matrix and both laws. The test advantage is its probability of acceptance on $\mu$ minus that on $\nu$. The target is $`\zeta=1/(M g^{1/3})`$. The laws are for this intermediate problem. They are not asserted to arise from the host.

## Boundary for one choice

Retain $r$ positions for the count $X$ and omit the others. Accept above an integer cutoff $i$, reject below it and permit the correct answer at equality. [The exact upper test](counts.md) is then $`\mu(X\ge i)-\nu(X\ge i+1)`$. Let $`V_r`$ minimize over pairs of laws the best such advantage over all retained sets and cutoffs. For the fixed matrix, [equations (10)–(13)](boundary.md) give a hypergeometric formula to exponentially small error for $`r\le 2^{-17}M`$. For $`1/2\le\rho=dr/N\le2`$,

```math
    V_r=(1+o(1))\,\frac{(1-\rho)_+}{\sqrt{(\pi/2)r(1-r/N)}}+o(\zeta).
```

Thus the critical shortfall $`1-\rho`$ for the target is $`(\sqrt\pi+o(1))/(\sqrt M\,g^{5/6})`$. The same laws work for every size and every choice on the upper side. Even a free band of $`w\le(1-\eta)dr/N`$ counts with arbitrary answers leaves advantage at most $`M^{-\Omega_\eta(d)}`$ at fixed $`0\lt\eta\lt1`$. The precision close to the transition uses cancellation of the first-order displacement term, beyond separate approximations of the two probabilities.

Conversely at $`r=\lfloor N/(2d)\rfloor`$ the middle cutoff and a favorable exterior give $`\Omega(\sqrt{g/M})`$ with perfect ties on **every matrix and every pair of laws**, by averaging. An obstruction granting perfect ties at every omission size is impossible. At $`r=0`$ the tie can be the entire decision.

## Stronger exclusions on the same laws

* **Shared positive processing.** [The linear estimate (38)](linear.md) gives advantage at most $`M^{-a_\eta d/q}\le M^{-H}`$ for every fixed desired exponent $H$ and $`q\le\delta_{\eta,H}d`$. Partition after seeing the laws into an extra raw set of size at most $`cM/8`$ and at most $q$ cells of sizes at least $`cM/(32q)`$, $`c=2^{-16}`$. Use any number of cutoffs on any unions of cells, including all $`2^{\Omega_{\eta,H}(g)}`$ exteriors at linear scale. Give every tie arbitrary knowledge even of the true sign. Process all outputs and the extra raw bits jointly by any increasing function, including with shared gates. The same bound holds for nonnegative weighted cell scores with increasing raw additions and the stated relative band widths. It holds for any $`q=o(g)`$ with superpolynomially small advantage. This controls whole decisions in the class, including thresholding many tests.
* **Adaptive disclosure.** [Equation (15)](completion.md) gives $`M^{-\Omega(g)}`$ for arbitrary successive clipped comparisons exposing both signs on tied small blocks, with later choices depending on the entire disclosed pattern. More generally allow antichains of continuations, arbitrary actions after substantial exposure, and arbitrary completions of large counts. For small counts allow any increasing terminal satisfying the restricted Fourier estimate (14). This includes polynomial size layered alternating AND/OR completions through depth $`(1-\delta)\ell/L`$ for any fixed $`\delta\gt0`$, even with literals after specialization. This argument concerns the leaves of one adaptive policy or mixtures of policies. It does not assume a bound on the number of possible histories.

**An additional class of signals.** In both claims one may also expose all whole survival bits from both systems in [the local-table comparison](../../reports/2026-12-29-054629-local-tables.md#the-local-rule-being-tested) at `65893f0bff7ba4f0ca7eda6f6715f6ec64876cf5`, even before selecting a partition or policy, with one fixed combined bank satisfying its budgets. Keep its bounds $`(B_0+1)^R\le 2^{M/1024}`$, $`(p+1)b\le R`$ and $`(p+1)q_{\rm tuple}\le M/256`$ on bank size, rows per group and tuple size with $p$ queries. The support calculation there works for (3) since the cost of conditioning is still $`2^{O(g^2)}`$. On each sign every bank sum in the protected range keeps the required support except on total mass $`2^{-\Omega(M)}`$. The cited survival implication makes all those bits one together. Replace them by constants and apply our bounds to that fixed choice, paying only the two exceptional masses. This allows whole survival signals even with both signs. It does not reveal branch records.

The key gain in (38) is [a conditional coupling of integer counts](translations.md). A compact smoothing kernel has a part with small Fourier support and a signed remainder with zero sum. Terms using few remainders agree across the two measures by the small marginal estimates. The others can be charged just at a crossing of a set's boundary, using short translated paths. This avoids a volume factor growing exponentially with the number of cells. [The original argument](joint.md) and [the square-root improvement](scale.md) give separate checks at smaller scales.

## Prices for a positive completion

[The gate account](price.md) uses a single cost $u$ for each clipped test including its actual tie computation. Let $s$ count the entire positive supplier for one matrix including every test and receiver.

| Sufficient premise on every required matrix | Whole price $s$ |
|---|---|
| For each pair of laws, one $`O(M^3)`$ positive test with advantage at least $\zeta$ | $`O(M^6g^{4/3})`$ by minimax and sampling |
| Perfect middle ties at every exterior of size $`\lfloor N/(2d)\rfloor`$ | $`O(M^2 u/g+M^4/g^2)`$, enough at $`u=o(M^4g^3)`$ |
| One fixed partition into $`g\le q\le 2g`$ parts, with all cutoffs and total worst errors across signs at most $`q-g`$ | $`O(Mu+M^2)`$, enough at $`u=o(M^5g^2)`$ |

For the last row count all levels of each part. Their sum is the raw weight plus the sum of the tied answers. At $`q=g`$ perfect answers give $`|T|+g f(T)`$, separated by a single threshold. Fewer than $g$ perfect rows fail at this readout on the two laws. This pins the **order** in the simultaneous obstruction for all-level single ties on comparable parts. No claim about the optimal constant is needed.

At a known single layer one can supply all signs by positive thresholds, giving a cubic test. On a growing window the direct recursion on cleared signed slots instantiates superpolynomially many states at $`\Theta(M)`$ signed slots. Equation (27) makes this dependence explicit. The following implementation uses the reviewed positive circuit in place of that recursion.

## Priced escape and consequence

Write $`E(z)=2^{37g+O(\sqrt{\log_2 z})}`$. The [published review](../l3-review-middle/review.md#paying-once-for-the-repetitions) of [joined weights](../l3-joined-weights/result.md) gives a packed positive trial with price $`M^3 E(M)`$ and per-word error at most $`2^{-g}`$. This premise, published during this investigation, changes the comparison from the earlier intermediate estimates. The endpoint is already attained in that work. The following uses of the trial are [established here](paid.md).

* For every prescribed count and cutoff after the laws, approximate the ideal tie advantage to within $`M^{-H}`$ for any fixed $H$, still at price $`M^3 E(M)`$. Use both exterior signs of a marked bit to route its two restricted copies. At $`r=\lfloor N/(2d)\rfloor`$ even a single draw suffices with a favorable exterior and seed. Thus every pair of laws admits a positive clipped test of advantage $`\Omega(\sqrt{g/M})`$. Sampling gives an exact supplier of size $`O(M^5 E(M)/g+M^4/g^2)`$. This is within $`O(M^6)`$ at $`g=\lfloor\ell/64\rfloor`$.
* Fix $`g+2k`$ nonempty parts, $`0\le k\le g`$. Share the two restricted copies of a majority through all cutoffs in a part. Use independent choices across parts. At most $k$ tied mistakes per promised word are possible for a suitable fixing of $`O(M/(g(k+1)))`$ repetitions per part. The positive supplier costs $`O(M^2+M^4 E(M)/(k+1))`$. This includes exact ties at $g$ parts. With $`2g`$ parts and $`k=\lfloor g/2\rfloor`$ it gives $`O(M^6)`$ at $`g=\lfloor\ell/32\rfloor`$. The same argument covers odd $g$ by allowing the extra part.

[The transfer (30)](transfer.md) keeps the ordered Lift2 split family, matching, requests, link trees, first-core singleton charge and two whole closures at $`P=16v`$. Count each physical binary AND or OR and unary NOT once, including input signs and shared producers. With $`D=1+\lfloor P/g\rfloor`$ the deterministic construction costs $`O(D^2(s+1)+D^3+P^2)`$ gates and $`\lceil\log_2D\rceil`$ NOTs. At either displayed exact supplier price and its specified width it fits strictly below $`P^8`$ eventually. With the error of one counted partition trial included inside the grid repetitions, the cost is $`O(P^5 E(P)/g+P^4/g^2+P^3)`$.

For every fixed $`a\gt5`$, take $`g=\lfloor\theta\ell\rfloor`$, $`0\lt\theta\le1`$, $`37\theta\lt a-5`$. This yields $`\ell-L+O_a(1)`$ NOTs on all sufficiently large orders. At $`g=\Theta(\sqrt\ell)`$ we get the upper midpoint and for slower divergent $g$ a saving of $`\log_2 g-O(1)`$. The unscaled choice $`g=\lfloor\ell\rfloor`$ has a sufficient estimate at degrees above 42. The upper uses the supplied graph. The three original lower premises of induced packing, full Index lifting and connected odd rational degree give, with the upper, $`K_a(P)=\ell-L+O_a(1)`$ for $`a\gt5`$. In particular the unrestricted lower midpoint and the rival stronger lower endpoint are excluded at eight. There is no improvement to the reviewed unrestricted order, no need for any subsequence or extra input promise, and no degree-five conclusion.

**First missing lemma and next decision.** The ideal single-count target is met at $`M^{3+o(1)}`$ when $`g=o(\ell)`$. This does not imply a bound of $`O(M^3)`$. Test whether one can thin the paid trial on a selected small exterior down to a truly cubic positive tie computation, preserving just the margin on the given laws. A price obstruction must constrain the computation on the tied inputs. It cannot follow from counting alone. [Checks and attribution](checks.md) distinguish the proof, computational coverage and prior work.
