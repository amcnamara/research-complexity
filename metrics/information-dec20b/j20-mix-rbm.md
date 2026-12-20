# Universal binary RBMs at the parameter-count order

MIX · `j20-mix-rbm` · start `04fadb20a` · 20 December 2026. Hand proof with finite tests and partial Lean. Independent review and priority open.

## Target and decision

Take $n$ binary visible coordinates and $m$ binary hidden coordinates. The joint log score is $`b\cdot x+\sum_{j=1}^m h_j u_j(x)`$ with arbitrary real affine $`u_j`$. Hidden bits are independent **conditional on the visible word**. Summing their two values separately gives visible log score

```math
 b\cdot x+\sum_{j=1}^m \sigma(u_j(x)),\qquad \sigma(t)=\log(1+e^t).
```

Exponentiate and normalize on the visible cube. There are no interactions within either layer. Count hidden units, with free choice of parameters for each given table, no external random choice of network, and no limit on design time. Use natural logs unless indicated otherwise.

Let $`U(n)`$ denote the minimum width for arbitrary approximation of every visible law, $`F(n)`$ the minimum for exact representation of every strictly positive law with finite parameters, and $`T(n)`$ the minimum to represent every real table by an affine function plus a sum of ReLUs $`[u_j]_+=\max(0,u_j)`$. For $`n\ge3`$ set $`q=2^{\lfloor\log_2(n+1)\rfloor}`$. Then

```math
 \begin{aligned} \left\lceil\frac{2^n}{n+1}\right\rceil-1 &\le U(n)\le F(n)\le 3\cdot 2^n/q,\\[0pt]
 \left\lceil\frac{2^n}{n+1}\right\rceil-1 &\le T(n)\le 3\cdot 2^n/q. \end{aligned}\qquad (1)
```

Thus all three widths are $`\Theta(2^n/n)`$. The upper bound is strictly below $`6\cdot2^n/(n+1)`$, with upper bound $`3\cdot 2^n/(n+1)`$ when $`n+1`$ is a power of two. Visible biases may be zero in the finite RBM upper bound. The approximation conclusion includes whole-law total variation and forward KL from the target to the model. For a law $p$ with zeros and $`0\lt\eta\lt1`$ take $`p_\eta=(1-\eta)p+\eta\,2^{-n}`$ entrywise. It costs at most $`\eta`$ in TV and $`-\log(1-\eta)`$ in forward KL. Finite RBMs always have strictly positive visible marginals.

[Montúfar, Introduction and Review, pp. 28–29, Corollary 7 and Proposition 8](https://arxiv.org/pdf/1806.07066v1#page=29) isolates a logarithmic gap between the general sufficient width $`O(2^n\log n/n)`$ and necessary width $`\Omega(2^n/n)`$. [Section 9, questions 2 and 3](https://arxiv.org/pdf/1806.07066v1#page=36) asks for the smallest universal RBM and tropical RBM. Equation (1) resolves the **order** in both questions. Exact minima, leading constants and a stronger lower bound beyond dimension remain open here. The dense architecture now needs only order $`2^n`$ real numbers in the worst case. This is a representation result. It gives no learning, mixing-time, sampling-time or bit-complexity guarantee.

## Three simultaneous covers

An affine function positive on a ball and nonpositive outside cannot fit arbitrary positive values on that ball. If the center has value $a$ and two neighbors have values $`b_1,b_2`$, the opposite corner has value $`b_1+b_2-a`$. A flat positive prescription leaks. We give center values most of a common baseline and distribute each remaining demand among other balls.

Put $`d=q-1`$. Color words by the bitwise XOR of indices $`i\in\{1,\ldots,d\}`$ with $`x_i=1`$, regarding each index as a binary vector of length $`\log_2 q`$. In the closed ball obtained by changing at most one of these first $d$ bits, each color occurs once. In fact one adds either zero or one of the distinct nonzero vectors. The last $`n-d`$ bits are fixed within that ball. Consequently each color gives a partition by such balls, with $`2^n/q`$ centers. Use the union $C$ of three distinct colors and one hidden unit per center. Every word lies in exactly three balls. A word in $C$ is itself the center in one of them.

For any table $g$ with $`\lVert g\rVert_\infty\le K`$, where $`K\gt0`$, prescribe the same neighbor contribution in each incident ball where the word is a neighbor. Put

```math
 a_g(x)=\begin{cases} (2K+g(x))/2 & x\in C,\\[0pt]
 (12K+g(x))/3 & x\notin C . \end{cases}
```

Each value belongs to $`[K/2,13K/3]`$. For center $c$ let $`c^{(i)}`$ flip bit $i$, and use the affine disagreement indicator $`D_i(x,c)=x_i`$ when $`c_i=0`$, or $`1-x_i`$ otherwise. Take

```math
 u_{c,g}(x)=10K+ \sum_{i=1}^d (a_g(c^{(i)})-10K)D_i(x,c) -12K\sum_{i=d+1}^n D_i(x,c).
```

The center gets $`10\,K`$ and each neighbor gets its assigned share. A suffix change gives at most $`-2K`$. Two prefix changes give at most $`2(13K/3)-10K=-4K/3`$. More changes only decrease the argument. Hence $`|u_{c,g}(x)|\ge K/2`$ everywhere. Adding active contributions gives

```math
 \sum_{c\in C}[u_{c,g}(x)]_+ =\begin{cases} 10K+2a_g(x)& x\in C,\\[0pt]
 3a_g(x)&x\notin C \end{cases} =12K+g(x).\qquad (2)
```

This proves the tropical upper bound by subtracting the constant. In the RBM the same constant disappears in normalization.

## Removing the softplus error exactly

Fix a positive target $p$ and put $`f=\log p`$, $`m=|C|`$. Choose once for the entire construction

```math
 K=\max\{\lVert f\rVert_\infty+1,\ 2\log(4mn)\}.
```

Use the closed sup-norm box $`f-1\le g\le f`$ entrywise. Throughout it (2) holds. Define the leakage

```math
 E(g)(x)=\sum_{c\in C}\log(1+\exp(-|u_{c,g}(x)|)).
```

It is nonnegative and bounded by $`m e^{-K/2}\le1/(4n)`$. Each argument changes by at most $`(n/2)\lVert g-g'\rVert_\infty`$ because the shares have slopes at most $`1/2`$. Taking absolute values does not increase differences. On $`[K/2,\infty)`$ the scalar map $`s\mapsto\log(1+e^{-s})`$ has derivative of magnitude at most $`e^{-K/2}`$. Consequently

```math
 \lVert E(g)-E(g')\rVert_\infty \le (mn/2)e^{-K/2}\lVert g-g'\rVert_\infty \le \tfrac18\lVert g-g'\rVert_\infty.
```

The map $`g\mapsto f-E(g)`$ sends the complete box into itself and is a contraction. Its fixed point solves $`g+E(g)=f`$. The identity $`\sigma(t)=[t]_++\log(1+e^{-|t|})`$ now gives visible score exactly $`12K+\log p`$. The partition function is $`e^{12K}`$. All interaction magnitudes are at most $`12\,K`$, and the hidden biases after expanding the disagreements have magnitude at most $`(10+12n)K`$. These are finite real parameters at a fixed point. A finite iteration count only gives numerical approximation. For the smoothed table above one may take $`K=O(n+\log(1/\eta))`$.

## Why the lower bound also applies to closure

There are $`D=n+m(n+1)`$ real parameters. After exponentiating them, each unnormalized visible mass is a polynomial, by summing monomials over hidden words. Write $`N=2^n-1`$. The first $N$ normalized masses are rational functions with a common strictly positive denominator. If $`D\lt N`$, substitute these functions into all monomials of degree at most $s$ in $N$ variables and clear the common denominator to power $s$. This gives $`\binom{N+s}N`$ polynomials in $D$ variables of degree at most $`A s`$ for fixed $A$ depending on the architecture. For large $s$ there are more of them than $`\binom{D+As}D`$ coefficients. A nonzero polynomial relation follows and persists under limits. Its zero set cannot contain the open simplex in these coordinates. For ReLUs, fixing the active sets on the finite cube leaves a linear map in at most $`D+1`$ parameters, including the additive constant. Finitely many proper linear subspaces cannot cover $`\mathbb R^{2^n}`$. These give the two lower bounds in (1).

## Literature comparison and an independent route to the order

[Montúfar, Rauh and Ay, Theorem 4.1 and Corollary 4.2](https://arxiv.org/pdf/1406.3140v1#page=5) give the sufficient width $`2^{n-1}-1`$ by taking disjoint edges. [Montúfar and Rauh, Theorem 8](https://arxiv.org/pdf/1508.03606v2#page=9) allow a reverse-inclusion cover of monomial indices of sizes at least two by stars. Their [Corollary 12](https://arxiv.org/pdf/1508.03606v2#page=11) gives the logarithmic factor in the review. [Montúfar and Morton, Discrete Restricted Boltzmann Machines, Theorem 15](https://www.jmlr.org/papers/volume16/montufar15a/montufar15a.pdf#page=13) already use covering by radius-one balls to obtain full dimension. Full dimension alone permits missing open sets. Equation (2) gives every table, with a simultaneous way to absorb the large center terms required by affine isolation.

There is a short additional deduction for $`U(n)`$ from older theorems alone. [Cooper, Ellis and Kahng, Theorem 9](https://arxiv.org/pdf/math/0309081v1#page=8) give $`K^+(n,1)=O(2^n/n)`$ centers reaching all subsets by deleting at most one element. Complement every set. Each subset $A$ of size at least two is now either a center or one step above a center. In the latter case assign it to any such predecessor. For each center $A$ of size at least two assign $A$ to an arbitrary immediate predecessor, adding at most one new root per center. Each nonempty group assigned to a root $B$ has the form $`\{B\cup\{j\}:j\in J_B\}`$ with $`J_B`$ disjoint from $B$, precisely a star in [Lemma 5](https://arxiv.org/pdf/1508.03606v2#page=7). Order the groups by decreasing leaf cardinality. This is the reverse-inclusion cover required by Theorem 8, so $`U(n)\le 2K^+(n,1)`$. This route gives the approximation order by composition. The three-color argument supplies a direct constant, the finite exact correction with parameter bounds and the tropical conclusion.

**Search scope.** I checked the local archive for universal RBM results, searched for overlapping Hamming balls, asymmetric coverings, ReLU sums and tropical universality, and screened OpenAlex citation results for the star theorem, review and asymmetric covering paper. Among later leads, [conditional models](https://pubmed.ncbi.nlm.nih.gov/34428160/) concern conditional approximation, [the efficiency comparison](https://arxiv.org/abs/2610.39731) concerns resource differences across architectures, and [the four-visible obstruction record](https://doi.org/10.5281/zenodo.24722817) concerns a fixed small size. These were scope checks, without relying on their claims. No direct earlier statement of (1) surfaced in this bounded search. Priority is unresolved, particularly given the short composition above.

## Transfer and checks

The prior [universal mixture bound](j20-mix-universal.md) at `244748bea`, [checked separately](j20-check-universal.md) at `3d844f20a`, uses products of balls exposed by quadratic penalties and an external convex mixture. [The restricted-scope result](../information-dec20/i20-mix-scopes.md) concerns an external label and laws on repeated blocks. Here the allowed operation is addition of hidden-unit contributions to a log score. There is no independent choice of mixture weights on the $`2^m`$ hidden states. The recorded prediction tested preservation of local interpolation under that operation, including the distance-two failure above. Three covers permit a common positive baseline with uniform slack, invariant under bit flips and coordinate permutations. That slack also controls the smooth correction.

* [Python](j20-mix-rbm.py), run with `python3.13 -B`, checks 8,390,640 integer unit and word evaluations over $`3\le n\le12`$, including endpoints and suffix changes. It expands the actual affine weights and tests every word for the chosen tables. Seven additional alternating tables test six numerical correction steps.
* [Lean](j20-mix-rbm.lean) checks the two share identities and bounds, the two disagreement penalties and the fixed-point deduction given the box and Lipschitz estimates. Pinned Lean with `--trust=0` reports only `propext`, `Classical.choice` and `Quot.sound`. Coloring, summation, analytic estimates, dimension and source comparison remain hand arguments.
* This is the author's check. Independent review should try to falsify the simultaneous off-ball inequality, the sign and size of the correction and the common normalization. Reopen the priority judgment on finding an earlier transfer, or the theorem on a failure of those checks. No successor is assumed.
