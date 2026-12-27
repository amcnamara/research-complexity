# What independent sampling can certify

**Candidate · exact boxes, even before imposing a common decoder.** The [upper bound](upper.md) is sharp up to a constant in report bits for independent draws from a common law with a success probability bounded away from zero. A quantitative restriction holds even for large internally correlated groups of labels. It is possible for a very unlikely outcome to be an exact cover. We separately quantify the dependence in any law supported entirely on covers.

## Finite estimate

Use the [same parameters](upper.md) and test width $w$. Write

```math
D=M(w/h)^k,\qquad v=(w/h)^k .
```

Split the labels into batches of sizes $m_j$, with $\sum_j m_j=M$ and $m_j\le b$. Unused labels can have empty boxes. Sample a family of $m_j$ boxes from any law for that batch. Every outcome must respect width $w$. For now the batches are independent, without restrictions within a batch. For a fixed word $x$ write $p_j(x)$ for the probability that batch $j$ covers it. Expectations over $x$ below use uniform words.

Let $U$ be the fraction of uncovered words, and put

```math
\mu=\mathbb E U=\mathbb E_x\prod_j(1-p_j(x)),\qquad
\mathbb E_x\sum_j p_j(x)\le D .
```

For any $0\le a\lt\mu$,

```math
\Pr[U\le a]\le
\exp\left(-\frac{2(\mu-a)^2 M}{bD^2}\right). \qquad (1)
```

Indeed, changing batch $j$ can change covered volume in either direction by at most $m_j v$. The sum of squared changes is bounded by $bMv^2=bD^2/M$. Apply [McDiarmid's bounded differences inequality](https://doi.org/10.1017/CBO9781107359949.008) as in the [proof of Theorem 7.1](https://www.stat.cmu.edu/~arinaldo/Teaching/36710/F18/Scribed_Lectures/Sep24.pdf#page=1). For clarity, expose the batches in order. Each increment of the conditional mean has conditional range of length at most $m_j v$ by coupling the remaining draws identically. For a centered variable in an interval of length $c$ the log moment generating function is at most $s^2c^2/8$, since its second derivative is the variance under tilting, at most $c^2/4$, and the initial value and slope vanish. Iterate this conditional bound and optimize the exponential Markov inequality for $\mu-U$. This argument uses the actual union of all chosen boxes.

If every $p_j(x)\le\theta\lt1$, then

```math
\mu\ge\exp(-D/(1-\theta)).
```

Use $-\ln(1-u)\le u/(1-\theta)$ on that interval, then Jensen's inequality. In particular if $M/b\ge\exp(\gamma k)$ and $D\le(1-\theta)\gamma k/4$ for fixed $\gamma\gt0$, (1) at zero bounds success by

```math
\exp\left(-2\exp(\gamma k/2)/D^2\right).
```

For $w=k+c$, $D\lt2e^c$. Thus success with probability bounded below by a positive constant requires $c\ge\ln k-O(1)$ for fixed $\theta$ and $\gamma$. Each batch can already have exponentially many boxes.

**Identically distributed batches.** If there are $N$ independent batches of the same size and law, Jensen applied to $(1-u)^N$ gives $\mu\ge(1-D/N)^N$ when $D\le N$, without any pointwise bound on the probabilities. For $N\ge\exp(\gamma k)$ and $D\le\gamma k/8$, this is at least $\exp(-2D)$ for all sufficiently large $k$. The same upper bound on success follows. In particular this matches the logarithmic term for the single-box draws in [the construction](upper.md#3-sampling-and-counting-the-joint-choices), which succeed with probability tending to one. This comparison permits arbitrary binary or nonlinear readers because a failed cover admits no reader.

## Arbitrary dependence

Let $P$ be **any** joint law on the batches, supported entirely on covers. Let $P_0$ be the independent product of its marginal laws, keeping all within-batch correlations. Use the same $p_j$ and $\mu$ as above, with $\mu$ computed under $P_0$. The total correlation in nats is bounded below by

```math
\sum_j H_P(B_j)-H_P(B_1,\ldots,B_N)
=\mathrm{KL}(P\Vert P_0)
\ge\ln\frac1{P_0[U=0]}
\ge\frac{2\mu^2 M}{bD^2}. \qquad (2)
```

Here $B_j$ denotes the random batch, with $N$ the number of batches. The identity follows by expanding the logarithm. Conditioning $P_0$ on success subtracts the middle lower bound from the divergence, leaving a nonnegative divergence. The last step is (1), trivial if $\mu=0$.

In particular take any single deterministic cover with $w=k+O(1)$. Apply one shared, independently uniform symbol permutation in each axis to the entire cover. Every batch now covers each word with probability at most $bv=bD/M$. For $b=o(M)$ this gives $\mu\ge e^{-2D}$ eventually, hence total correlation at least $\Omega(M/b)$. This applies to **any** actual box choices. Random relabeling is only a mathematical test. The model charges no bits for dependence between public descriptions, so this gives no unconditional report lower bound.

There is also a restriction without symmetry. Suppose $D$ is bounded, $M/b\ge e^{\gamma k}$ and the total correlation is at most $e^{(\gamma-\delta)k}$ for fixed $\gamma,\delta\gt0$. By (2) $\mu\le e^{-\delta k/3}$ for large $k$. Except on at most $e^{-\delta k/6}$ of all words the independent miss probability is at most $e^{-\delta k/6}$. For any fixed $0\lt\eta\lt1$, except on fraction $\eta$ we also have $\sum_j p_j(x)\le D/\eta$. On the intersection, writing $p_{\max}=\max_j p_j(x)$, one gets

```math
p_{\max}\ge 1-\exp(1-\eta\delta k/(6D)).
```

This holds immediately at $p_{\max}=1$. Otherwise sum $-\ln(1-u)\le u(1-\ln(1-p_{\max}))$ for $u\le p_{\max}$. The inequality follows from $-(1-u)\ln(1-u)\le u$. Thus some single batch must cover the given word almost surely, though the batch may depend on the word.

**Scope.** These are probability, volume and dependence statements for entire families. Deterministic coordinated covers may bypass the sampling restriction. No assumption about the existence of an efficient search for such a family is needed.
