# Two controls for the exact amplitude comparison

Supervisor audit, 20 December 2026. These retrospective hand arguments test the geometric hypothesis of [the coordinator construction](j20-bertini.md) and its [nine-state stationary extension](j20-bertini-source.md). [Rational controls](j20-supervisor-conic.py) check the finite identities. Independent review of these controls and prior resolution remain open.

## A finite obstruction and a conic control

Write $M$ for the matrix with entries $`1+2^{-(i+j)}+3^{-(i+j)}`$. Six rows and six columns already exclude amplitude rank two. Suppose an amplitude factored through two complex coordinates. Squaring its modulus factors $M$ by the trace pairing of two lists of rank-one Hermitian matrices of size two, by taking outer products of the row and column vectors. Both real spans have dimension at least three since $M$ has rank three. They cannot both be four because the pairing is nondegenerate. On a side of dimension three the map from that span to the corresponding rows or columns of $M$ is injective. Therefore the outer products on that side are an invertible linear image, onto their span, of $`(1,2^{-i},3^{-i})`$. The determinant restricts to a nonzero quadratic there. Indeed a sum of two nonparallel positive rank-one matrices is positive definite. But its vanishing on all six vectors is impossible. The six quadratic monomials give the Vandermonde bases $`1,1/2,1/3,1/4,1/6,1/9`$.

Let $k$ denote total Hamming weight. Replace the third base denominator by four. Both ordinary and nonnegative ranks still equal three, yet $`1+e^{\mathrm i\pi/3}2^{-k}`$ is an exact two-path amplitude before normalization. The squared modulus is $`1+2^{-k}+4^{-k}`$. This family lies on a conic. I checked the monomial matrix by rational elimination on every six-index subset of the first ten indices, 210 per base, obtaining ranks six and five respectively. The [pinned script](j20-bertini.py) also passed five Vandermonde checks, 63 normalizers and 93,660 entries. The finite test rules out one small bond. Divergence still uses the geometric argument.

## A stationary realization with three states

There is a stationary binary process with full support and nonnegative train width three whose **exact** complex Born width tends to infinity in chronological order. Use states indexed cyclically from zero through two. In state $j$ output zero and stay with probability $`q_j`$, otherwise output one and advance cyclically. Take

```math
 q=(1/2,1/3,1/5),\qquad \pi=(8,6,5)/19,\qquad D=\prod_j(1-q_j)=4/15 .
```

The outgoing advance flow $`\pi_j(1-q_j)=4/19`$ is constant, so $`\pi`$ is stationary. The hidden chain is primitive by its loops and cycle. Future bits are generated from the current state by the same kernel, hence inherit exponential mixing. Every bit has positive probability from every state.

Consider length $`6m+r`$ for $`0\le r\le5`$. Use $`2m`$ blocks from `000` and `111` followed by $r$ ones. Both blocks return to their initial state. Their weights are $`q_j^3`$ and $D$. Select one half-word of each possible zero-block count on each side of the cut after $m$ blocks. Include the final ones on the right. With $`k=i+l`$ the total number of zero blocks, the matrix entries are

```math
 D^{2m-k}q_0^{3k}
 \sum_{j=0}^2 c_{j,r}(q_j/q_0)^{3k},
 \qquad c_{j,r}=\pi_j\prod_{s=0}^{r-1}(1-q_{(j+s)\bmod 3}).
```

The prefactor separates into row and column scalings. Removing it and dividing by $`c_{0,r}`$ preserves the minimum amplitude rank by square-root scalings. For each fixed residue the two bases $`(2/3)^3`$ and $`(2/5)^3`$ are multiplicatively independent by the primes three and five. The positive coefficient ratios rescale only the column coordinates. Thus the same [hyperplane argument](j20-bertini.md#an-irreducible-inverse-image-is-impossible) applies to the two dense sequences. Each of the six subsequences has diverging minimum amplitude rank. The ordinary rank of the selected matrix is already three for $`m\ge2`$ by the Vandermonde minor and positive coefficients.

I replayed 2,040 words for the nine-state control, then checked 2,040 block words for this construction with a forward recursion independent of the formula. At every block boundary the conditional probability of the union of the two allowed blocks is at most $`1/8+4/15\lt1`$. Restriction to those words therefore loses exponentially much mass. No fixed-error conclusion follows from this argument. The [separate ratio test](j20-ratio.md) uses a different premise and targets fixed error.
