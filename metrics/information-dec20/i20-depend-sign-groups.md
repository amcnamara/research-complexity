# Unrelated grouped counts still require exponentially many components

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Translated cells](i20-depend-sign-slices.md) at `72bb7be25`, [shared affine measurements](i20-depend-sign-slices.md#fixed-dimensional-shared-measurements-force-exponential-count) at `d06154191` and [spectral obstruction](i20-depend-sign-rank.md) at `a1db2d0e0`. Author derivation with partial checks. Independent review and priority open. No class obligation changes.

## Statement

Use the [sign assumptions](i20-depend-sign.md#sign-without-the-whole-conditional-row). The target $P$ is a positive law on $r$ visible binary triples. All eight atoms in every full triple conditional are at least $`s\gt 0`$. The absolute difference between the sums of log probabilities on the even and odd words is at least $`d\gt 0`$ at every exterior. At fixed positive free density $p$, mean disagreement of the signs in two independent conditional completions given the pinned triples is $`\eta\to0`$, always leaving the tested triple free.

Suppose $`Q=\sum_{j=1}^K q_j`$ with nonnegative subprobability weights of the following form, including their mixing and normalizing constants. Component $j$ assigns each triple $i$ a type $`c_j(i)`$ from at most $m$ types. Its statistic and weight are

```math
Y_j(x)=\sum_i h_{j,c_j(i)}(x_i),\qquad q_j(x)=e^{E_j(x)} f_j(Y_j(x)).
```

The type maps take values in an abelian group, possibly different for each component, and on the eight triple words $t$ satisfy

```math
\sum_t\pi(t)h_{jc}(t)=0,\qquad \pi(t)=(-1)^{|t|}.
```

The tables $`f_j`$ are arbitrary and nonnegative, with zero allowed. Define them as zero outside their specified domains. The log base $`E_j`$ is quadratic in all visible bits in the zero-one basis and its nonconstant coefficients have sum of absolute values at most $`B r`$. Both $m$ and $B$ are fixed. There is no common grouping, direction or statistic across labels. Sampling randomness is free. The only charged quantity is the number $K$ of mixture labels.

**For every fixed $`a_0\gt 0`$, overlap at least $`a_0`$ requires $`\log K=\Omega(r)`$.** This includes mixture components with arbitrarily strong dense quadratic interactions on group counts, or exact restrictions on those counts. Counts of ones within each group and column, and all counts of specified proper-subset patterns on a triple, satisfy the type identity. A quadratic function of grouped bit counts is a visible pairwise log weight, and an affine equality on those counts is obtainable by a squared penalty and a limit. The result also covers functions of grouped counts outside that pairwise class.

The [earlier polynomial obstruction](i20-depend-sign-slices.md#result) allows unrelated real coefficients at every site. The [shared measurement argument](i20-depend-sign-slices.md#fixed-dimensional-shared-measurements-force-exponential-count) allows precision without restriction but uses few joint directions. Here even one separate direction per component can give a large joint dimension. Instead of recording all component responses, we sample a short list that can estimate the needed probabilities at a random test. No conclusion for unrestricted dense pairwise components is asserted.

## Bounded shifts of a count

Suppose to the contrary that $`\log K=o(r)`$ and $`1-\mathrm{TV}(P,Q)\ge a_0`$. For a triple its incident strength in $`E_j`$ is the sum of absolute coefficients of terms meeting it. Call a triple light in that component if the strength is at most $H$. The sum of strengths is at most $`2Br`$. A query $i$ is eligible for $j$ if $i$ is light and its type has at least $`\lambda r`$ light triples in $j$. Choose $H$ large and $`\lambda\gt 0`$ small with $`2B/H+m\lambda\lt a_0/4`$. At most that fraction of queries is ineligible in any component. Since the total mass of the components is one, omitting the ineligible components at a uniform query costs at most $`a_0/4`$ in mean overlap.

Use $`L=1+\log(1/s)`$ and fix an integer $N$ with $`112L/(2N+1)\lt d/2`$. Use the box $`G=[-N-10,N+10]^8\cap\mathbb Z^8`$, with coordinate vectors $`e_t`$. For each type with at least $`\lambda r`$ light triples, put

```math
a_{jct}=h_{jc}(t)-h_{jc}(0),\qquad a_{jc}(g)=\sum_t g_t a_{jct},\qquad u_{jcg}(x)=e^{E_j(x)} f_j(Y_j(x)-a_{jc}(g)),
```

where $0$ denotes the all-zero triple. Only such types occur below. With $`w_j=\sum_x q_j(x)`$ there is a common event $U$ of target probability $`1-o(1)`$ and a fixed constant $C$ with

```math
\sum_{x\in U}u_{jcg}(x)\le C w_j \qquad (1)
```

for every $`j,c,g`$. To see this, require at least $`s\lambda r/2`$ copies of every letter among the specified light triples of each type in every component. At each step of revealing a fixed set of triples, the conditional probability of a given letter is at least $s$ by averaging full rows. Thus its count dominates a binomial with that parameter, by using independent uniform random variables for the successive decisions. The lower tail is exponentially small, and a union over at most $`8mK`$ requirements proves the event bound.

On $U$, perform $`b=\sum_{t\ne0}|g_t|`$ edits on distinct light triples of type $c$. For positive $`g_t`$ replace $t$ by $0$ that many times, and for negative $`g_t`$ do the reverse. Use a fixed order of edit types. There are at least $`(s\lambda r/4)^b`$ choices of ordered sites for every sufficiently large $r$, since $b$ is bounded. The destination $y$ has precisely the shifted statistic. Each edit changes the log base by at most $H$, so $`u_{jcg}(x)\le e^{Hb}q_j(y)`$. A fixed destination has at most $`r^b`$ incoming lists, as reversing the ordered edits determines the source. Counting proves (1), including the empty list. This is a bound on total weight, with no pointwise ratio premise.

## Virtual weights and a common message

For eligible $j$ let

```math
c_{jit}(x_{-i})=E_j(t,x_{-i})-E_j(0,x_{-i}),\qquad c_{ji}(g)=\sum_t g_t c_{jit}(x_{-i}).
```

Define the query-dependent virtual weights

```math
W_{i,g}(x)=\sum_{j:\ i\ \mathrm{eligible}}u_{j,c_j(i),g}(x)\,e^{-c_{ji}(g)}.
```

The coefficients $`c_{jit}`$ are bounded by $H$. For a fixed exterior $z$, with both indices in the box, we have

```math
W_{i,g}(0,z)=W_{i,g+e_t}(t,z),\qquad W_{i,g}=W_{i,g+\pi} .\qquad (2)
```

The first identity holds component by component because both changes cancel. The second uses the type identity and the vanishing third difference of each quadratic base. At $`g=0`$ this is the proposal with the ineligible terms omitted.

Draw $`X\sim P`$. A message constructed before any query can estimate $`W_{i,g}(X)/P(X)`$ in probability for every fixed $g$ at a random query as follows. Let

```math
S(X)=\sum_{j,c,g}\frac{u_{jcg}(X)}{P(X)}.
```

By (1), $`\mathbb E_P[\mathbf1_U S]\le C m |G|`$. With a cutoff $`M\to\infty`$ slowly, abstain outside $U$ or when $`S\gt M`$, events together of vanishing probability. When $`S=0`$ report this and estimate zero. Otherwise transmit $S$ rounded to precision $`1/M`$ and $`\lceil M^4\rceil`$ independent draws of $`(j,c,g)`$ proportional to $`u_{jcg}(X)`$. The message alphabet has log size $`O(\log M+M^4\log(2K))`$. The auxiliary draws are used only in the proof.

Choose $n$ with $`\log(2K)=o(n)`$ and $`n=o(r)`$, and take $M$ so slowly that the log size is $`o(n)`$ and $`Mn/r=o(1)`$. Test the next block $i$ in an independent uniform reveal order at a uniform position among the last $n$ positions. The observer knows the order, position and pinned prefix, collectively $Z$. At query $`(i,g)`$ use only samples matching $g$, eligibility and $`c=c_j(i)`$. Return rounded $S$ times the empirical mean of the matching indicator times $`e^{-c_{ji}(g)}`$, computing these coefficients by setting all other free blocks to zero.

With true coefficients and unrounded $S$, the conditional expectation on nonabstention is exactly the desired ratio, and the conditional variance is $`O(M^{-2})`$ since the multipliers are uniformly bounded. Rounding adds $`O(1/M)`$. For a retained sample the discrepancy in each coefficient is at most the absolute incident strength from $i$ to other free triples. Conditional on the word, message, queried index and position, the other free triples are a uniform subset. Its expected discrepancy for an eligible sample is at most $`Hn/(r-1)`$. The exponential multiplier is Lipschitz on the bounded range. Thus the mean absolute cost of using the prefix is $`O(M n/r)`$ on the nonabstaining cases. This proves convergence in probability. The decoder sees neither the actual queried letter nor the other free letters.

## Transferring the contrast

Write $`R_g=W_{i,g}(X)/P(X)`$, and $`p_Z(t)=P(X_i=t\mid Z)\ge s`$. For every fixed bounded continuous test $b$ of the ratio that is uniformly continuous,

```math
\mathbb E_Z\left| \mathbb E\left[(\mathbf1_{\{X_i=t\}}-p_Z(t)) b(R_g)\mid Z\right]
\right|=o(1). \qquad (3)
```

Indeed replace the test by its estimate from the message and prefix. Boundedness and convergence in probability give vanishing mean cost. The average conditional mutual information of the tested block and the message is $`o(1)`$ by summing the chain rule over the last $n$ positions and bounding by the message entropy divided by $n$. Conditional Pinsker and Jensen prove (3).

For an integer $`T\ge1`$, let $`\chi_T`$ be one on $`[-T,T]`$, zero outside $`[-T-1,T+1]`$, and linear on the intervening intervals. Use the two tests

```math
b_T(q)=q\chi_T(-\log q),\qquad d_T(q)=-q\log q\,\chi_T(-\log q),
```

both zero at zero. These are bounded and uniformly continuous on the nonnegative reals. By the [mask refinement argument](i20-depend-sign.md#a-lower-bound-for-arbitrary-mixtures) the mean error of predicting the sign from $Z$ tends to zero. Also

```math
\mathbb E\min(1,R_0)\ge3a_0/4,\qquad \mathbb E R_0\le1 .
```

The first bound uses the uniform query and the omission estimate. Thus we may fix $Z$ with conditional mean of $`\min(1,R_0)`$ at least $`a_0/2`$, conditional mean of $`R_0`$ bounded by $`8/a_0`$, and the following small errors. Choose $`D\to\infty`$ sufficiently slowly so all discrepancies inside (3) for $`b_T,d_T`$, $`1\le T\le 2D`$, all labels $t$ and all $g$, are $`o(1/D)`$, and conditional sign error is $`o(e^{-2D})`$. This follows by Markov and a diagonal choice, since the first two requirements leave probability bounded away from zero. Let $`\tau`$ be the predicted sign on this section.

Denote the conditional target by $`P_*`$ and use measures $`\nu_g(x)=P_*(x)R_g(x)`$ at words on the section. Equivalently divide the virtual weights by the target pin probability, common to every vertex and word here. Where $`R_g\gt 0`$ let $`H_g=-\log R_g`$. Ignore zero-weight words. Under $`\nu_g`$ the mass and the first height moment with cutoff $`\chi_T`$ on the row part $`X_i=t`$ each equal $`p_Z(t)`$ times the corresponding total up to $`o(1/D)`$, by (3). Identity (2) is a weight-preserving bijection of the zero part at $g$ to the $t$ part at $`g+e_t`$, changing height by

```math
H_{g+e_t}(t,z)-H_g(0,z)=\log\frac{P(t,z)}{P(0,z)} .
```

Here the pins are implicit. This changes height by at most $L$.

The mass within $`[-D,D]`$ is bounded above at all vertices, and mass within some common fixed interval is bounded below by a positive constant. For details, at zero the total mass is bounded above and shared mass is at least $`a_0/2`$. On heights outside $`[-A,A]`$ the shared mass is at most $`e^{-A}(1+8/a_0)`$, by bounding it by the smaller of the two weights. Start the lower estimate at a sufficiently large fixed integer $A$, and the upper estimate at $`2D`$. Propagate the cutoff masses along paths from zero with length at most $`8(N+10)`$. In one step the source part has fraction at least $s$ of the cutoff mass up to the stated error, and moving it enlarges the required radius by at most $`\lceil L\rceil+1`$. This proves the lower bound by enlargement. For the upper bound shrink by the same amount, using the destination fraction and reverse bijection. Either direction along any box edge is allowed.

Choose an integer $T$ between $`\sqrt D`$ and $`D/2`$ so that

```math
T\sum_{g\in G}\nu_g\{T-L-1\le |H_g|\le T+L+1\}=o(1).
```

Indeed the sum of the unmultiplied masses over all candidate radii is bounded by finite multiplicity, whereas the sum of $`1/T`$ diverges. Let $`F(g)`$ be mean height under the normalized measure $`\chi_T(H_g)\nu_g`$. It changes by $`o(1)`$ upon restricting to any triple part and renormalizing. This follows from the two estimates after (3), since the means have magnitude at most $`T+1`$ and the masses are bounded below. Draw $z$ from the normalized zero part at $g$ with this cutoff. By (2),

```math
F(g+e_t)=\mathbb E H_{g+e_t}(t,z)+o(1).
```

Changing the cutoff after transport changes mass by $`o(1/T)`$ by the boundary estimate, and the relevant heights by at most $L$ from heights within $`[-T-1,T+1]`$ on the retained source. Thus the errors also vanish for the means. On this draw the sign is correct with probability $`1-o(1)`$ because the reweighting on retained words is at most $`e^{T+1}`$ before normalization. Consequently,

```math
|F(g+e_t)-F(g)|\le L+o(1),\quad \tau\sum_t\pi(t)F(g+e_t)\ge d-o(1),\quad F(g+\pi)=F(g).
```

Indeed the alternating sum is the target contrast on the common exterior, of magnitude at most $`8L`$ even at sign errors. These inequalities contradict the [finite box calculation](i20-depend-sign-slices.md#the-finite-translation-calculation). In brief, pair the four even words to the four odd words and translate the four differences along the resulting closed path. Their sum becomes zero. On averaging over $`[-N,N]^8`$, the translations change the sum by at most $`112 L/(2N+1)+o(1)`$, less than the claimed lower bound. This proves the result.

## What remains and what was checked

The essential restriction in (1) is that the tested shift has many realizations **inside a component**, so all test queries can use a short common message. A growing number of unrelated singleton types can invalidate this estimate. A large family of different directions is permitted, and the proof puts no bound on count penalties or support size. It does not handle arbitrary real coefficients assigned separately to every bit.

[Lean](i20-depend-sign-groups.lean) checks weighted edit counting, unbiased averaging and cancellation of the count shift. Pinned Lean 4.19.0 with trust zero reports standard axioms. The [earlier formal calculation](i20-depend-sign-slices.lean) checks the closed path and the aggregate comparison assuming the boundary estimates. [Exact checks](i20-depend-sign-groups.py) cover 32,768 transports with 504 zero-weight cases, 4,096 cycles, 1,136 sampling identities and 43,008 edits. The probability estimates, conditional information argument, clipping and application of the finite box remain handwritten.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20/i20-depend-sign-groups.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-sign-groups.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
