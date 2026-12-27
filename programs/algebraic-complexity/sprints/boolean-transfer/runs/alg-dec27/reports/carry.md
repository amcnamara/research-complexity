# Complementary monomials and the cost of multiplying weight bits

**Supervisor calculation · formal and compare · candidate.** Let $`M`$ count binary ANDs on the full Boolean cube, with arbitrary affine operations over $`\mathbb F_2`$, constants and reuse free. Write $`e_k`$ for the elementary symmetric polynomial of degree $`k`$. Take disjoint blocks $`X_i`$ of $`2k_i`$ bits each, where the $`k_i`$ are powers of two, $`1\le i\le b`$, $`b\ge1`$. Allow $`t\ge0`$ additional distinct bits with product $`Z`$. Put $`N=t+2\sum_i k_i`$ and $`d=t+\sum_i k_i`$. Then

```math
 P=Z\prod_i e_{k_i}(X_i),\qquad
 M(P)=\min_{\deg E\lt d} M(P+E)=N-b-1. \qquad (1)
```

Here $`E`$ can be any lower-degree squarefree polynomial, including zero. It may mix the blocks. In particular one can compute one selected bit of the weight of $`2k`$ inputs, at weight $`k`$ a power of two, with exactly $`2k-2`$ ANDs. The same lower bound applies to every change of its lower layers. The statement prices a scalar output, even when its dependencies are redesigned.

## The degree comparison

CONTEXT proposed bounding the degree of a product of two translates in `bt-selector`. I give the short argument here to make the application reproducible. For a circuit with $`g`$ ANDs computing $`f`$ and every direction $`u`$,

```math
 \deg_x(f(x) f(x+u))\le g+1. \qquad (2)
```

Use the canonical squarefree degree throughout. For affine $`f`$ the product is $`f`$ or zero. Discard a first AND if its input linear parts are dependent, since its value is affine. Otherwise among its two affine inputs and their sum choose a form whose linear part annihilates $`u`$. On either level set of that form, both factors use the same restriction of the circuit, translated within that level set. The gate becomes affine there, including when the sum is fixed. The induction bound on each slice is $`g`$. Interpolating the two restrictions in this one affine coordinate increases the degree by at most one. Invertible affine changes preserve degree by substitution in both directions.

Write $`\Delta_I`$ for the successive coordinate differences at names in $`I`$. A difference drops the named variable from every term containing it and kills the other terms. Expanding the differences as a sum of translates gives

```math
 \deg(f\Delta_I f)\le M(f)+1. \qquad (3)
```

## A coefficient occupied by an odd number of pairs

Replace each symmetric block in (1) by any homogeneous squarefree $`P_i`$ of degree $`k_i`$ on its $`2k_i`$ variables. Here $`k_i`$ can be any positive integer. Suppose that in each block there are **an odd number of unordered complementary pairs** of monomials present in $`P_i`$. The lower bound of (1) still holds.

Indeed, select one name $`v_i`$ in each block. Let $`I`$ consist of these names and all $`t`$ extra names. Take $`f=Z\prod_i P_i+E`$. In $`f\Delta_I f`$ examine the monomial on all names except the $`v_i`$. Its degree $`N-b=2d-|I|`$ is the largest possible. Terms from $`E`$, or a repetition in either product of monomials across the two factors, cannot contribute at this degree. Hence we only need the top layers with disjoint supports.

The differentiated copy loses all extra names. In block $`i`$ its original term has to contain $`v_i`$, and the undifferentiated term must omit $`v_i`$. They must have been complementary to cover all the other names without repetition. Each unordered complementary pair has exactly one such orientation. Independent choices across blocks give an odd coefficient, proving the bound by (3). A single complementary pair per block recovers the [selector example (25)](https://github.com/amcnamara/research-complexity/blob/1da95f20c56ad1f0bf5645c49c99b9b0d2da8a57/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-exterior/comparison.md) when the block sizes and extra names agree. The supervisor supplied that deletion test to CONTEXT. The present count permits additional terms and cancellation.

For $`e_k`$ the count is $`\binom{2k-1}{k-1}`$. When $`k`$ is a power of two, all coefficients of $`(1+z)^{2k-1}`$ are one in the binary field, by multiplying by $`1+z`$ and using Frobenius. For $`k=3`$ the count is ten and the indicated coefficient vanishes. No converse lower bound follows from this vanishing.

## Attainment and limits

On a word of weight $`w`$, the value of $`e_k`$ is $`[z^k](1+z)^w`$. Factoring this polynomial by the binary digits of $`w`$ shows that for a power of two this is its bit of weight $`k`$.

For an even list of $`n`$ equally weighted bits, replace triples by their XOR at the same weight and their majority at twice the weight. The majority of $`x,y,z`$ is $`x+(x+y)(x+z)`$ over the binary field. When two bits remain, use their sum and one AND for their carry. The list of doubled weight has $`n/2`$ bits produced by $`n/2`$ ANDs. The one remaining low bit can be ignored when computing a higher bit. Starting at $`2k`$ stop with two bits of weight $`k`$ and XOR them. This costs $`k+k/2+\cdots+2=2k-2`$ for $`k\ge2`$ and zero for $`k=1`$. Combining the $`b`$ outputs with the $`t`$ extra bits costs $`b+t-1`$ more ANDs. This gives (1) even with no perturbation.

[Boyar and Peralta](https://www.nist.gov/publications/tight-bounds-multiplicative-complexity-symmetric-functions) give the exact price of all the weight bits together. [Brandão, Çalık, Sönmez Turan and Peralta](https://www.nist.gov/publications/upper-bounds-multiplicative-complexity-symmetric-boolean-functions) already report six ANDs for the elementary symmetric function of degree four on eight bits. The issue here is lower-layer stability and charging shared gates across disjoint blocks. Priority remains open.

[Replay](carry.py) checks all 65,812 words for $`k=1,2,4,8`$, the central parity test through $`k=128`$, 4,150 coefficient families including even controls, and 32 choices of deletions in a perturbed product. Run `python3 -B carry.py` in this directory. The general argument is by hand. The independent selector assignment does not review this generalization.
