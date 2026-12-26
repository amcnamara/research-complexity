# Assigning addresses on many families of witnesses

A fixed bank of independent address inputs can be pinned. Here is a way to distribute addresses over witnesses themselves. It is nonuniform. All gates in this lemma describe a Boolean relation among vertex choices in a graph. They do not evaluate the native edge inputs.

**Lemma.** Fix positive constants $A,D$. For every sufficiently large $m$ and every list of at most $`2^{Am}`$ subsets of $`\{0,1\}^m`$, there exists one Boolean circuit of size $`O_{A,D}(m)`$ with $`\ell\le D\log_2 m`$ prescribed output bits such that every listed set of size at least $`2^{K\sqrt m}`$ attains every address in $`\{0,1\}^\ell`$. Here $K$ is a sufficiently large constant depending on $A$. The basis is binary AND, binary OR and unary NOT with arbitrary fan-out. The list can include one set per assignment of constants and live positions among $`O(m)`$ wires, as long as the sets are specified **before** the address circuit is chosen.

## Compress the witness

Let $r$ be a sufficiently large constant times $`\sqrt m`$ rounded up to a multiple of 128. We handle sets of size at least $`2^{4r}`$ by increasing $K$. Use a binary linear encoder on $m$ bits of length $`O(m)`$, relative distance $`\delta\gt0`$ and linear gate size. This is [Spielman, IEEE Transactions on Information Theory 42 (1996), Lemmas 3 and 18 and Theorem 19](https://www.cs.yale.edu/homes/spielman/PAPERS/linearTimeIT.pdf#page=8). The recursive checks use fixed linear codes. Padding the message by zero to the next available length $`n_0 2^j`$ costs a constant factor.

Choose $r$ independent parity rows. For each row make $`Cr`$ independent trials, each reading zero with probability one half and a uniform encoded position otherwise. Return the parity of the trials. For any nonzero difference the expected sign $`(-1)^{\mathrm{parity}}`$ is at most $`(1-\delta)^{Cr}\le 2^{-r}`$, and is nonnegative. Linearity gives the same bound for every nontrivial linear combination of independent differences. On $s$ independent differences, the probability one row vanishes on all of them is at most $`2^{-s}+2^{-r}`$ by expanding the product of the zero indicators as averages of signs. This map $P$ to $r$ bits costs $`O(r^2+m)`$ gates once its trials have been fixed.

For a listed set $F$ of sufficient size put $`p(P)=\Pr[P(X)=P(X')]`$ for independent uniform samples from $F$. Its $r$-th moment over $P$ is the probability of $r$ simultaneous collisions for independent pairs. A new difference has point probabilities at most $`1/|F|`$. The probability their rank is below $`r/2`$ is at most

```math
2^r (2^r/|F|)^{r/2}.
```

Indeed at least half the steps would then lie in the span of earlier rows of differences. Union bound over their indices and condition successively. At rank at least $`r/2`$, the conditional probability of all collisions is at most $`(2^{-r/2}+2^{-r})^r`$. Thus $`\mathbb E_P p(P)^r\le 2^{-r^2/4}`$ for large $r$. Markov's inequality gives $`p(P)\le 2^{-r/8}`$ except with probability $`2^{-r^2/8}`$ or less. Fix one $P$ good for every large listed set by a union bound. The law of $`P(X)`$ now has every point mass at most $`2^{-r/16}`$ for every such set.

## Color the compressed values

For $`z\in\{0,1\}^r`$ let $`q(z)=(z_i z_j)_{i,j}`$ over the binary field, including the diagonal. Take $`\ell`$ independent uniform linear functionals on these features, giving the address $`H(z)`$. Fix one of the compressed laws and one address $a$. For $`k=r/64`$ even, consider the $k$-th moment of
```math
\Pr_Z[H(Z)=a]-2^{-\ell}
```
over $H$. Expand using $k$ independent samples $`Z_i`$. The conditional expectation of the product of centered indicators vanishes if any one feature vector lies outside the span of the others. Indeed that one output is then uniform and independent of the other outputs. Otherwise the space of binary dependencies on the $k$ feature vectors has a vector of weight at least $`k/2`$. Every coordinate is nonzero in some dependency, hence a uniform dependency has expected weight $`k/2`$.

For a dependency with support $S$ of size $`s\ge k/2`$, let $W$ have rows $`Z_i`$ for $`i\in S`$. Then $`W^{\mathsf T}W=0`$. The column space is contained in its orthogonal complement in dimension $s$, so the rank is at most $`s/2`$. At least $`s/2`$ rows lie in the span of predecessors within $S$. For any specified such positions each conditional probability is at most $`2^{k-r/16}`$. Taking a union bound over $S$ and the dependent positions, and bounding every product by one in absolute value, gives a moment at most

```math
2^{2k}(2^{k-r/16})^{k/4}=2^{-\Omega(r^2)} .
```

A missing address gives absolute deviation $`2^{-\ell}`$. Markov costs a factor $`2^{k\ell}=2^{o(r^2)}`$. Taking the constant in $r$ large enough handles every address and every listed set simultaneously. This proves existence.

For each output evaluate $`z^{\mathsf T}Bz`$ with a fixed binary matrix $B$. Divide the $r$ inputs into groups of $`\lfloor\log_2 r\rfloor`$ bits. In each group form the parities of all its subsets by adjoining one bit to a previously computed subset. This takes $`O(r)`$ gates per group. Each row of $Bz$ then costs $`O(r/\log r)`$ gates by summing one tabulated value per group. The final products and parity cost $`O(r)`$ more. All $`O(\log m)`$ outputs together cost $`O(r^2)=O(m)`$ gates. This accounting shares the same parity tables.

**Scope.** This lemma concerns large families of distinct words. If different words become witnesses for the same surviving input after pins, obtaining one word of a particular color does not force the address of that input. Nor can one apply the lemma directly to a family chosen as a function of its own coloring. A joint application needs to address both issues.
