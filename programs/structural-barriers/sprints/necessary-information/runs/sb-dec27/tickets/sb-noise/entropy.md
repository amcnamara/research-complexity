# When does storage predict acquisition?

**Deduction after testing.** This gives a criterion for the entire parity model of the [proof](proof.md). It interprets the frozen allocation using an existing entropy and gives a way to choose reads from an explicit question list. The interpretation and the greedy bound were not in the [forecast](prediction.md).

Let $`n=|U|`$ be the number of used coordinates and $I$ uniform on them. Choose a random question $J$ from the allowed family, subject only to $`I\in J`$ almost surely. Its law can depend on $I$. The following maximization is a property of the family. The reader still has the original pointwise guarantee for every question. Use nats.

```math
\frac{\Phi}{n} =
\max_{J:\ I\in J}
\left\{ H(I\mid J)+\mathbb E\ln(1/\epsilon_J)\right\}.
\qquad (4)
```

In particular, at error $`1/3`$ the supervisor's rule of order one stored bit per $`1/\delta^2`$ reads holds along a sequence of families **if and only if** both conditions hold.

* The rank $d$ is of order $n$.
* The largest conditional entropy of a uniform coordinate given a containing question stays bounded.

Indeed the optimal late read count times $`\delta^2`$, divided by the optimal report length, is of order $`(n/d)(\ln 3+\max H(I\mid J))`$. Each factor is bounded below by a positive constant. The comparison is between separate minima, with both orders attainable together. The entropy measures how many coordinates can be grouped in an answer that must survive observation noise. A single long parity has both a rank deficit and an accuracy cost. In the frozen comparison the rank is full.

### Proof of (4)

Given $`J=S`$, compare the law of $I$ with the weights $`e_i/\epsilon_S`$ on $S$. The weights sum to at most one. Normalizing and using nonnegativity of relative entropy gives $`\mathbb E[\ln(1/e_I)\mid J=S]\ge H(I\mid J=S)+\ln(1/\epsilon_S)`$. Average and minimize.

Conversely take probabilities $`\lambda_S`$ maximizing $`\sum_i\ln a_i`$, where $`a_i=\sum_{S\ni i}\lambda_S/\epsilon_S`$. Positive coverage is possible, so compactness and the divergence at zero give a maximizer with all $`a_i\gt 0`$. The derivative towards unit mass on any question $S$ is nonpositive. Hence

```math
\sum_{i\in S}\frac{1}{\epsilon_S a_i}\le n.
```

The average of the left sides with weights $`\lambda_S`$ is $n$, so equality holds throughout the support. Set $`e_i=1/(na_i)`$, a feasible vector. Take $`\Pr[J=S]=\lambda_S`$ and $`\Pr[I=i\mid J=S]=e_i/\epsilon_S`$ on $S$ for every supported question. Then $`\Pr[I=i]=e_i a_i=1/n`$, and the entropy inequality above is an equality.

**Exact value on the test.** Write $`s=k-r`$ and $`v=s+Lr`$. There are $`m-v`$ coordinates outside the large questions. Give each of those mass $`1/m`$ and each large question mass $`v/(mL)`$. Within a large question assign each core bit probability $`1/v`$ and each petal bit $`L/v`$. This gives uniform coordinates. The matching tolerances are $`1/3`$ on isolated coordinates, $`1/(3v)`$ on the core and $`L/(3v)`$ on the petals. They are feasible even for the singleton constraints on covered coordinates and attain equality. Thus

```math
\Phi=m\ln 3+s\ln v+Lr\ln(v/L).
```

### Prior entropy and its scope

At common error $`1/3`$, let $C$ be the downward closure in the nonnegative orthant of the convex hull of the question indicators. Its antiblocker $`C^*`$ consists of nonnegative vectors summing to at most one on each question. Both are convex corners since the questions cover $U$. For the uniform law $u$ write $`H_C(u)=\min_{y\in C}n^{-1}\sum_i\ln(1/y_i)`$. Scaling the tolerances by three gives

```math
\Phi/n-\ln 3 = H_{C^*}(u) = \ln n - H_C(u).
```

The second equality is [Csiszár, Körner, Lovász, Marton and Simonyi, Combinatorica 10 (1990), Corollary 6](https://www.renyi.hu/~simonyi/csklms.pdf#page=6). Their [Lemma 15 and (9)](https://www.renyi.hu/~simonyi/csklms.pdf#page=12) identify $`H_C(u)`$ with minimum mutual information for reporting a containing set, after conversion from bits. The [other author version](https://lovasz.web.elte.hu/morepapers/ent.pdf) numbers these Corollary 2.4 and Lemma 4.3. Allowing subsets makes no difference to that minimum because any subset can be expanded to a containing question by deterministic postprocessing. The direct proof above also handles different error targets.

An earlier [project calculation](https://github.com/amcnamara/research-complexity/blob/264ff6fc9b48f0322490bb1155acaa65ba797cfa/metrics/information-dec20b/j20-depend-weighted-face.md) and [check](https://github.com/amcnamara/research-complexity/blob/97549219f52a33401ecb7aa22e339da746090ecd/metrics/information-dec20b/j20-check-weighted-face.md) use the entropy of a four-letter corner for private simulation of a known law in whole-word total variation. The [degree argument](https://github.com/amcnamara/research-complexity/blob/b21363f0bc095fa974eb910a530b05d5474dffb5/metrics/information-dec20b/j20-synth-corner-degree.md) already uses the splitting identity. For questions consisting of all three-element subsets of four coordinates this same corner is $C$, with $`H_C(u)=\ln(4/3)`$, and the complement gives $`\Phi/4=\ln 9`$. Only the entropy identity is shared. Converting that quantity to a read count requires the adaptive converse and construction.

### A direct estimate without convex optimization

At each step choose a question $S$ maximizing $`a/\epsilon_S`$, where $a$ is its number of still unassigned coordinates. Assign all $a$ to $S$ and continue until all are assigned. For the resulting groups define $`G=\sum_{\mathrm{steps}} a\ln(a/\epsilon_S)`$. Then

```math
G\le\Phi\le 2G.
```

The lower bound uses (4) with each coordinate assigned deterministically. For the upper bound set $`e_i=(\epsilon_S/a)^2`$ for each newly assigned coordinate. For any question $Q$ with $j$ members remaining just before a step, each of its members assigned in this step receives at most $`(\epsilon_Q/j)^2`$. Number its members in descending order of removal rank, starting at $`|Q|`$. Each such rank is at most the $j$ at the start of its step. The sum is therefore at most $`\epsilon_Q^2\sum_{j\ge 1}j^{-2}\le 2\epsilon_Q^2\le\epsilon_Q`$. The objective for these tolerances is $`2G`$.

For equal error this is the greedy rule for minimum entropy set cover. [Cardinal, Fiorini and Joret, Theorem 1](https://gjoret.be/papers/entropy-setcover.pdf#page=4) bound the entropy loss for deterministic set assignment by one nat. That guarantee concerns the deterministic objective. The squared tolerances here give a feasible observation schedule against every question, including those never chosen by the greedy rule.

**Replay.** Run `python3 -B tolerances.py` in this directory. The [rational check](tolerances.py) checks the greedy tolerances for 32,767 nonempty families on four coordinates at error $`1/3`$ and 2,186 on three coordinates with limits from $`\{1/3,1/9\}`$. For 245 choices $`2\le L,k\le 8`$ and $`1\le r\le k`$ it checks feasibility, equality on supported questions, the uniform coordinate marginal, the exact product of the tolerances and both greedy bounds against the exact optimum. This tests the allocation formulas, with the connection to observations proved separately.
