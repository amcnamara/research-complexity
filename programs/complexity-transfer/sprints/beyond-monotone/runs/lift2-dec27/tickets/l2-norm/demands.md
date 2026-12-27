# Keeping the randomness of odd demands

The first [rounding estimate](rounding.md) at `fbd1db6f9ea9e5e99ac99e4eb28727340d33d56b` pays for the entire absolute mass of a poorly placed frequency. Here the cost can be much smaller. We use orthogonality **after** drawing the mask and before revealing any demand. The result handles even conjunctions with completely flat spectra. Use the same graph, law, charges, closures, test and physical costs throughout. Put $`M=A+1`$.

## A product condition

For any real array $w$ on frequencies define, using the cosets $C$ of the active cut space $`K_D`$,

```math
J_D(w)=\sum_C \left(\sum_{a\in C}|w(a)|^2\right)^{1/2}.
```

It is a norm, bounded by $`\|w\|_1`$ and unchanged by translation. Consequently $`J_D(w*u)\le J_D(w)\|u\|_1`$ by expanding convolution as a sum of translates. For each coset choose $`z_C\in C`$ and for every frequency $a$ in it choose **either** shore $`S_a`$ with cut $`a+z_C`$. Impose the following input condition on each vertex $w$ with $`q_w=\delta_D(\{w\})`$,

```math
S_{a+q_w}=S_a\triangle\{w\}\qquad
\text{whenever }a\text{ is supported on the star at }w.
\qquad (7)
```

This is feasible for all sufficiently large graphs. In a coset containing star frequencies choose one as center and take the smaller shore for each of these frequencies. Differences have at most $`2\Delta`$ edges and the smaller shore then has size at most $`2\Delta/\beta`$ by active expansion. Changing one vertex still keeps it strictly below half.

Form the list of products consisting of the two operands of every gate, and every wire with itself. Its length is at most $`P+2s+2`$. For each listed product $`f,g`$ and ordered pair of cosets $C,L$, choose one set $`H_{C,L}`$ of cut $`z_C+z_L+z_{C+L}`$. Use a common set of $`S_a`$ for the list. All choices may depend on $D$ and the design, **independently of the demands**. Call a pair $`a\in C,b\in L`$ inconsistent for this product when

```math
S_a\triangle S_b\triangle S_{a+b}\ne H_{C,L}.
```

The left side then equals the complement of the right side. Define the nonnegative array

```math
\nu_{fg}(q)=\sum_{\substack{a+b=q\\[0pt]\text{inconsistent pair}}}
|\widehat f(a)\widehat g(b)|.
```

**Claim.** With these choices one has

```math
p\le\mathbb E_D\min\left\{1,\ 64M\sum_{f,g}J_D(\nu_{fg})\right\}. \qquad (8)
```

Inside the expectation one may instead use $`4096M^2\sum_{f,g}J_D(\nu_{fg})^2`$ in place of the linear expression, or the smaller of the two. Thus an exponentially small expected cost per product times a polynomial in the physical budget suffices. One may optimize the choices separately for each mask. These are estimates for the analysis and add no gates.

## Proof

Write $`\sigma(S)=(-1)^{\sum_{w\in S}r_w}`$ and $`T(f)_C=\sum_{a\in C}\sigma(S_a)\widehat f(a)`$. Use $`B(f)=\sum_C|T(f)_C|`$. For a product compare $`T(fg)`$ with the vector whose component in coset $Q$ is

```math
\sum_{C+L=Q}\sigma(H_{C,L})T(f)_C T(g)_L.
```

A consistent pair contributes equally on both sides. For an inconsistent pair the two contributions have opposite signs since $r$ is odd. In component $Q$, their total discrepancy is

```math
2\sum_{q\in Q}\sigma(S_q)
\sum_{\substack{a+b=q\\[0pt]\text{inconsistent pair}}}\widehat f(a)\widehat g(b).
```

For distinct $`q,q'\in Q`$, the two shores are neither identical nor complementary because their cuts differ. Their signs are orthogonal on uniform odd demands. Indeed toggling two demands, one inside their nontrivial symmetric difference and one outside, reverses the sign product and preserves the law. The root mean square discrepancy in this component is therefore at most twice the Euclidean norm of $`\nu_{fg}`$ on $Q$. By the triangle inequality in mean square, the sum of absolute discrepancies over components has root mean square at most $`2J_D(\nu_{fg})`$. The same bound holds for its mean. No independence between different gates or components is needed.

Use $`d=1/(32M)`$. Unless some discrepancy summed in absolute value exceeds $d$, simultaneously

```math
B(fg)\le B(f)B(g)+d.
```

The proof is pointwise from now on. For every Boolean wire, $`B(f)\le B(f)^2+d`$. Thus a score at most half is at most $`2d`$. Every failed input has score zero by (7) and the port cancellation argument of the first proof. At a zero AND with one small operand the new score is at most $`2dM+d\lt1/2`$. At a zero OR with two small operands the score is at most $`4d+4d^2+d\lt1/2`$. The output has score one. Rejection therefore requires an excessive discrepancy at a **listed physical product**. Markov's inequality or its second moment version and a union bound give (8).

This argument does not condition a moment bound on the circuit choosing a particular failed gate. That choice can be entirely biased by the demands. All of the discrepancies are measured before selecting the failure.

## A usable truncation criterion

Suppose $`\widehat f_i=g_i+h_i`$ on all wires, with $`\|g_i\|_1\le B`$ and $`B\ge M`$. The arrays may depend on $D$ only. Include the input frequencies and zero in a common set $W$ supporting all $`g_i`$. Assume that no sum of four members of $W$ is an active cut with both sides of order at least $`v/6`$. Then every coset meeting $`W+W`$ has a center in that set such that each frequency there has a unique representative of size less than $`v/6`$. Take those representatives. This meets (7). For any pair from $W$ the three representatives have symmetric difference of size below half. Taking the smaller shore for $`H_{C,L}`$ makes all such pairs consistent. Complete the choices arbitrarily where unconstrained.

The pointwise product weight on inconsistent pairs has no contribution from two retained parts. Expanding $`\widehat f_i\widehat f_j`$ on the pair of indices with the first operand split, then the second in the retained term, gives

```math
\nu_{ij}\le |h_i|*u_j+|g_i|*|h_j|,
\qquad J_D(\nu_{ij})\le B(J_D(h_i)+J_D(h_j)).
\qquad (9)
```

Thus if the four-sum condition fails with probability $`\xi`$ and $`\mathbb E_D J_D(h_i)\le\rho`$ on each wire, then

```math
p\le \xi+128MB(P+2s+2)\rho. \qquad (10)
```

The expectation for each tail can even be restricted to the good masks without renormalizing. In particular it suffices to have $`J_D(h_i)`$ small where ordinary absolute discarded mass is one. The [local parity application](local.md) shows how this distinction permits many dense Fourier spectra.
