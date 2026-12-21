# Describing an entire weak Gaussian three-spin law

DEPEND · j20-depend-spin-description · 21 December 2026 UTC · start `80f1cf846`. Hand proof with finite and partial Lean checks. Independent review and priority open.

## The price when the decoder lacks the disorder

Take the [same target](j20-depend-spin-information.md) as `d0625f397`. Let $x$ range over $n$ signs under uniform law $U$. Index $`\phi(x)`$ by the unordered triples of distinct sites, with entry $`\prod_{i\in e}x_i`$ at triple $e$. Set

```math
 d=\binom n3,\quad \beta=n^{-1/8},\quad \kappa=\beta/n,\quad  v=\kappa^2d,\quad G\sim N(0,I_d),\qquad  P_G(x)=2^{-n}\exp\{\kappa G^\top\phi(x)-\psi(G)\},
```

where $`\psi(G)=\ln\mathbb E_U \exp(\kappa G^\top\phi)`$. The decoder and code are fixed before $G$ is drawn. The encoder sees $G$ exactly once and sends a description with a worst-case bit cap. The decoder may reproduce **any** word law. Computation, the public codebook and independent randomness are free, including shared seeds independent of $G$. Success means the law conditional on the chosen description and code randomness is within TV $`1/8`$ of $`P_G`$. Fresh word generation uses its own randomness. Require success with probability at least $`2/3`$ over disorder and code choices. There is no sample access to the unknown law.

The optimal bit cap is

```math
 B_*=\tfrac d2\log_2 v+O(d)  =\tfrac38\binom n3\log_2 n+O(n^3).  \qquad (1)
```

This also holds for any fixed success threshold strictly between zero and one. The proof below gives success tending to one above the upper estimate and tending to zero below the lower estimate, with appropriate absolute constants in the additive term.

The earlier sublinear private address price assumes both parties already know the disorder and the component list. That result chooses a component for **one random draw** with error on the mixture. Here the decoder must acquire an accurate law after the message. A description can be reused without further messages. For $k$ independent draws its TV guarantee only gives the product bound $`1-(1-1/8)^k`$ by coupling. Independent descriptions can be concatenated with additive length. Reproducing a law and matching a single output averaged over messages have different quantifiers. Under the averaged criterion alone the encoder could simply send one sampled word in $n$ bits.

The prediction of order $`n^3\ln n`$ was made after exposure to `d0625f397` and the proposed cubic-feature row test. The adversarial cases are a center with holes or severe dependence among the rows it favors. The leading term comes from counting conditional widths down to a small residual dimension. Logs in proofs are natural unless marked.

## Upper bound by independent unbiased rounding

Work on $`\|G\|_2\le 2\sqrt d`$, which has probability tending to one by the law of large numbers. Take mesh $`a=1/(4\sqrt v)`$ and round each coordinate independently to its adjacent mesh points with probabilities preserving the mean. Put $`E=\widehat G-G`$. Every possible output lies in the ball of radius $`3\sqrt d`$ for large $n$.

For each fixed word, $`\kappa E^\top\phi(x)`$ is a sum of independent centered variables with summand range length at most $`\kappa a`$. Hence

```math
 \mathbb E_E D(P_G\Vert P_{\widehat G})  =\mathbb E_E\left[\ln\mathbb E_{P_G} e^{\kappa E^\top\phi}  -\mathbb E_{P_G}\kappa E^\top\phi\right]
 \le \ln\mathbb E_{P_G}\mathbb E_E e^{\kappa E^\top\phi}  \le d\kappa^2 a^2/8=1/128 .
```

This uses Jensen and Hoeffding's lemma. There exists a rounding within TV $`1/16`$ by Pinsker. Choose a best rounding deterministically, breaking ties by index. This is an existence proof with unrestricted computation.

All grid points in the indicated ball form one fixed codebook. Their disjoint half-open mesh cubes lie in the ball of radius $`4\sqrt d`$. Its volume is at most $`e^{8d}(2\pi)^{d/2}`$ by integrating $`e^{-\|x\|^2/2}`$ over that ball. Dividing by $`a^d`$ gives at most $`e^{O(d)} v^{d/2}`$ entries. Use any default entry outside the typical set. This proves the upper estimate without a coordinatewise maximum penalty.

## Geometry of the feature rows

Let $`\Pi`$ be any orthogonal projection in $`\mathbb R^d`$ of rank $`r\ge d/\ln n`$. For $`Y=\|\Pi\phi(X)\|_2^2`$ and $`X\sim U`$,

```math
 \mathbb E_U Y=r,\qquad Y\le d,\qquad  U\{Y\ge r/2\}\ge r/(2d).
```

Distinct triple characters are orthonormal, so the expectation is the trace. The last inequality follows by splitting at $`r/2`$. If two words differ in $k$ bits, their feature rows differ in at most $`k\binom{n-1}{2}`$ signs. Thus

```math
 \left|\|\Pi\phi(x)\|_2-\|\Pi\phi(y)\|_2\right|^2  \le\|\phi(x)-\phi(y)\|_2^2\le 12 k d/n .
```

The high set $`Y\ge r/2`$ and low set $`Y\lt r/4`$ are therefore separated by Hamming distance at least $`\ell=nr/(300d)`$, since $`(1/\sqrt2-1/2)^2\gt 12/300`$.

Under $U$ the distance to the high set changes by at most one on any coordinate flip. Bounded differences gives each one-sided tail at distance $u$ from the mean at most $`\exp(-2u^2/n)`$. The mean must be below $`\ell/2`$ for large $n$, since otherwise the high set would have mass at most $`\exp(-\ell^2/(2n))\lt 1/(2\ln n)`$. Consequently the low set has mass at most $`\exp(-\ell^2/(2n))`$.

Restrict the disorder to

```math
 \mathcal T=\left\{G:\max_x|\kappa G^\top\phi(x)|\le2\sqrt{nv}\right\}.
```

Each score is centered normal of variance $v$. A union bound makes the exceptional probability at most $`2^{n+1}e^{-2n}`$. On $`\mathcal T`$, $`|\psi(G)|\le2\sqrt{nv}`$ and $`\ln(P_G/U)\le4\sqrt{nv}=O(n^{7/8})`$. This is $`o(n/\ln^2 n)`$. It follows for every $`G\in\mathcal T`$ that

```math
 \sup_{\Pi:\,\mathrm{rank}(\Pi)\ge d/\ln n}  P_G\{\|\Pi\phi(X)\|_2\lt \tfrac12\sqrt{\mathrm{rank}(\Pi)}\}=o(1).  \qquad (2)
```

All constants are uniform. This controls the mass of a bad set for **each** subspace, with no assertion that one word works simultaneously for all subspaces.

## One arbitrary center covers little disorder

Fix an arbitrary law $Q$ before seeing $G$. Define $`\mathcal C_Q=\{G\in\mathcal T:\mathrm{TV}(P_G,Q)\le1/8\}`$. We will prove

```math
 \Pr_G(\mathcal C_Q)\le e^{O(d)} v^{-d/2}  \qquad (3)
```

with a bound independent of $Q$. Draw $`k=d-\lceil d/\ln n\rceil`$ independent words from $Q$ for this proof only. At step $j$ let $`r_j=d-j+1`$. Require two conditions.

1. The Euclidean distance of the new feature row to the span of all earlier rows is at least $`\sqrt{r_j}/2`$.
2. The word has positive $Q$ mass and $`|\ln(P_G(x)/Q(x))|\le\ln2`$.

For any $`G\in\mathcal C_Q`$ and any fixed earlier history, the first test fails under $Q$ with probability at most $`1/8+o(1)`$ by (2) since the perpendicular space has rank at least $`r_j`$. The second fails under $Q$ with probability at most $`3/8`$. Indeed on $`P_G\lt Q/2`$ the deficit $`Q-P_G`$ pays half the $Q$ mass, and on $`P_G\gt 2Q`$ the surplus $`P_G-Q`$ pays all of it. No bound on the logs at the remaining words is used. Thus all tests pass with conditional probability at least $`3^{-k}`$ for large $n$.

Reverse the order of integration. Fix a sequence of positive-mass words with rows $`y_j`$ passing the geometry tests. Partition the possible values of $`\psi(G)`$ on $`\mathcal T`$ by integer part $h$, giving only $`O(1+\sqrt{nv})`$ bins. For each bin all ratio tests imply

```math
 \left|\kappa G^\top y_j-\left(h+\ln(2^n Q(x_j))\right)\right|\le1+\ln2  \quad (1\le j\le k).
```

Work under the original Gaussian law **without conditioning on the bin**. Gram–Schmidt on these fixed rows gives independent standard normal coordinates of $G$. Given the first $`j-1`$, the next score is normal with a known shift and standard deviation at least $`\kappa\sqrt{r_j}/2`$. All earlier inequalities are measurable in the earlier coordinates. The normal density bound and multiplication therefore cost at most

```math
 \prod_{j=1}^k\frac{C}{\kappa\sqrt{r_j}}  =C^k v^{-k/2}\exp\left(\tfrac12\sum_{j=1}^k\ln(d/r_j)\right)  \le e^{O(d)}v^{-d/2}.
```

Indeed $`\sum_{r=1}^d\ln(d/r)\le d`$ by integration, and $`(d-k)\ln v=O(d)`$. This product argument uses the successive perpendicular distances. There is no need for a lower bound on the smallest singular value of the entire matrix.

Union over the polynomially many bins, then average over the words drawn from $Q$. The lower probability $`3^{-k}\Pr_G(\mathcal C_Q)`$ from the forward order gives (3). A zero entry of $Q$ cannot appear in the row experiment. The exceptional event $`\mathcal T^c`$ is charged once for all centers.

## Coding conclusion and comparisons

For bit cap $B$, after fixing code randomness independent of $G$, there are at most $`2^{B+1}`$ reproduction laws, allowing all lengths through $B$. Randomized encoding cannot beat the event that some center works. Any fresh sampling coins used to realize a specified output distribution are integrated in that distribution. Hence success is at most

```math
 2^{n+1}e^{-2n}+2^{B+1}e^{O(d)}v^{-d/2}.
```

Averaging over code randomness preserves the same bound. This proves (1). The estimates of the hidden constants need only the specified TV and success thresholds.

[Kostina and Verdú, Theorem 8, (60)–(63)](https://arxiv.org/pdf/1102.3944#page=6) give a general finite-blocklength lossy source converse via testing and reproduction balls. Here the source is the entire Gaussian tensor and distortion is TV on its Gibbs law. We use the elementary union argument on a common typical set. The model-specific task is the small-ball bound (3) and matching rounding precision. The law-space distortion need not control Euclidean distance between arbitrary coefficient pairs.

[Klivans and Meka, Theorem 7.2](https://arxiv.org/pdf/1706.06274#page=16) uses iid words to recover an identifiable interaction graph with a width-dependent guarantee. [Daskalakis, Kandiros and Yao, Theorem 28](https://arxiv.org/pdf/2511.21008#page=25) estimates a pairwise Ising interaction matrix from samples under their Assumption 17. Neither observation model describes coding the known random tensor to an unrestricted receiver. In particular the row experiment here is internal to a covering argument. No learning or detection conclusion follows. A sharper additive term or a result beyond the stated weak scaling is open. No priority claim.

## Checks

The [finite tests](j20-depend-spin-description.py) check 136 successive cubic feature projections, the pivot product and conditional log windows through exact ratios, including 54 close centers with holes. The [Lean file](j20-depend-spin-description.lean) checks the bad-ratio mass, projection separation and rounding constant. The Gaussian bounds, asymptotics and comparison to other coding models are handwritten. Independent review open.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-depend-spin-description.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-spin-description.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
