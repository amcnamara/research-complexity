# Checking the bias and circuit estimates directly

These arguments suffice for [the full exponent (6)](powers.md). They leave the three power blocks, the range of parity sizes and the fixed law before all tests unchanged. The trilinear estimate below follows [Lampert, Lemmas 2.1–2.3](https://arxiv.org/pdf/2404.19704#page=3), with a loss in constants from passing to all sums of two low-rank matrices. It proves just the needed implication over the binary field. The circuit calculation uses fixed-size polynomial interpolation. We also give a deterministic choice for the inner list.

## From bias to three subspaces

For a trilinear form $`T:U\times V\times W\to\mathbb F_2`$ on finite-dimensional binary spaces, write $`M_u`$ for the matrix of the last two arguments and $`N_v`$ for that of the first and last. Define
```math
 Z=\{(u,v):T(u,v,\cdot)=0\},\qquad
 2^{-a}=\frac{|Z|}{|U||V|}=\mathbb E_{u,v,w}(-1)^{T(u,v,w)} .
```
The equality follows by cancellation over $w$. For a given $u$ the number of $v$ in its fiber is $`|V|2^{-\mathrm{rank}(M_u)}`$. Counting also from the other direction gives
```math
 \mathbb E_{(u,v)\in Z}\Big[2^{\mathrm{rank}(M_u)}
              +2^{\mathrm{rank}(N_v)}\Big]=2^{a+1}.
```
Choose a value of $v$ whose conditional mean here is at most this number. Its fiber $`U_0`$ has codimension $`\mathrm{rank}(N_v)\le a+1`$. More than half the $u$ there have $`\mathrm{rank}(M_u)\le a+3`$ by Markov's inequality. Every member of $`U_0`$ is a sum of two such $u$, by intersecting the good set with its translate. Hence all matrices on this subspace have rank at most $`2(a+3)`$.

For any binary linear space of matrices of maximum rank $b$ there are common restrictions of its two arguments of codimension at most $`2b`$ each making all matrices zero. To see this, for $`b\gt0`$ choose a matrix $A$ of rank $b$ and restrict to its left and right kernels. For any other member $M$ let $h$ be its rank on those kernels. In bases where $A$ has an identity block of size $b$ and zeros elsewhere, $h$ is the rank of the complementary bottom-right block. Retain an invertible $h$ by $h$ submatrix there, along with the first $b$ rows and columns. If the resulting submatrix of $M$ is
```math
 \begin{pmatrix}P&Q\\ R&S\end{pmatrix},
 \qquad D=P-QS^{-1}R ,
```
its rank is $`h+\mathrm{rank}(D)`$ by elimination. For $`M+A`$ the rank of this submatrix is $`h+\mathrm{rank}(D+I_b)`$. Both are at most $b$, and the last two ranks sum to at least $b$ by subadditivity. Thus $`h\le b/2`$, also immediate for $`h=0`$. Iterate on the restricted space. The costs per argument sum to at most $`b+b/2+\cdots=2b`$.

Applied to the matrices on $`U_0`$, we obtain vanishing on a product with respective codimensions at most $`a+1,4(a+3),4(a+3)`$. For (8) this contradicts the [nonvanishing argument](powers.md#why-three-blocks-of-powers-work) unless $`a\gt d/4-3`$. The resulting sign bias is at most $`8\cdot2^{-d/4}`$, more than sufficient for replacing the three uniform covectors. No comparison of tensor ranks over different fields is needed.

## Computing the powers with fixed arity interpolation

In the basis used in [the field calculation](load.md#every-choice-fits-the-paid-basis), each large-field product needs one ordinary binary polynomial product of length $r$ followed by linear work. For this product only, interpret the coefficients as constants in the subfield of two elements inside $`\mathbb F_{256}`$. Pad the length to the next power of 128. Split each input into 128 consecutive blocks of equal length $b$, regarding it as a polynomial in $Y$ of degree at most 127 with coefficient polynomials in $z$ of degree below $b$. Ultimately $`Y=z^b`$. Evaluate at 255 fixed distinct field elements for $Y$. Recursively multiply the 255 pairs of coefficient lists of length $b$. Interpolate in $Y$, whose product degree is at most 254, then substitute and add overlapping blocks.

The evaluation and interpolation matrices have fixed size and fixed coefficients. At length $l$ the work outside the recursive products is $`O(l)`$ paid gates, since arithmetic on eight bits costs a fixed number of gates. Recurse over this same eight-bit field and take the binary component of the final coefficients, which are known to lie in the two-element subfield. Thus each product costs $`O(r^{\log_{128}255})`$. The three blocks in (8) together cost
```math
 O(n^{13/16+\log_{128}255})=o(n^2)
```
since $`13/16+8/7\lt2`$. This is the ordinary evaluation and interpolation multiplication method with large fixed constants. The proof of [the earlier reciprocal estimate (4)](load.md#every-choice-fits-the-paid-basis) at its sharper dimension still uses the faster product bound. The present estimate suffices directly for (6).

## Avoiding nonuniform search for the inner list

For a $w$-bit word $v$, view its bits as coefficients of $`P_v`$ of degree below $w$ over the binary field of size $T$, where $T$ is the least power of two at least $`w/\delta`$. For **every** pair consisting of an element $y$ of that field and a binary linear functional $b$ on it, output $`b(P_v(y))`$. These are $`T^2=O(w^2/\delta^2)`$ fixed binary linear tests. For every nonzero word averaging over $b$ first leaves at most $`(w-1)/T\le\delta`$ bias. This is [Alon, Goldreich, Håstad and Peralta, Construction 3](https://johanhastad.se/almostindep.pdf#page=10) applied to the small word. Its extra logarithmic factor in list length is absorbed by (10), since $`Q T^2 w=O(n^{119/64}\log^3 n)`$. Each final index can now use exactly $`\log_2(Q T^2)`$ fair bits in the description sampler before fixing the circuit.

This alternative illustrates the source of the exponent. The shared part generates a polynomial-sized list of linear tests at subquadratic cost. Choosing three wire indices per product uses $`\Theta(\log n)`$ description bits for at most six Boolean gates. Across $`\lfloor n^2/12\rfloor`$ independent triples, the total description entropy available from the choices is of order $H$. The output distribution has min-entropy $`\Omega(H)`$ by (6) applied to signs agreeing with any given output table. Collisions between descriptions therefore cannot reduce the order.
