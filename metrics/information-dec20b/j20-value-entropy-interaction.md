# The price of ruling out interaction in private entropy estimation

VALUE · `j20-value-entropy-interaction` · 20 December 2026 · start `fcb1f7d60`. Hand proof. Uses [the independent entropy estimate](j20-value-private-entropy.md) `a619a6778` and [its check](j20-check-private-entropy.md) `f0732f528`.

## Decision and experiment

Fix $`0\lt\alpha\lt1`$ and let $`N=n\alpha^2\ge S^2\log S`$ for sufficiently large $S$. For any law $p$ on $S$ letters the samples are iid and the target is $`H(p)=-\sum_i p_i\log p_i`$ with the zero term defined by continuity. All logs are natural unless marked otherwise. Each of $n$ fresh users gives one report on one sample. Conditional on the previous transcript, including any public tape, their channel may depend arbitrarily on that transcript but for every event has likelihood ratio at most $`e^\alpha`$ across inputs. Report spaces are arbitrary. No user is revisited. Score the expectation of squared error in the worst case over $p$.

**Theorem.** The infimum of this risk over these sequential channels and estimators satisfies

```math
 \mathcal R_{\rm seq}\asymp
 \frac{S^2}{N(\log S)^3}+\frac{\log^2 N}{N}. \qquad (1)
```

One choice of a new channel after a first batch suffices. In contrast, for the independent channels of [Issartel v1, Section 1.1 and Remark 1](https://arxiv.org/pdf/2611.25063v1#page=3), [Corollary 3](https://arxiv.org/pdf/2611.25063v1#page=12) and `a619a6778` give

```math
 \mathcal R_{\rm ind}\asymp
 \frac{S^2}{N(\log S)^3}+\frac{S\log^2(eN/S)}{N}. \qquad (2)
```

Both statements have universal constants. In this regime $`\log(eN/S)\asymp\log N`$. Interaction preserves the first term and saves a factor of order $S$ on the second. For polynomial $N$ both risks are dominated by the first term. For example when $`\log N\asymp S`$, the total risk ratio is of order $S$. The lower bound in (2) is used as published for the independent model.

## Upper bound by querying one linear term

Let $`h=\log S`$, $`\sigma=N^{-1/2}`$, $`U=S\sigma h^{-3/2}`$, $`R=1000\sigma\sqrt h\le1`$, $`L=\lfloor h/100\rfloor`$ and $`f(x)=-x\log(x/R)`$ with $`f(0)=0`$. As in `a619a6778`, use $`H(p)=-\log R+\sum_i f(p_i)`$.

Make five groups of $`\lfloor n/10\rfloor`$ users and $L$ groups of $`\lfloor n/(2L)\rfloor`$. All are disjoint. Use the first four and the $L$ smaller groups as in the independent estimator. Each sends $S$ signs with probability $`2^{-S}(1+\alpha z_i/4)`$ for sign vector $z$ given input $i$. Divide by $`\alpha/4`$ and average within groups. The first average clipped to the unit interval is the pilot $t$. Call the other three averages $`V_1,V_2,V_3`$ and the smaller ones $`W_1,\ldots,W_L`$. Leave the fifth group until after the pilot has been reported. Ignore any remaining samples. All assignments are fixed in advance.

We recall the estimates with the new group sizes. The pointwise privacy ratio is at most $`(1+\alpha/4)/(1-\alpha/4)\le e^\alpha`$. Before clipping every average has mean $p$. Orthogonality of different signs in second moment gives covariance bounded above by $`320\sigma^2 I`$ in each larger group and $`64 L\sigma^2 I`$ in the small groups. The coordinate range before averaging has length $`8/\alpha`$. Thus Hoeffding and integration give

```math
 \Pr(|p_i-t_i|\ge u)\le2e^{-Nu^2/640},
 \qquad \mathbb E |p_i-t_i|^j\lesssim \sigma^j \quad (1\le j\le8). \qquad (3)
```

Use the same small branch when $`t_i\lt R/2`$. For $`P_L(x)=\sum_{j=1}^L a_j x^j`$ of [the independent proof (5)](j20-value-private-entropy.md) take

```math
 R\sum_{j=1}^L a_j \prod_{g=1}^j(W_{gi}/R).
```

Its aggregate root mean square error for the selected contributions is $`O(U)`$. Indeed on true masses at most $R$ the summed conditional absolute bias is at most $`SR/(L(L+1))`$ by the approximation bound. The centered norm conditional on the pilot is at most $`R\sqrt S\,14^L`$ by the same proof as [the independent estimate (4) and (7)](j20-value-private-entropy.md), since normalized group covariances are at most the identity and $`\sum_j |a_j|\le7^L`$. Both bounds are $`O(U)`$. At a larger mass $`x=p_i/R\gt1`$, the raw estimate and target each have root second moment at most $`R(10x)^L`$. Selection probability is at most $`2e^{-390h x^2}`$ by (3). This gives at most $`C R S^{-10}`$ root mean square loss per such cell by independence.

On the large branch $`I=\{i:t_i\ge R/2\}`$ put $`c_i=f'(t_i)=-1-\log(t_i/R)`$, setting $`c_i=0`$ elsewhere. Define $`B_{gi}=V_{gi}-t_i`$. Use the following estimator for the entire contribution of $I$,

```math
 \widehat M+\sum_{i\in I}
 \left(f(t_i)-c_it_i-\frac{B_{1i} B_{2i}}{2t_i}
 +\frac{B_{1i} B_{2i} B_{3i}}{6t_i^2}\right). \qquad (4)
```

Here $`\widehat M`$ is obtained as follows. With $`D=2+\log(1/R)`$ we have $`|c_i|\le D`$. Each reserved user observes the pilot transcript and on letter $i$ sends one sign with mean $`\alpha c_i/(4D)`$. Multiply their average by $`4D/\alpha`$. The same privacy ratio applies for every history. This requires only the allowed history dependence, including access to the earlier reports. It uses one bit per reserved user and no random public tape. Conditional on the pilot, the scalar is unbiased for $`\sum_i p_i c_i`$ with variance at most $`320D^2/N=O(\log^2 N/N)`$.

The conditional mean in (4) is unchanged from the original cubic expansion. By [the independent proof (8)–(9)](j20-value-private-entropy.md), the absolute conditional error is at most $`\sum_{i\in I}|p_i-t_i|^4/(3t_i^3)`$, including at zero. By (3) this sum has root second moment $`O(S\sigma^4/R^3)=O(U)`$.

For the remaining degree $`j=2,3`$ terms the scalar coefficient is bounded by $`C R^{1-j}`$. In particular the logarithm in $D$ never multiplies these errors. For one summand of the expansion using $k$ centered group factors and $`j-k`$ mean factors, $`k\ge1`$, the second moment after summing over the selected coordinates is at most

```math
 C\sigma^{2k} R^{2-2j}\sum_i \mathbb E|p_i-t_i|^{2(j-k)}
 \lesssim S\sigma^2(\sigma/R)^{2j-2}
 \lesssim U^2.
```

For the first inequality condition on the pilot, apply the covariance bound to one centered group and then the independent diagonal bounds to the others. For the last use $`h^2\lesssim S`$. Sum the constantly many root mean square bounds. Adding the small estimates and the known constant $`-\log R`$ proves the upper bound in (1).

## Lower bounds under arbitrary causal choices

Here is the short binary reduction from [the private comparison](j20-coins-private-status.md) `38966dba8` adapted to a mass transfer. Take any line of input laws $`p(t)=p(0)+bt(e_i-e_j)`$ for nonnegative $t$ in a legal interval starting at zero, with $`b\gt0`$. Put $`\kappa=2\alpha b`$ and suppose $`\kappa t\le1`$ throughout. At any fixed history the report law is $`P+tA`$, where $P$ is the report law at zero and $`A=b(Q_i-Q_j)`$ in terms of the current channel rows. Privacy gives for every event $E$

```math
 |A(E)|\le b(e^\alpha-1)P(E)\le\kappa P(E).
```

Indeed compare both rows to the minimum over all input rows on that event. Thus $`P\pm A/\kappa`$ are probability kernels. Start with $n$ independent signs with mean $`\kappa t`$. Given the past and next sign $s$, emit a report according to $`P+sA/\kappa`$. Integrating out $s$ gives the prescribed next law. The kernels are measurable linear combinations of the original kernels, and iteration gives a single postprocessing independent of $t$ for the whole transcript. This includes any independent public randomization. The simulation is for comparison of experiments only.

**Paired bias.** Put $`m=\lfloor S/3\rfloor`$, $`b=10^{-3}\sqrt{h/N}`$ and $`k=\lceil4\log_2 S\rceil`$. Assign masses $`b(1\pm t_j)`$ to pair $j$ with $`t_j\in[0,1]`$ and put the remainder on one spare letter. This is legal since $`2mb\le1`$. By [Issartel, Lemma D.1](https://arxiv.org/pdf/2611.25063v1#page=30), the pair entropy as a function of $`t_j`$ has range width $`2b\log 2`$ and best uniform degree-$k$ approximation error at least $`c b/k^2`$. By uniform approximation duality take two probability measures matching moments through degree $k$ with pair entropy expectations separated by at least $`2c b/k^2`$. Equivalently take a norm-one signed measure attaining the approximation distance and annihilating polynomials, then double its positive and negative parts.

Use iid choices from one measure or the other across pairs. Replace one draw at a time, conditioning on the other draws, which have identical laws on the two sides of each replacement. The binary reduction applies with this $b$ even though the whole transcript may guide every fresh channel. Relative to fair independent signs the likelihood at the changed parameter $t$ is $`\prod_{i=1}^n(1+\kappa t s_i)`$. In the two mixed likelihoods terms up to degree $k$ agree and higher moment differences are at most one. By orthogonality of products of distinct sign subsets and Cauchy–Schwarz, the one-step TV cost is at most

```math
 \frac12\left(\sum_{j\gt k}\binom nj\kappa^{2j}\right)^{1/2}
 \le \frac12\left(\sum_{j\gt k}16^{-j}\right)^{1/2},
```

since $`en\kappa^2/(k+1)\lt1/16`$. Even after summing over pairs this is $`o(1)`$. The two functional means differ by at least $`c' mb/k^2\gtrsim U`$, and each standard deviation is $`O(b\sqrt m)=o(U)`$. Thus each entropy concentrates within a quarter of the gap around its mean. Testing by the nearer mean forces worst squared risk at least a constant times $`U^2`$ since the sum of testing errors is at least one minus TV. This part is a direct composition of existing binary domination, moment comparison and entropy approximation tools.

**A boundary pair.** Compare a point mass to shifting $`t=1/(10\sqrt N)`$ of it to a second letter. Here $`b=1`$ in the binary reduction. Though $`\kappa`$ can exceed one, the sign means used are zero and $`2\alpha t\le1`$. The second moment of the latter sign likelihood under the former is $`(1+4\alpha^2t^2)^n\le e^{1/25}`$, giving TV below $`1/4`$. The entropy difference is at least $`t\log(1/t)\gtrsim\sigma\log N`$. The two-point test gives the other squared term in (1). The maximum of the two lower bounds controls their sum up to a factor two.

## Status relative to earlier work

[Asoodeh and Zhang, Corollary 2](https://arxiv.org/pdf/2210.13386v4#page=10) state an entropy lower bound with a squared log of the alphabet. The boundary pair above uses the same two-point principle at a singular law. The binary postprocessing argument is the mechanism in [Kairouz, Oh and Viswanath after Theorem 3.9](https://arxiv.org/pdf/1407.1546v2#page=14), and the product comparison is the affine case of [Issartel, Proposition 2](https://arxiv.org/pdf/2611.25063v1#page=18). These steps do not require a new lower-bound principle.

[Butucea and Issartel, Theorem 2.4](https://arxiv.org/pdf/2107.03940v2#page=9) use pilot-dependent private responses for powers above one. [Butucea, Rohde and Steinberger, Section 4](https://arxiv.org/pdf/2003.04773v3#page=14) study sequential estimation of a quadratic density functional. The entropy argument here combines a bounded conditional linear query with high-order corrections for which no derivative-range factor is needed. The earlier independent proof is essential to controlling the singular branch. The combined rate in (1) was not located in the primary-source and local searches. Priority and independent verification remain open.

This proof concerns fresh users and the stated range of $N$. It does not analyze revisiting the same user, communication-constrained disclosure of the pilot, or the lower sample regimes.

## Verification

The [finite replay](j20-value-entropy-interaction.py) compares the direct probabilities of 840 adaptive transcripts against the full independent-sign simulation, including zero masses and history-dependent permutations of the report rows. It checks the moment cancellation and product norm identity and 1,250 conditional scalar queries by exact rational arithmetic. The [Lean file](j20-value-entropy-interaction.lean) checks the event-level positivity and garbling and the fresh scalar expectation and variance at trust zero. The [earlier Lean remainder proof](j20-value-private-entropy.lean) is reused. The minimax argument is a hand proof.
