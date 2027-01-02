# The three-coordinate correction at a zero cut

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · [exact replay](triple.py) · [registered test](../../../../MODEL.md) · [formula lower bound](rows.md)

One observable family has a closed rule for every reveal history. On general inputs even a **positive** correction with exact pair recovery can destroy cut safety in a single step. This happens both for extrapolation of the proposed linear correction and, more widely, for every relative-interior choice of an extension to any proper number of positions.

## The rule being tested

Use the ordered pair law $P$, singleton law $`\mu`$ and $`W_{ij}=P_{ij}/(\mu_i\mu_j)`$ on positive labels from [the model](../../../../MODEL.md#conditioning-and-a-terminal-cut-test). Distinct positions have the same label space. In this section $s$ is the number of slots. Following [Kurz, aiXiv 2701.00878v1, January 2027, section 2, equations (4)–(5)](https://aixiv.online/pdf/2701.00878v1#page=3), put

```math
 V_{ijk}=\mu_i\mu_j\mu_k W_{ij} W_{ik} W_{jk},\qquad
 T_{ijk}=V_{ijk}(1+b_{ij}+b_{ik}+b_{jk}).                              \qquad (1)
```

Here and below we take the same symmetric correction in each block when giving an explicit solution. To enforce the marginal, solve

```math
       \sum_k \mu_k W_{ik} W_{jk}(1+b_{ij}+b_{ik}+b_{jk})=1.             \qquad (2)
```

The equation even at a zero pair can be imposed separately whenever $`\sum_k\mu_kW_{ik}W_{jk}\gt0`$ because the variable for a zero pair occurs nowhere else with nonzero weight. Identical blocks give the equal singleton integrals required there. The triple array, if it exists, is unique for (1) and the three prescribed pair marginals, even allowing distinct correction blocks. Indeed the difference equals $V$ times a sum of pair functions. Its pairing with that sum is zero by the marginals, hence the sum vanishes wherever $V$ is positive.

A nonnegative solution gives the tentative child after revealing $i$ by

```math
 h_j^{(i)}=z_{ij}/h_i,\qquad
 z_{jk}^{(i)}=(s-1)(s-2)T_{ijk}/\mu_i .
```

Its singleton and degree equations and the weighted average $`(s-2)z/s`$ follow by summing out one coordinate. At a tie $F(S)=0$, safety of all these children requires $`T(S,S,S)=0`$. In fact the total hit contribution is $`\binom{s-1}{2}T(S,S,S)`$. Each miss child must have loss zero there as well.

**Source boundary.** Theorem 2 of [the preprint, pp. 1–2](https://aixiv.online/pdf/2701.00878v1#page=2) uses either $`9s/2-5`$ or $`4s-5+2\sum_{i=3}^{s-1}1/i`$ in the reciprocal density allowance. The [sprint notes](../../../../SOURCES.md#pair-marginals-and-designs) and `controls.py` use a different harmonic sum. The conclusion about the diagonal still holds for $`s\ge4`$, since both printed denominators exceed $3s-1$. At $s=3$ the harmonic version allows a uniform nine-label law. Only the ansatz is used here, outside the theorem's sufficient range. No negative example disputes the theorem.

## A closed family, including both opening controls

Partition positive labels into $`m\ge s`$ groups. Choose $s$ distinct groups uniformly, then independently choose one representative in each selected group with fixed conditional probabilities $`p_i`$ summing to one within each group. For $`s\ge3`$ the observed laws satisfy

```math
 \mu_i=p_i/m,\qquad
 W_{ij}=\begin{cases}
  0 & \text{in the same group},\\[0pt]
  m/(m-1) & \text{in different groups}.
 \end{cases}
```

Set $`c=(m-1)^2/[m(m-2)]`$. Off groups take $`b=(c-1)/3`$, and within a group take $`(m-1)/m-1-2b`$. The uncorrected multiplier sum $`\sum_k\mu_k W_{ik}W_{jk}`$ equals $1/c$ across groups and $`m/(m-1)`$ within one, verifying (2). Hence on distinct groups $`T_{ijk}=p_i p_j p_k/[m(m-1)(m-2)]`$. The child simply removes the revealed group, with $s,m$ each reduced by one and all remaining $`p_j`$ unchanged. These equations prove parent recovery at every history, down to the ordinary two-slot distribution.

Singleton groups give the uniform diagonal-free example. For the two parity inputs use three groups with two equiprobable choices each and $s-3$ singleton groups. The resulting common representative assigns the three designated zero bits inclusion probability $1/8$. The two generating laws give $1/4$ and zero. The rule therefore succeeds without guessing which law was supplied.

**Paying for recognition.** Reject negative entries after exact subtraction. Accept zero. On positive total $`D=\sum_{i\lt j}Y_{ij}`$ set $`d_i=\sum_{j\ne i}Y_{ij}`$. Discard zero rows. Use zero pairs including the diagonal as the proposed equivalence relation. Check transitivity, count the least indices of classes to get $m$, require $`m\ge s`$, and test

```math
 m\sum_{j\sim i} d_j=2D,\qquad
 2D(m-1)Y_{ij}=m d_i d_j\quad(i\not\sim j).
```

These tests are sufficient since $`p_i=m d_i/(2D)`$ reconstructs the displayed law. At $s=r$ with field width $L=dJ$ a direct implementation takes $`O(k^3(L+\log k)^2)`$ Boolean gates by schoolbook products and additions. All intermediate integers have $`O(L+\log k)`$ bits. Counters, comparisons, class flags and sums fit that bound. The nested loops generate the gates uniformly in polynomial time, with polynomial bit cost for the grid constants by the integer powers and bit lengths in [the sprint controls](../../../../controls.py). Bounded fan-in AND and NOT gate constraints plus the cube cost $`O(k^3(L+\log k)^2+N)`$ inequalities with bounded integer coefficients. The test handles every cancellation representing each input. It certifies only this subclass and zero. Failure of recognition on other nonnegative arrays needs another test.

There is no traversal in this bound. A path is specified implicitly by its deleted groups, requiring at most $m$ flags. With $t$ deletions there can be $`\binom mt`$ distinct supports. The proof by closure avoids checking separately which of those histories works. This is an example of the difference between a short rule and a short [explicit library](library.md).

## A positive fit with a negative child

For every $`s=r\ge5`$ take blocks $A,B$ of sizes $a=s,b=2s$. A genuine mask takes exactly two uniform labels from $A$ and $u=s-2$ from $B$, independently. Thus $F(A)=0$. On distinct labels the two singleton probabilities per position are $`p=2/(sa), q=u/(sb)`$. The three pair densities are

```math
 W_{AB}=\frac{s}{s-1},\quad
 W_{AA}=W_{AB}\frac{a}{2(a-1)},\quad
 W_{BB}=W_{AB}\frac{(u-1)b}{u(b-1)} .
```

For a specified ordered pattern of three positions with $j$ in $A$, denote by $`v_j`$ its total under $V$ and by $`t_j`$ its true probability. With $`(x)_j`$ the falling factorial,

```math
 v_j=(a)_j(b)_{3-j}p^j q^{3-j}
 W_{AA}^{\binom j2}W_{AB}^{j(3-j)}W_{BB}^{\binom{3-j}2},\qquad
 t_j=\frac{(2)_j(u)_{3-j}}{(s)_3}.
```

All $`v_j`$ are positive. Cancellation gives, writing $`w_j=t_j/v_j`$,

```math
 w_3=0,\quad w_1=w_2=\frac{(s-1)^2}{s(s-2)},\qquad
 0\lt w_0=w_1\frac{1-(u-1)^{-2}}{1-(b-1)^{-2}}\lt w_1.
```

Any symmetric, block-invariant fit with these pair marginals has pattern masses $`t_j+(-1)^{3-j}x`$ since the sums of consecutive entries are prescribed. For (1) the ratios of these masses to $`v_j`$ must have zero third difference, as they are quadratic in $j$. Conversely the three pair types span all quadratics on these four points, so this is sufficient. Thus

```math
                 x=\frac{w_0}{\sum_{j=0}^3\binom3j/v_j}\gt0.
```

In fact $`x\lt t_0`$ and $`x\lt t_2/3`$, so **every distinct triple is positive**. The diagonal equations can be filled in as above. The total hit contribution at $A$ is $`\binom{s-1}{2}x`$. Every $B$-child has the same loss, namely $`-\binom{s-1}{2}xs/u`$. At $s=5$ the values are $`x=243/37310`$ and $`F^{(i)}(A)=-243/3731`$ for $`i\in B`$. The genuine input itself is the $t=2$ boundary control.

This failure persists for **every** fit minimizing $`\sum_{ijk:V_{ijk}\gt0} V_{ijk}\phi(T_{ijk}/V_{ijk})`$ over nonnegative triple laws with the prescribed pair marginals, for continuous strictly convex $`\phi`$ on $`[0,\infty)`$ differentiable on the positive axis. Symmetry and strict convexity force the unique fit onto the same line. At $x=0$ the right derivative is $`\phi'_+(0)-3\phi'(w_2)+3\phi'(w_1)-\phi'(w_0)\lt0`$, allowing $`-\infty`$. Feasibility permits small positive $x$ and forbids negative $x$. This includes least squares relative to $V$ and maximum entropy, since $`\log V`$ on its support is a sum of pair and singleton functions whose expectations are fixed.
## Moving to any proper number of positions

There is a second example without a deterministic block count. For $`r\ge4`$, use the same blocks of size $r,2r$. Mix the uniform masks with one and two $A$-hits equally. More generally give weight $`\epsilon`$ to the formal count $3/2$ in [the boundary control](../../../../MODEL.md#opening-controls) and weight $`1-\epsilon`$ to this genuine mixture, where $`0\le\epsilon\le1/r`$. The formal rule at general $r$ uses the pair masses proportional to the falling factorials of the two counts. Explicitly, with $`a_0=3/2`$, $`b_0=r-a_0`$, set

```math
 Z_A=\tfrac12-\epsilon/8,\quad Z_{AB}=(r-1)a_0-2Z_A,\quad
 Z_B=\binom r2-Z_A-Z_{AB}.
```

Spread each total uniformly over its edge type. The singleton totals are $`a_0,b_0`$. The loss on $A$ is $`-\epsilon/8`$. Pair entries are strictly positive. The covariance is positive definite on contrasts to the all-ones vector. Indeed each within-block contrast has eigenvalue equal to the singleton mean minus the within-block pair weight, positive by the formulas. On block constants the count covariance is $`(1-\epsilon)/4`$ times the two-by-two matrix with diagonal one and off-diagonal minus one. The only kernel is the fixed total.

Nevertheless the *ordered* pair marginals admit a full-support exchangeable law on **every proper length** $`m\le r-1`$ simultaneously, with support understood on distinct tuples. For $m=r-1$ start with the following probabilities for the count in $A$ and choose uniformly within each count.

```math
 p_2=\frac{r-2}{r}Z_A,\qquad p_1=\frac{r-1}{r}a_0-2p_2,\qquad
 p_0=1-p_1-p_2=\frac{1}{2r}-\frac{r-2}{8r}\epsilon.
```

These are positive. The first moment and second factorial moment are exactly the required projections, since the two-position inclusion ratio is $`(r-2)/r`$. They determine all pair types by the fixed length and block symmetry. Add a small multiple of $`(-1,3,-3,1)`$ on counts $0,1,2,3$ to get positive mass at three hits while keeping these moments. To get full support add sufficiently small positive masses at **all** higher counts and adjust the first three probabilities to maintain the same three moments, including total mass. This is possible by invertibility of the degree-two evaluation matrix at $0,1,2$ and strict positivity there. Take shorter lengths by restriction.

Two consequences follow.

* For $`\epsilon=0`$ the input is genuine with $F(A)=0$. At any length from three to $r-1$, every relative-interior choice in the polytope of laws with the prescribed pair marginals has positive mass on all distinct tuples. A coordinate that is sometimes positive cannot vanish at a relative-interior point, by extending a segment. This holds also when imposing exchangeability, or taking a consistent family across all proper lengths by projection. Any such choice produces positive three-hit mass, so conditioning on its triple fails the cut test in at least one miss child. The statement concerns extensions of the *positions*, without extra constraints on the full-size conditional losses.
* For $`\epsilon\gt0`$ even existence of this consistent family plus the covariance test does not suffice. The corner is forbidden. At $r=5$ the replay uses $`\epsilon=2^{-j}`$ for $j=3,37,257,2048$, clears the three denominators and tests nonzero cancellation offsets. In general the denominators for $`\epsilon=1/r`$ divide products of polynomial-size integers from the formulas. Thus these are grid examples, including arbitrarily small strict losses as the bit budget grows.

**Comparison.** The standard finite exchangeability description in [Friesecke and Vögler, Theorem 2.1](https://arxiv.org/pdf/1801.00341#page=8) uses a fixed number of positions. The diagonal-free restriction forces distinct representatives. Here strict loss at the next length and the failure of selecting an interior representative at a genuine tie are deduced directly. The use of an alternating trade is classical. No general priority claim is made.

**Verification.** [triple.py](triple.py) checks exact equations, all transitions between reachable group subsets on the specified examples, both parity inputs, block fits and the finite perturbations. The formulas, strict convexity argument, full-support extension at all lengths and generation cost are author derivations. The computation makes no guess about a hidden law. No external preprint is a premise of the conclusions.
