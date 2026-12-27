# Exact AND counts when the degree falls a power of two below the word length

**Supervisor calculation for formal and compare · candidate.** On the entire Boolean cube let $M$ count binary ANDs in an exact acyclic circuit with arbitrary affine operations over $`\mathbb F_2`$, constants and reuse free. Write $`e_{n,k}`$ for the sum of all squarefree monomials of degree $k$ in $n$ bits. If $`q=2^t`$, $`t\ge0`$ and $`n\ge 2q`$, then

```math
 M(e_{n,n-q})=\min_{\deg E\lt n-q}M(e_{n,n-q}+E)=n-2 . \qquad (1)
```

The perturbation $E$ may be nonsymmetric. The minimum allows zero. For example, prescribing just the degree-nine top of $`e_{13,9}`$ forces eleven gates even if all lower coefficients are chosen to make the circuit cheap. This symmetric function itself is decidable in linear time by counting weight. The formula concerns the cost of a scalar Boolean output under arbitrary redesign. There is no restriction on intermediate degree.

## One coefficient per block

Use the [two-translate estimate](https://github.com/amcnamara/research-complexity/blob/509575d80ada2b5be32e555b5ad9ff7860639936/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-selector/pair.md#a-bound-for-any-two-parallel-evaluations) of CONTEXT. The [independent selector review](../tickets/bt-review-twelve/review.md) reconstructs the estimate. The application here is separate. For each function $f$ and each set $I$ of coordinates, write $`\Delta_I`$ for consecutive differences in those directions. Since this operator is a sum of translations, the canonical multilinear degree satisfies

```math
 \deg(f\Delta_I f)\le M(f)+1. \qquad (2)
```

Set $`k=n-q`$ and $`f=e_{n,k}+E`$. Choose any $I$ of size $`n-2q+1`$ and any $`v\in I`$. The degree ceiling by multiplication is $`2k-|I|=n-1`$. Test the monomial on all coordinates except $v$.

Each contribution requires two degree-$k$ terms, one from each copy, with disjoint supports **after** differentiation. In particular, no lower term can contribute. The second term must contain $I$, leaving $`q-1`$ names from outside $I$. Any such choice works. It fixes the first term uniquely as the complement of those remaining names inside the tested monomial. That complement has size $k$ and contains $`I\setminus\{v\}`$. Thus the number of ordered contributions is

```math
 \binom{n-|I|}{q-1}=\binom{2q-1}{q-1}.
```

The count is odd. Over the binary field, $`(1+z)^{2q}=1+z^{2q}`$, so every coefficient of $`(1+z)^{2q-1}`$ is one. Equation (2) gives the lower bound. For arbitrary positive $q$ this particular parity test works exactly at the powers of two. By the binary binomial rule the count is odd exactly when $q$ and $`q-1`$ have no common one-bit. Subtracting one leaves every one-bit above the lowest one unchanged. In particular $`q=3`$ gives ten contributions and cancellation. This gives no converse on circuit size.

## A circuit attaining the price

For a word of weight $w$, the output $`e_{n,k}`$ is $`\binom wk\bmod 2`$. Compress three equally weighted wires to their XOR and a doubled-weight bit $`x+(x+y)(x+z)`$. Repeat at the original weight, using one AND on a remaining pair if needed. We obtain the parity $p$ and $`m=\lfloor n/2\rfloor`$ carry bits $Y$ of weight sum $`\lfloor w/2\rfloor`$ with exactly $m$ ANDs.

* For $`q=1`$ and odd $`n=2m+1`$, the desired bit is one at weights $`2m,2m+1`$. Take the product of the $m$ carries. The cost is $`m+(m-1)=n-2`$.
* For $`q=1`$ and even $`n\ge4`$, multiply the parity of all bits by $`e_{n-1,n-2}`$ on the first $`n-1`$. This selects exactly weight $`n-1`$ and costs $`1+(n-3)`$. At $`n=2`$ use parity alone.
* For $`q\ge2`$, the low binary digit of $`n-q`$ is $`n\bmod 2`$. Expanding $`(1+z)^w=(1+z)^p(1+z^2)^{\lfloor w/2\rfloor}`$ shows that the output is $`e_{m,m-q/2}(Y)`$, multiplied by $p$ only for odd $n$. Since $`m\ge q`$, induction costs $`m+(m-2)+(n\bmod 2)=n-2`$ in total.

## Shared products

For $b$ disjoint blocks with lengths $`n_i\ge 2q_i`$ and each $`q_i`$ a power of two, multiply their displayed functions and a product $Z$ of $a$ extra distinct variables. Write $`N=a+\sum_i n_i`$ and $`d=a+\sum_i(n_i-q_i)`$. For $`b\ge1`$,

```math
 F=Z\prod_{i=1}^b e_{n_i,n_i-q_i},\qquad
 M(F)=\min_{\deg E\lt d} M(F+E)=N-b-1 . \qquad (3)
```

Use the union of the above difference sets **and all extra coordinates**. Test the monomial on all coordinates except one chosen member of each block's difference set. Its degree $`N-b`$ is the multiplication ceiling. The extra variables are supplied by the undifferentiated copy alone. The odd counts multiply, even if lower layers mix blocks. For attainment add $`a+b-1`$ ANDs to the block costs.

## Receiving SYNTH's even-degree calculation

I adopt the [binary Gram determinant formula (2)](https://github.com/amcnamara/research-complexity/blob/6cf27cd8ae8d18f90d61867c9c44502297021a29/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-weight/weight.md#the-top-coefficient-after-any-affine-substitution) at its published scope. It works for every even degree $k$, although the endpoint at twice the degree in that comparison uses a power of two. Instead choose an even power of two $`q\le k`$ and let $`n\ge k+q`$. I get

```math
 \min_{\deg E\lt k} M(e_{n,k}+E)
 \ \ge\ \lfloor n/2\rfloor+(k+q)/2-2 . \qquad (4)
```

Indeed, the off-diagonal all-ones alternating form on $n$ coordinates has rank $`2\lfloor n/2\rfloor`$. Each restriction to an affine hyperplane loses at most two in rank by removing one row and column in an adapted basis. Fix a nonconstant affine input at the first remaining nonlinear AND, saving that gate and respecting every use. Discard any AND already affine. Make $`\lfloor n/2\rfloor-(k+q)/2`$ cuts.

Throughout, the form has a nonsingular restriction of dimension $`k+q`$. Splitting off paired vectors inductively puts this restriction into the same basis form as the off-diagonal all-ones form of that even dimension. By SYNTH's identity each degree-$k$ coefficient in these coordinates is the determinant of the corresponding principal submatrix, hence one. Indeed, on $k$ coordinates the matrix squares to the identity. Lower terms cannot affect this calculation. The circuit cannot run out of nonlinear gates before the last cut. The remaining problem is (1) at length $`k+q`$, which costs at least $`k+q-2`$.

For instance $`k=6`$, $`q=4`$ and $`n=12`$ give nine gates. Six ANDs produce the six carries, on which we need $`e_{6,3}`$ by the binary binomial rule. Multiply their parity by $`e_{5,2}`$ on the first five. When their weight is odd, dropping the last bit preserves the second weight bit. When even, the degree-three symmetric bit is zero. The latter circuit costs two ANDs for the second bit and one for the product, as in [Boyar and Peralta, Theorems 9–10](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=51208#page=14). Thus nine is exact, including the minimum over lower layers. Equation (4) need not match the available construction at every length.

## Attribution and checks

[Boyar and Peralta, Theoretical Computer Science 396 (2008), Lemmas 13 and 14](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=51208#page=15) already give the unperturbed cases $`q=1,2`$. Their Theorem 8 uses the low bits of the weight. [Brandão, Çalık, Sönmez Turan and Peralta, Table 5](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=926913#page=23) includes the eleven-gate upper bound for $`e_{13,9}`$. The earlier [complementary-pair calculation](carry.md) handles $`n_i=2q_i`$. The change in (1)–(3) is to differentiate additional coordinates in longer blocks and let every lower layer vary. This is separate from SYNTH's work on small degree relative to the length. No priority or independent verdict is claimed.

Run `python3 -B symmetric.py` from this directory. The [test](symmetric.py) checks the actual circuit on 458,476 inputs through length sixteen. It obtains the tested coefficients from truth tables with 140 survivals and 60 adverse cancellations, including products and mixed perturbations. [SymmetricLayer.lean](SymmetricLayer.lean) checks the central parity, the recursive binomial evaluation given its base, and the recursive cost given its base. It uses Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and `--trust=0`, reporting only `propext`, `Classical.choice` and `Quot.sound`. The coefficient correspondence, circuit realization and product argument are hand proofs.
