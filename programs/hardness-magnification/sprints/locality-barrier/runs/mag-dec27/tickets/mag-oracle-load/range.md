# Extending the bias estimate to every smaller parity

Use [the same parameters, cost convention and power construction](powers.md). We can also meet the parity premise used in [the supervisor's arbitrary-address comparison](../../reports/2026-12-27-123944-address.md#controlling-shared-inputs-by-conditional-centering) at `0fd5d85db07174052af3f0cfb1648b8e1ac31d8e` with $`F=H`$. This note concerns the input distribution only.

**Claim.** One law on $Y$ satisfies (6) and
```math
 \left|\mathbb E\,\chi_S(X)\right|\le 2^{-cH}
 \quad(1\le |S|\le t^3),\qquad
 \chi_S(X)=(-1)^{\sum_{x\in S}X_x},\quad c=1/2048,
 \qquad (11)
```
for sufficiently large $n$, where $`t=2^{\lceil(3/4)\log_2 n\rceil}`$. In particular $`t^3\ge n^{9/4}`$, whereas $`H/\log_2 n=2n^2`$. A further change of probabilities on the **same** support makes the law exactly $`\Omega(n\log n)`$-wise independent and preserves (6) and (11) with a smaller absolute $c$. The order for exact independence cannot be improved on $Y$.

## Short parities

In [the power argument](powers.md#why-three-blocks-of-powers-work), the actual condition for (9) to give a contradiction is
$`3dt\lt |S|\le t^3`$.
Thus throughout that interval the absolute bias is at most $`(7n^{-1/64})^{\lfloor n^2/12\rfloor}=2^{-(1/1536+o(1))H}`$.

To cover the remaining interval put $`b=3dt`$. Independently choose $b$ uniform coefficients in the large binary field $K$ from (8). On address $x$ evaluate their polynomial of degree below $b$ at $x$ and take one fixed nonzero binary linear functional of its value. XOR this bit into the output. For any $b$ distinct addresses, interpolation gives independent uniform field values, hence independent fair bits. The shorter parities now have zero bias, and bias on the longer interval cannot increase by independence. This proves (11). The large-set moment proof of (6) applies unchanged. In particular one can use any exponent constant strictly below $`1/1536`$ in (6) for fixed $u$ and $`\epsilon`$. The contribution from few singletons is bounded by $`2^{-(1/2+o(1))H}`$ and the Fourier and normalization factors outside (7) are $`2^{o(H)}`$.

For every fixing, Horner evaluation takes $`O(b)`$ field additions and products. Since $`b=O(n^{13/16})`$, this costs $`o(n^2)`$ even using [the fixed-arity interpolation calculation](elementary.md#computing-the-powers-with-fixed-arity-interpolation). Together with the base cost of at most $`6\lfloor n^2/12\rfloor+o(n^2)`$ and one XOR this fits $s$. The additional coefficient bits chosen in advance number $`O(bn)=o(H)`$. The same polynomial method was used **after hashing** in [the earlier count calculation](../mag-oracle-isolation/cycles.md#small-parity-biases-at-the-paid-threshold) at `ccec1445f87b2a549af43513b32a58ef7c1762ff`. Here the evaluation points are the uncompressed addresses.

One useful consequence is a uniform pointwise comparison on any fixed set of at most $`cH/2`$ distinct positions. For a pattern on $l$ such positions its probability is
$`2^{-l}(1\pm 2^{-cH/2})`$,
by expanding its indicator as $`2^{-l}`$ times the product of the $l$ single-bit sign agreements plus one in each factor. Each consistent leaf of a deterministic adaptive raw-bit tree reading that many distinct positions on its path is exactly a pattern event, even with repeated reads. Summing over disjoint leaves preserves the same relative bounds on any event determined by the leaf.

## Exact short marginals without leaving the positive set

Let $`\mu`$ be the law in (11) and $`a=\lfloor cH/(4n)\rfloor`$. Index by the collection $`\mathcal I`$ of sets of at most $a$ positions, including the empty set. Its size $M$ satisfies $`M\le(a+1)N^a\le2^{cH/3}`$ eventually. Form the real Gram matrix
```math
 G_{S,T}=\mathbb E_\mu(\chi_S\chi_T)
        =\mathbb E_\mu\chi_{S\mathbin{\triangle}T}.
```
It has diagonal one, and every off-diagonal entry has magnitude at most $`2^{-cH}`$, since $`2a\le t^3`$. Thus in induced column-sum norm $`\|G-I\|_1\le M2^{-cH}=\rho`$. For $`\rho\lt1/2`$, the geometric series gives
```math
 \lambda=G^{-1}e_{\varnothing},
 \qquad \|\lambda-e_{\varnothing}\|_1\le \frac{\rho}{1-\rho}.
```
Multiply the probability of each table by $`w(X)=\sum_{T\in\mathcal I}\lambda_T\chi_T(X)`$. Uniformly $`|w-1|\le2\rho`$, so every old atom stays positive. The equation $`G\lambda=e_{\varnothing}`$ gives normalization and vanishing of every nonempty parity through size $a$. Expanding point indicators gives exact uniform marginals of size up to $a$. All event probabilities change by at most a relative $`2\rho`$ and parity means by at most an additive $`2\rho`$, proving the stated bounds with $`c/2`$. This is an existence argument for a law. It requires no reweighting computation by the address circuit and asserts no efficient sampler for the modified probabilities.

For comparison, [Alon, Goldreich and Mansour, Theorem 2.1 and its proof](https://www.tau.ac.il/~nogaa/PDFS/agolman6.pdf#page=4) correct parity biases by mixing in distributions on parity classes of the full cube. Our calculation needs the small off-diagonal entries through **twice** the desired order and keeps all mass on the original support. For an upper bound on exactness, if a law is $`2j`$-wise independent with fair marginals, the characters indexed by sets of size at most $j$ are orthonormal on its support. Thus
```math
 \sum_{i\le j}\binom Ni\le |Y|\le 2^{O(H)} .
```
First this precludes $`j\ge\sqrt N`$ eventually, by taking the term at $`\lfloor\sqrt N\rfloor`$. Then $`\binom Nj\ge(N/j)^j\ge2^{nj/2}`$ gives $`j=O(H/n)`$. This is the usual orthogonal array dimension bound and applies to arbitrary weights.

## Range adjustment

For any fixed $`0\lt\eta\lt1`$ the construction can instead cover every nonempty parity through $`n^{3-\eta}`$ with exponent $`\Omega_\eta(H)`$. Take
```math
 t=2^{\lceil(1-\eta/3)\log_2 n\rceil},\qquad
 d=\lceil n^{\eta/12}\rceil,\qquad
 \delta=n^{-\eta/48}.
```
Then $`dt=O(n^{1-\eta/4})`$, so the powers and extra polynomial fit by the [fast product bound](load.md#every-choice-fits-the-paid-basis). The number of gates for (10) is at most $`O(n^{2-\eta/4+3\eta/48}\log^4 n)=o(n^2)`$. The bias per triple is at most $`7\delta`$, and $`t^3\ge n^{3-\eta}`$. All choices depend on the fixed range exponent before any tests are given. No bound on parities of arbitrary length at exponent $H$ is asserted.
