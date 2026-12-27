# One law for unrelated affine tests

**Candidate source lemma.** A single distribution of easy tables has uniform small sets of rows and nearly uniform values on every fixed independent list of at most $`8sn`$ binary affine forms on the last quarter. In particular, for a menu of at most $`2^{sn}`$ full-rank tests, with probability at least $`1-2^{-6sn}`$ **every** word matching any test has a short certificate for a negative reply. The exceptional set can depend on the menu. The distribution does not.

## Parameters and model

Choose the integer degree $`j\ge1`$ before the powers. Use [the sweep parameters](../tape-scale-sweeps/columns.md) at `27d683cd64dc816ce2ef80d255a8f4661ee46427`. Logs are binary.

```math
\begin{aligned}
\sigma&=1/(2j+2),& \mu&=1-\sigma/2,& \nu&=1/(j+2),\\[0pt]
\alpha&=(j+2)\sigma,& N&=2^n,& L&=N/4,\\[0pt]
S&=\lfloor N^\mu\rfloor,& a&=\lfloor\alpha n\rfloor,& M&=2^a,\\[0pt]
s&=\lfloor M^\nu\rfloor,& h&=\lceil 8sn\rceil=8sn,& t&=h+n .
\end{aligned}
```

In particular $`\alpha\nu=\sigma`$, $`\alpha+j\sigma=1`$, $`s=\Theta(N^\sigma)`$ and $`h=o(\min(L,M))`$. All claims are for sufficiently large lengths. As before $`Y_m(u)`$ consists of all raw tables on $`m`$ variables in increasing binary address order computable by at most $`u`$ binary AND, binary OR and unary NOT gates. Inputs, constants, fanout and output choice are free. The exact source language at this length is $`A=Y_n(S)`$ on the full domain. The oracle's positive set here is $`B=Y_a(s)`$. By [the pruned tree count](../tape-scale-stream/cut.md#model) at `f8d6801feb03ac658231f08659784d708477d615`,

```math
\log |B|\le(s+1)\log(a+s+2)+O(s+1)\le(\sigma+o(1))sn,\qquad
\log |A|=O(Sn)=o(N). \qquad (1)
```

Use the fixed prefix $`0^{3L}`$ and let $`z`$ be the entire last quarter. A test chooses an ordered list $`I`$ of $`h`$ distinct positions in a length-$`M`$ word, and a fixed affine function $`F:\mathbb F_2^L\to\mathbb F_2^h`$. A word $`y`$ matches if $`y_I=F(z)`$. A menu is a fixed collection of such pairs, possibly nonuniform in length. It may depend on the machine and the public source law. Its positions and coefficients must be fixed before sampling the donor. They can differ between every pair.

## Independent translation

Fix any constant $`0\lt\delta\le1/3`$, for example $`1/4`$. Let $`U=\lfloor\delta S\rfloor`$, $`b=2^{\lceil\log n\rceil}`$ and $`J=\lfloor\sqrt{\mu U/2^{18}}\rfloor^2`$. Draw the [old polynomial word](../tape-scale-stream/travel.md#source-parameters-and-gate-cost) $`Z`$ with $`L/b`$ rows. The row at its padded binary index is the field value of a polynomial with $`J`$ independent uniform coefficients in $`\mathbb F_{2^b}`$, starting at degree zero. Use the fixed binary basis for both arguments and values. Any fixed set of at most $`J`$ rows is jointly uniform by interpolation. The cited argument, using [Ballet et al., v2, Corollary 8.10](https://arxiv.org/pdf/1906.07456v2#page=31) as an external rank bound, gives gate cost at most $`U/128+o(U)`$.

Independently choose $`u`$ uniform in $`K=\mathbb F_{2^t}`$ and $`w`$ uniform in $`\mathbb F_2^t`$. Fix a polynomial basis of $`K`$ at each length. With brackets denoting the coordinates in that basis take

```math
R_i=\langle w,[u^i]\rangle_{\mathbb F_2},\quad 0\le i\lt L,\qquad
z=Z\oplus R,\qquad x=0^{3L}z . \qquad (2)
```

Use $`u^0=1`$ even at zero. This is [Alon, Goldreich, Håstad and Peralta, Construction 3 and Proposition 3](https://www.math.tau.ac.il/~nogaa/PDFS/aghp4.pdf#page=10). All probabilities count the seeds with multiplicity. There is no conditioning on distinct truth tables.

For a fixed seed the circuit for $`R_i`$ takes the $`n-2`$ bits of $`i`$. For each bit select either one or the fixed field constant $`u^{2^k}`$ for that exponent position $`k`$, multiply the selected elements and take the fixed dot product. One product takes $`O(t^2)`$ gates. In a polynomial basis the raw convolution uses $`O(t^2)`$ bit products and XORs, and reduction is a fixed binary linear map from $`2t-1`$ bits to $`t`$ bits. Each XOR costs at most four gates. Thus

```math
O(nt^2)=O(n^3 N^{2\sigma})=o(S),\qquad
\mu-2\sigma=1-5\sigma/2\ge3/8 .
```

The combined tail fits $`U`$ including the final XOR. Testing the two high address bits and masking this tail gives a circuit within $`S`$. Hence **every seed is YES**. The basis and the constants enter existential gate counts. Neither the reduction nor a uniform generator has to find them. For each fixed $`(u,w)`$ the distribution of any at most $`J`$ rows of $`z`$ is still exactly uniform. In particular this also holds on averaging over the shifts.

## Probability of one affine value

In the other order of conditioning, fix all coefficients of $`Z`$. Let $`G`$ have $`r\le h`$ independent linear rows with arbitrary affine offsets, and fix a target $`c\in\mathbb F_2^r`$. A nonempty subset of the output rows has nonzero coefficient vector $`\lambda`$ on the raw suffix. Its parity on $`G(z)\oplus c`$ is a fixed bit plus

```math
\left\langle w,\left[P_\lambda(u)\right]\right\rangle,\qquad
P_\lambda(X)=\sum_{i=0}^{L-1}\lambda_i X^i .
```

This is a nonzero formal polynomial over $`K`$ of degree at most $`L-1`$. At any nonroot one can flip a coordinate of $`w`$ where the evaluated polynomial has a one. This permutes the masks and reverses the sign of that parity. At most $`L-1`$ choices of $`u`$ remain, so the absolute mean sign is at most $`(L-1)2^{-t}`$.

To test equality with $`c`$, multiply the $`r`$ factors $`(1+(-1)^{G(z)_i+c_i})/2`$ and expand by subsets. The empty subset contributes $`2^{-r}`$. Therefore

```math
\left|\Pr[G(z)=c\mid Z]-2^{-r}\right|
\le (1-2^{-r})(L-1)2^{-t}\lt 2^{-h-2}. \qquad (3)
```

The argument also handles $`r=0`$. [Atoms.lean](Atoms.lean) proves the upper count by this expansion, root counting and cancellation, given the polynomials and the flip property. The two kinds of uniformity above have **different conditioning**. Neither argument assigns uniform probabilities after observing a chosen test, a path or a successful event.

## Exclude positive projections before making any choices

A full-rank test can match a positive word only if $`F(z)\in\pi_I(B)`$, where $`\pi_I`$ takes the ordered coordinates. From (3), for every fixed $`Z`$ the probability of this happening for **some** test in the menu is at most

```math
2^{sn}|B|(2^{-h}+2^{-h-2})
\le 2^{-(7-\sigma-o(1))sn}\le 2^{-6sn}. \qquad (4)
```

This bound survives averaging over $`Z`$. The union is over the entire menu, independent of the schedule and the number of calls. Outside this event any matching submitted word has a zero certificate consisting of its $`h`$ actual positions and values. Keeping them unchanged rules out every positive completion. Its unspecified positions can depend on all the data and the computation.

One law works for each fixed menu with the same bound. There is no common exceptional set for all menus. After seeing $`z`$ one could choose the offset of a single full-rank affine map so that its value on that $`z`$ is zero, matching the constant-zero positive word. Permitting the computation to **select among** fixed tests is fully covered by (4).
