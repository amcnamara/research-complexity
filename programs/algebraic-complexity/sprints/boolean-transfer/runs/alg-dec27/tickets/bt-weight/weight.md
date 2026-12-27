# One weight bit with arbitrary lower-degree changes

**SYNTH · compare · candidate.** Work on the whole Boolean cube in the unique squarefree representation over $`\mathbb F_2`$. Write $M$ for the minimum number of binary AND gates in a circuit, with constants, affine operations and fanout free. Write $`e_k`$ for the sum of all degree-$`k`$ squarefree monomials in $n$ variables. For $`k=2^s\ge2`$, $`n\ge2k`$ and $`m=\lfloor n/2\rfloor`$,

```math
 \boxed{
 m+k-2\ \le\ \min_{\deg E\lt k} M(e_k+E)
 \ \le\ M(e_k)
 \ \le\ \sum_{j=1}^s\left\lfloor\frac{n}{2^j}\right\rfloor .}
 \qquad (1)
```

Thus the lower bound is attained by the actual bit at $`2k\le n\le2k+3`$, and for all $`n\ge4`$ when $`k=2`$. It also holds for every symmetric Boolean function of degree $k$, since its top squarefree layer is necessarily $`e_k`$. The alteration $E$ in (1) can instead be completely asymmetric. Gates may be redesigned jointly for the entire perturbed function. The proof does not require the circuit to output $E$.

The supervisor proposed the Pfaffian restriction test leading to (1). The [supervisor's carry calculation](https://github.com/amcnamara/research-complexity/blob/be9ee18aa4f39716d877c0aeb74b979185213370/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/reports/carry.md) supplies the endpoint with $`2k`$ variables. Here is the full implication, including a direct determinant proof of the characteristic-two substitution step.

## The top coefficient after any affine substitution

For column vectors $`u,v\in\mathbb F_2^n`$ put

```math
 B(u,v)=\sum_i u_i v_i+\left(\sum_i u_i\right)\left(\sum_i v_i\right).
```

This is the alternating polar form of $`e_2`$. Its matrix $`B=I+J`$ has ones exactly off the diagonal, with $J$ all ones. Its kernel consists of zero for even $n$ and the span of the all-ones vector for odd $n$, by solving $`x=(\sum_i x_i)\mathbf1`$. Hence its rank is $`2m`$.

Take any affine substitution $`x=a+Vy`$ and select $k$ new coordinates indexed by $C$. Their columns form the $`n\times k`$ matrix $A$. **For every even $k$**, the squarefree coefficient of $`\prod_{j\in C} y_j`$ in $`(e_k+E)(a+Vy)`$ is

```math
 \sum_{\substack{S\subseteq[n]\\[0pt]|S|=k}}\det A_{S,:}
 =\det(A^{\mathsf T} B A)
 =\mathrm{Pf}(A^{\mathsf T} B A).
 \qquad (2)
```

To use all $k$ coordinates, every factor must supply a distinct one. Offsets, repeated choices and lower-degree monomials can only contribute below degree $k$. For each set of old names the surviving products sum to a determinant since signs are trivial. This proves the first expression, equally the sum over injections from $C$ to the old names.

Expand the middle determinant by Cauchy–Binet twice. The summand indexed by a pair of subsets $`S,T`$ of size $k$ is

```math
 \det A_{S,:}\,\det B_{S,T}\,\det A_{T,:}.
```

The two terms with $`S\ne T`$ exchanged cancel by symmetry. Each principal submatrix of size $k$ has determinant one since $`(I_k+J_k)^2=I_k`$ for even $k$. Each binary minor is its own square. This proves the first equality for all matrices, including singular ones and odd ambient dimension. For the last equality one can pair a permutation in the determinant with its inverse. The nonvanishing unpaired permutations are fixed-point-free involutions and give precisely the matching terms, since squared entries are unchanged. No division by a factorial is used.

The Pfaffian minor identity itself is classical. See [Ishikawa, FPSAC 1995, Theorem 2.1 and (2.3)](https://fpsac-archive.github.io/FPSAC95/ARTICLES/38.ISHIKAWA.pdf#page=2), where the all-minors case is credited to Okada. Its alternating sign matrix reduces to $`I+J`$ in characteristic two. The proof above only needs the first equality.

## Charging affine cuts under redesign

Use any circuit for $`f=e_k+E`$ with $g$ ANDs. Apply $`m-k`$ cuts. At each step consider a first remaining AND in topological order. Its inputs are affine. If the gate is itself affine, replace it everywhere at no cost. Otherwise one nonconstant input can be fixed to zero by one affine equation, and the gate disappears at every use. Either step deletes at least one gate. This is the gate elimination in [Boyar and Peralta, Lemma 7](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=51208).

Each cut restricts the current direction space by codimension at most one. In a basis adapted to the cut one row and column at most are deleted from the form matrix, losing at most two in rank. At every step, including the end, the restricted form has rank at least

```math
 2m-2(m-k)=2k .
```

Such a form has a nonsingular subspace of dimension $`2k`$. Pick two vectors pairing to one, split off their plane orthogonally and iterate. The same procedure on the nonsingular $`I_{2k}+J_{2k}`$ gives a basis change making the two forms identical. Restrict further to this subspace through any point of the current affine space, using the corresponding basis. By (2) **every** degree-$`k`$ coefficient there is one. In particular before completion there cannot be a circuit with only affine gates remaining. All substitutions and output uses of the surviving gates are permitted with no extra ANDs. We end with a circuit of at most $`g-(m-k)`$ ANDs for $`e_k`$ on $`2k`$ variables plus an arbitrary term of degree below $k$.

## Endpoint on twice the degree

For completeness, the following is the one-block argument in the supervisor's calculation, crediting CONTEXT for the translated-product estimate. If $p$ is the output of a circuit with $q$ ANDs and $u$ is any fixed direction then

```math
 \deg_x\big(p(x)p(x+u)\big)\le q+1.
 \qquad (3)
```

Induct on $q$. For affine $p$ the product is zero or $p$ on the cube. Remove any affine first AND as before. Otherwise let its affine inputs be $`a,b`$, with independent linear parts. At least one of $`a,b,a+b`$ has linear part annihilating $u$. On **both** level sets of that form the AND is affine. In the sum case the product is $a$ or zero. Translation by $u$ stays inside each level set, so on each the product in (3) has degree at most $q$ by induction on the single restricted circuit. In affine coordinates adapted to the level sets, recombining the two restrictions raises degree by at most one. Invertible affine changes preserve squarefree degree, since neither direction can increase it.

Write $`\Delta_i p=p(x)+p(x+e_i^{\rm unit})`$ for the difference in one coordinate. Since $`p^2=p`$ and (3) also applies at $`u=0`$, we have $`\deg(p\Delta_i p)\le q+1`$. At the endpoint $`p=e_k+E'`$ on $`2k`$ bits with $`\deg E'\lt k`$, look at the coefficient on all names except $i$. At this degree $`2k-1`$ only the original top layers can contribute, with no repetition. Each $k$-set omitting $i$ contributes once through its complement containing $i$ before differentiation. The number is $`\binom{2k-1}{k}`$, odd since $`(1+z)^{2k-1}=1+z+\cdots+z^{2k-1}`$ over the binary field. This uses that $`2k`$ is a power of two. Thus $`q\ge2k-2`$ and

```math
 g\ge (m-k)+(2k-2)=m+k-2 .
```

For example at $`k=6`$ the substitution formula holds but $`\binom{11}{6}=462`$ is even. The endpoint argument then loses its coefficient.

## Carry price and the first gap

On a word of weight $w$, the value $`[z^k](1+z)^w`$ is the weight bit of place $k$, by factoring according to the binary digits of $w$. At any weight, replace a triple of bits by their XOR and their majority as a carry to the next weight. The majority $`x+(x+y)(x+z)`$ uses one AND. With two remaining bits use their XOR and their AND. Thus a list of length $t$ leaves one low bit and a list of $`\lfloor t/2\rfloor`$ higher bits at a cost of $`\lfloor t/2\rfloor`$. After $s$ rounds take the parity of the current list. This gives the right side of (1), also producing all lower weight bits. The upper price is already [Boyar and Peralta, Corollary 3 and Theorem 8](https://doi.org/10.1016/j.tcs.2008.01.030).

With $`a=n-2k\ge0`$ the exact gap **between these bounds** is

```math
 \sum_{j=1}^s\left\lfloor n/2^j\right\rfloor-(m+k-2)
   =\sum_{j=2}^s\left\lfloor a/2^j\right\rfloor.
 \qquad (4)
```

Indeed the sum at $`n=2k`$ is $`2k-2`$, and the first term of the increment is already paid in $m$. For $`k\ge4`$ the first gap is one at $`n=2k+4`$, giving $`2k`$ versus $`2k+1`$. At $`k=2`$ the sum in (4) is empty.

## What was checked

[Pullback.lean](Pullback.lean) proves `WeightBit.pullback`, the determinant equality with the injection sum for every finite binary matrix with an even number of chosen columns. It expands the Gram determinant as a multilinear map, using transpose cancellation for additivity and evaluation on unit vectors. The conversion between Boolean coefficients and injections, the restrictions, the translated-product lemma and the gate counts are hand arguments. This is a synthesis result distinct from the selector review.

[check.py](check.py) uses the last pivot and both translates for all $`1,023+2,047`$ hyperplanes at $`n=10,11`$ with a seeded asymmetric perturbation per arity. All 1,117,536 quartic coefficients agree. It also checks 596 rectangular maps including singular cases, two parity failures and 704 comparisons of the prices. The finite tests and the proof cover different scopes.
