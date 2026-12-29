# Three lists with injective address tables

This estimate supplies the two changes in [the full search comparison](search.md#lower-bounds). The unrestricted [three-list argument](../bit-unary-batches/batches.md) at `b69c129030a0a7d4738e10e327be5a515ccaa1bb` changes unused rows of the middle and last tables after drawing with replacement. Those changes can violate injectivity. Here the counting input is already injective and no change of the inner two tables is needed.

## Statement and schedule

Use the address notation of [the two systems](search.md#two-independent-address-systems). Fix a deterministic three-list tree with total budget $Q$ on all histories. Each test is a Boolean predicate of a single table entry in one system or a function of the signs and the specified probe. First-list predicates on $`\alpha`$ are independent of the signs. After that list we may disclose all signs. Predicates in a list are fixed before its replies. Each row's cell is the set of all labels giving its actual replies to its own tests, with no injectivity or cycle constraints imposed on the cell.

There are fixed constants with $`Q=\lfloor c n\log_2 n\rfloor`$, $`c\gt0`$, such that for sufficiently large $n$ both systems can be intact with a $`\gamma`$ row in **each** whose three-list cell contains an unused address. To prove this we sample the two intact systems independently after fixing all signs. For one system we bound failure uniformly conditional on *any* full values of the other one. With that side data fixed, the remaining lists are still legitimate lists on the system being considered. A union bound then suffices.

Write $`J=\gamma(C)`$ and $`K=\beta(J)`$. Under the intact law $`\mathcal D`$ choose independent uniform injections $`\gamma,\beta`$. On $K$ send the labels under $`\alpha`$ to the $n$ live labels by the unique bijection realizing a uniform single cycle $h$. On its complement use an independent uniform injection into the dead labels. The challenge is that reading which $`\alpha`$ rows are live identifies **exactly** $K$. Conditioning directly on all the hidden addresses would destroy the independence needed for the last list.

The proof uses two different projections.

* The cells of $`\beta`$ through list two depend only on $`\gamma,\beta`$ and **first** replies on $`\alpha`$. A permutation estimate bounds the information cost of those replies. This gives an upper bound on the total mass that the used $`\beta`$ cells put on $K$.
* To study the final $`\gamma`$ cells, disclose all of $`\alpha`$, but keep only the cells through list two on $`\beta`$. These data and the actual $`\gamma`$ already determine all three lists. The mass bound makes the likelihood comparison affordable even after disclosing $K$.

## A quantitative row estimate

Use the sampling argument of [the simultaneous row estimate](../bit-unary-batches/cells.md) at `b69c129030a0a7d4738e10e327be5a515ccaa1bb`. Here is the version with constants needed below. For $n$ independent uniform rows in an alphabet of $`s n`$ symbols, set each row vector equal to the uniform distribution on its cell, or to zero if its cell has size below $`\sqrt n`$. For $t$ lists let $`H_j`$ be the maximum, over **all** sets of at most $n$ symbols, of the sum of their masses after $j$ lists. Take constants with $`a_0\ge1/s`$ and $`a_j\gt 2e a_{j-1}`$. Then

```math
\Pr\{H_t\ge a_t n\}
\le \sum_{j=1}^t \exp(o(n))
  \left(\frac{2e a_{j-1}}{a_j}\right)^{a_j n/2}.
\qquad (1)
```

To verify this, condition on a good history through list $`j-1`$. The rows remain independent uniform on their cells, since agreeing on all recorded predicates also reproduces the lists. For any fixed set the next total is a sum of independent variables in $`[0,1]`$ of aggregate mean at most $`a_{j-1}n`$. Deleting small cells can only decrease this mean. For $`e^\lambda=a_j/(2a_{j-1})`$, apply $`e^{\lambda x}\le 1+x(e^\lambda-1)`$ and Markov at $`a_j n/2`$ to get the indicated power.

Once the next list is fixed, the possible vectors over all rows form a pool of size at most $`n(1+s\sqrt n)`$ by disjointness within rows. From every ordered sample of $`\lceil n^{3/4}\rceil`$ vectors with replacement list the heaviest $n$ coordinates of its mean. There are $`\exp(o(n))`$ such lists of coordinates. For each realization, sampling from its actual rows has expected squared Euclidean error in the mean at most $`1/(\lceil n^{3/4}\rceil\sqrt n)`$, by independence and the squared norm bound. Thus some sample has sum of absolute errors at most $`\sqrt{sn/(\lceil n^{3/4}\rceil\sqrt n)}=o(1)`$. Optimizing on it and returning to the actual mean loses at most twice this error. If $`H_j\ge a_jn`$, a listed set therefore reaches $`a_j n/2`$. Sum over first failures. The error terms are uniform over choices of the earlier history.

Separately, if there are $`r n`$ independent rows and at most $Q$ binary tests in all, the chance that at least $`\eta n`$ final cells have size below $`\sqrt n`$ is at most

```math
2^{Q+rn}n^{-\eta n/2}.\qquad (2)
```

Pad early stops and take a union over reply strings and affected row sets. For each specified cell the original row lands there with probability at most $`1/\sqrt n`$. This applies for any fixed $`s\ge1`$.

## Constants and first replies

All logarithms in exponent estimates are natural except where a base is indicated.

1. For three lists choose $`a_3=1/4`$ and choose the preceding positive constants backwards so that the powers in (1) are each at most $`e^{-25n}`$. Take an integer $`L\ge2`$ with $`1/L\le a_0`$.
2. Take integers $`M\ge\max(10000,2L,L^2)`$ and $`H\ge64 M^3`$. Put $`\epsilon=1/(32M)`$, $`\tau=1/(100 M(1+\ln H))`$ and $`c=\tau/16`$.
3. For the first list partition $Z$ at every $`\alpha`$ row by its masks. In both systems choose the signs so every part $F$ of size at least $`\sqrt n`$ has at most $`(1+\epsilon)|F|/H`$ live labels. Indeed the live count under independent uniform signs is a sum of independent indicators over groups of mean $`|F|/H`$ in total. Its upper tail is at most $`\exp(-\epsilon^2 |F|/(3H))`$ by the exponential moment bound. A union over at most $`2MH n^{3/2}`$ such parts works. These signs are now fixed.

For later use, under independent uniform $`\gamma`$ rows in $B$ with any fixed independent side data the probability that at least half the three-list cells are contained in $J$ is at most $`e^{-20n}`$. Apply (1) with the first set of constants and (2) with $`\eta=1/4`$. Every confined row outside the small cells contributes one to the mass for the set $J$ of at most $n$ addresses. This works even for a set chosen from the rows themselves.

## First projection, the permutation cost

Fix both $`\gamma,\beta`$ injections and consider the first replies $Y$ on $`\alpha`$. At each $`a\in A`$ denote the selected part by $`F_a`$. Use as reference independent uniform $`\alpha`$ values in $Z$. We show that, except for the event of at least $`\tau n`$ small parts, the probability ratio on $Y$ under $`\mathcal D`$ to this reference is at most $`e^{n/M}`$. The exceptional event has probability $`o(1)`$ under $`\mathcal D`$, uniformly over the two injections.

Write $`(p)_q=p(p-1)\cdots(p-q+1)`$. For the $`(M-1)n`$ unused rows, dropping the dead and distinct restrictions in the numerator costs at most the ratio

```math
\frac{(Hn)^{(M-1)n}}{((H-1)n)_{(M-1)n}}
\le (1-M/H)^{-Mn}\le \exp(2M^2 n/H).
```

For the $n$ used rows a coarse ratio bound is $`n H^n n^n/n!\le n(eH)^n`$. Indeed imposing a cycle instead of an arbitrary bijection costs at most $n$, and using independent uniform live targets before requiring a bijection costs the other factors. Multiplying these estimates into (2) with $`r=M,\eta=\tau`$ makes the exceptional probability tend to zero since $`c\lt\tau/2`$.

For the sharper estimate let $`d_a`$ be the number of live labels in $`F_a`$ for $`a\in K`$. If any such count is zero the ratio vanishes. Otherwise the number of compatible bijections is at most $`\prod_{a\in K}(d_a!)^{1/d_a}`$ by Brégman's inequality. For completeness, use [Radhakrishnan's entropy proof, JCTA 1997](https://doi.org/10.1006/jcta.1996.2727). Reveal a uniform compatible bijection in independent uniform random row order. The chain rule bounds the logarithm of the count by the expected sum of the logarithms of the available option counts. For any fixed bijection, the rank of a row among the owners of its $`d_a`$ permitted labels is uniform. Its available count before exposure is thus uniform from one to $`d_a`$, giving the claimed product. Zero compatible bijections are trivial.

Dividing by the reference probability, using $`n!\ge(n/e)^n`$ and including the cycle restriction, bounds the used ratio by

```math
n\prod_{a\in K}\frac{eH(d_a!)^{1/d_a}}{|F_a|}.
```

For large parts each factor inside the product is at most $`1+2\epsilon`$ for sufficiently large $n$. Indeed $`(d!)^{1/d}`$ is increasing, so substitute $`d=\lceil(1+\epsilon)|F_a|/H\rceil`$ and use $`(d!)^{1/d}=(1+o(1))d/e`$ uniformly for these sizes. For small parts use $`eH`$. Thus on the nonexceptional replies the log ratio including unused rows is at most

```math
\ln n+2\epsilon n+\tau n\ln(eH)+2M^2 n/H\lt n/M.\qquad (3)
```

## How much the middle cells see

Let $`E_b`$ be the full $A$ cell of row $b$ of $`\beta`$ through list two. Define

```math
X=\sum_{b\in J}\frac{|E_b\cap K|}{|E_b|}.
```

We claim $`X\le5001 n/M`$ with probability $`1-o(1)`$ under $`\mathcal D`$. Fix $`\gamma`$ and all **unused** $`\beta`$ entries outside $J$. Under $`\mathcal D`$ the remaining entries, before observing $Y$, are a uniform injection into the remaining alphabet $`A_0`$ of size $`(M-L+1)n`$. The event in question is determined by those entries and $Y$, as list two is fixed before the second replies on $`\alpha`$. Discard the exceptional event of (3). For the remaining probability one may replace $Y$ by independent reference replies at cost $`e^{n/M}`$. Replacing the used injection by independent uniform entries in $`A_0`$ costs at most $`|A_0|^n/(|A_0|)_n\le e^{2n/M}`$, using $`-\ln(1-x)\le2x`$ for $`0\le x\le1/2`$ and summing the losses. No conditioning on the new replies is used to assert independence under the old law.

Under this reference, condition on $Y$. The used rows now form a two-list experiment on $`A_0`$ with cells $`E_b\cap A_0`$. Replacing $`E_b`$ by these cells can only increase their fractions on $K$, since $`K\subseteq A_0`$. Use (1) afresh at levels

```math
a_0=2/M,\qquad a_1=100/M,\qquad a_2=5000/M .
```

Both powers are at most $`e^{-100n/M}`$, since $`2e/50\lt e^{-2}`$. Use (2) with $`\eta=1/M`$ for the small cells. With failure at most $`e^{-50n/M}`$ for sufficiently large $n$, the large cells put at most $`5000n/M`$ mass on any set of size at most $n$, including $K$. Small cells add at most $`n/M`$. This probability absorbs both comparison factors above. Averaging proves the claim. Restricting the comparison to the used rows avoids paying for all the unused rows to be distinct at this step.

## Second projection, before the final answers

Use a different reference $`\mathcal R`$. Draw $`\gamma,\beta`$ with independent uniform entries in their full alphabets. Independently draw a uniform $n$-element set $`K_0`$ in $A$. Map it by $`\alpha`$ bijectively and uniformly to the live labels, with the other entries a uniform injection into dead labels. Under either law the preimage of live labels is visible from all of $`\alpha`$. Denote it by $`K_0`$ also under $`\mathcal D`$, where it equals $K$.

Project to $`(\gamma,\alpha,(E_b)_{b\in B})`$. This determines the tests of $`\gamma`$ through all three lists. Indeed after fixing $`\gamma,\alpha`$, any choices of $`\beta(b)\in E_b`$ reproduce the first replies and hence the second list and its replies, which determine the third list. Conversely reproducing those replies forces precisely these memberships. Thus the reference counts for the middle entries factor over the $`E_b`$. On every projected outcome possible under $`\mathcal D`$, the probability ratio to $`\mathcal R`$ is at most

```math
\frac{(Ln)^n}{(Ln)_n}\,
\frac{(Mn)^{Ln}}{(Mn)_{Ln}}\,
n\binom{Mn}{n}
\prod_{b\in J}\frac{|E_b\cap K_0|}{|E_b|}.\qquad (4)
```

The first two factors pay for injectivity. The next factors pay for the cycle and prescribing the live preimage set in place of the independent one. In counting compatible middle entries we keep only the necessary memberships $`\beta(b)\in K_0`$ for $`b\in J`$, dropping distinctness and all finer restrictions. This gives the product. It is essential here that the projected data omit the last replies on the middle entries.

On outcomes with $`X\le5001 n/M`$, the product is at most $`(5001/M)^n`$ by the arithmetic-geometric mean inequality, since $`|J|=n`$. The first two factors are at most $`e^{n/L}`$ and $`e^{L^2n/M}`$ respectively. Using $`\binom{Mn}{n}\le(eM)^n`$ bounds (4) by $`e^{13n}`$ for large $n$.

Under $`\mathcal R`$, condition on the entire independent $`\alpha,\beta`$. The $`\gamma`$ rows are independent uniform and face three lists as above. Hence confinement of at least half of them to $J$ has probability at most $`e^{-20n}`$. This event is determined on the projection. By (4) and the mass estimate its probability under $`\mathcal D`$ is at most $`e^{-7n}+o(1)`$. In particular, with high probability some row admits a spare. This proves the assertion for one system uniformly in the fixed side data, and hence simultaneously for both.

Changing just that row to such a spare leaves its replies in all three lists unchanged. Every remaining parameter is fixed. Thus the lists and all other replies are preserved successively, even if last-list tests read much more about $`\beta`$ than was used in (4). The argument gives existence against each exact tree. It makes no distributional error claim.
