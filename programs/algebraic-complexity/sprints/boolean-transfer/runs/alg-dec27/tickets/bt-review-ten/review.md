# Homogeneous layers of Boolean circuits with shared AND gates

**Confirmed for (1)–(3).** The two finite bounds in the assignment hold without any assumption on the higher layers. The sharper sum holds if those layers vanish, including cancellation across distinct products.

I checked [the statement and argument](https://github.com/amcnamara/research-complexity/blob/da7a3ee3fedc35dc327f750c27d99968164e7f29/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-exterior/exterior.md), [the finite checks](https://github.com/amcnamara/research-complexity/blob/da7a3ee3fedc35dc327f750c27d99968164e7f29/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-exterior/exterior.py) and [the three Lean checks](https://github.com/amcnamara/research-complexity/blob/da7a3ee3fedc35dc327f750c27d99968164e7f29/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-exterior/Loss.lean) at `da7a3ee3fedc35dc327f750c27d99968164e7f29`. The [review record](../../results/bt-review-ten.json) gives the frozen test, prior exposure and source hashes. This verdict concerns the finite estimates only. Priority and further claims are outside scope.

Let $`N\ge1`$ and take a single Boolean output on the whole cube with $g$ binary AND gates, free XOR, constants and arbitrary reuse. Let $P$ be the canonical multilinear polynomial over $`\mathbb F_2`$. For $`0\le h\le g`$ set $`d=g+1-h`$ and use the integer parameters

```math
 B=[t^h](1+2t)(1+3t)^g,\qquad L=3g+3,\qquad D=2h+1 .\qquad (1)
```

For its degree $d$ layer $`P_d`$, write $C$ for formal division-free circuit size over the same field with binary additions and multiplications, free inputs, constants and reuse. Write $`R_k`$ for the dimension of the span of its order $k$ mixed formal partial derivatives, including order zero. I obtain

```math
 C(P_d)\le100(N+L)L^3D^2B,\qquad
 R_k\le\binom dk B\quad(0\le k\le d),\qquad
 \sum_{k=0}^d R_k\le 2^d B .\qquad (2)
```

Under $`P_i=0`$ for all $`i\gt d`$, I obtain

```math
 \sum_{k=0}^d R_k\le 2^d\sum_{q=0}^h\binom gq 2^{h-q} .\qquad (3)
```

## Eliminate a shared value once

My first test used both ports of later ANDs to reuse the same affine expression in earlier outputs. Formal multiplication before Boolean reduction can give the wrong lower layers. For instance $`(x_1+x_3)(x_2+x_3)`$ contributes $`x_3`$ to the linear layer on the cube, even though its formal product is homogeneous of degree two.

After collecting free XORs, each port of an AND is affine in the original inputs and earlier named AND outputs. The final output is one affine form, including its constant. Work backwards with sums of **Boolean products of named affine forms**. Repeated forms may have different names.

Suppose the next AND output to eliminate is $`y=UV`$, with ports $`U,V`$ here denoting affine forms. If absent from a product, just skip this gate. Otherwise take one occurrence $`y+a`$ as pivot and denote the product of the remaining forms by $`Q(y)`$, suppressing earlier variables. Pointwise on the cube,

```math
 (UV+a)Q(UV)=aQ(1+a)+UVQ(1+a).
```

Indeed the pivot can contribute only when $`UV=1+a`$. Substituting $`1+a`$ for $y$ in every remaining factor keeps each affine. This removes all its uses at the same time. The first term preserves the number of named factors and the second increases it by one. The [pivot check](Differences.lean) allows an arbitrary list of other occurrences.

Count both a skip and the first term of a split as one missed increase. After $q$ such choices the final product has $`r=g+1-q`$ factors. Its choice of missed gates determines its path, so at most $`\binom gq`$ products occur for this $q$. Use a fixed pivot rule. Products with $`r\lt d`$ affect neither degree $d$ nor any higher layer. Keeping dependent factors, constants and even zero products is safe for all the counts.

For comparison, in the pinned proof each input has a unique assignment to the named gate outputs by topological order. In (10) each missed factor forces its placeholder to zero. A term using $u$ gates counts the parity of lifts solving $`2u+1`$ affine equations in the inputs and $u$ remaining placeholders. A nonzero placeholder kernel makes every nonempty fiber even. With full column rank, eliminating $u$ pivots leaves at most $`u+1`$ input equations and each allowed input lifts uniquely. This proves the bound on product length there. The pivot argument above avoids the rank test entirely.

## An independent derivative calculation

Let $`[F]_b`$ mean degree $b$ of the canonical representative of a cube function $F$. Define $`\Delta_i F(x)=F(x+e_i)+F(x)`$. On a squarefree monomial the difference deletes $`x_i`$ when present and vanishes otherwise. Thus for a set $I$ of $k$ coordinates,

```math
 \partial_I P_d=[\Delta_I P]_{d-k}.
```

Repeated partials in one coordinate vanish. Order zero uses the empty set. A higher layer cannot contribute here because a nonzero difference on a monomial removes exactly $k$ letters.

For one product of $r$ affine factors, translation by a coordinate changes each factor by a constant. Expand the translated product. The term retaining all the factors cancels in the difference. After $k$ differences only subproducts of at most $`r-k`$ factors remain in the span. Projection to degree $`d-k`$ kills every product with fewer than $`d-k`$ factors. This is the argument checked in [Differences.lean](Differences.lean) for transformations with constant increments and a linear projection killing the shorter products.

Write $`s=r-d`$. There are at most

```math
 \sum_{a=d-k}^{r-k}\binom ra
 \le \binom rs 2^s \binom dk
```

eligible subproducts. To see the inequality, select $`d-k`$ names from the surviving set. Hide all other survivors among $s$ names, padding the hidden set with unused names. There is room since $`d-k+s\le r`$. For every hidden set there are $`\binom d{d-k}`$ visible choices and $`2^s`$ hidden subsets. [Band.lean](Band.lean) checks this cover and cardinality. No independence among subproducts is needed.

Now $`s=h-q`$. The total factor multiplying $`\binom dk`$ is bounded by

```math
 \sum_{q=0}^h\binom gq\binom{g+1-q}{h-q}2^{h-q}
 =[t^h](1+2t)\big((1+2t)+t\big)^g=B.
```

This gives the rank bounds in (2) by subadditivity and summing over $k$. It also checks the pinned argument independently of differentiating a matrix over a rational function field. In that argument a simple exterior vector has order $k$ matrix rank at most $`\binom dk`$ by expansion of a determinant in two column groups, including zero for repeated columns. One parameter derivative can at most double matrix rank by differentiating a rank factorization. Apply this to the unsquared polynomial matrix before specializing. Even if the factorization has poles, the resulting polynomial minors vanish identically above the bound and stay zero at specialization.

## Why the hypothesis in (3) suffices

Let $F$ sum just the retained products. Under the hypothesis, $`\deg F\le d`$ and $`[F]_d=P_d`$ since only products of degree less than $d$ were discarded. For each $k$, choose a basis among the actual derivatives of $`P_d`$ and lift its elements by taking the same differences of $F$. The leading parts are the chosen derivatives. In a putative dependence, the smallest order present gives the highest degree present, so independence at that order precludes cancellation. This proves joint independence of the lifts.

For any one product all differences of all orders lie in the span of its $`2^r`$ subproducts. The combined dimension is at most $`\sum_{q=0}^h\binom gq 2^{g+1-q}`$, exactly the right side of (3). Equivalently the pinned proof uses the cosets of each retained affine flat. The degree hypothesis is used on the sum $F$. Individual products can have higher nonzero layers.

## Formal circuit and binary gate count

Fix a retained product. Its factors are affine with known coefficients in the original $N$ variables. Building the list and choosing the pivots only use the supplied constants. A division-free circuit can wire those constants directly. No choice depends on an input value.

On a squarefree support $S$, multiplication by $`c+\sum_j a_j x_j`$ either adds a new letter or keeps $S$ with multiplier $`c+\sum_{j\in S}a_j`$. Exactly $s$ steps must keep the support to reach degree $d$ from the empty product. For a fixed choice of these steps, use the following coefficient calculation from the pinned proof.

* Start with no rows and scalar $`p=1`$. At each growth step append the row of linear coefficients. In the exterior product this rejects duplicates. For any support the coefficient of the product of rows is its column minor, because signs disappear in characteristic two.
* For each support-preserving step $i$ use a fresh parameter $`z_i`$. Multiply $p$ by $`1+cz_i`$ and column $j$ of the rows present so far by $`1+a_j z_i`$. For a minor on $S$ the linear coefficient in $`z_i`$ implements exactly the multiplier for that step. Later operations are linear in the current exterior vector and use fresh parameters.
* For each subset of these $s$ positions, set its parameters to $z$ and all others to zero. Add the results and extract degree $s$. A monomial supported on $b$ parameter positions appears $`2^{s-b}`$ times, so only full support survives. Total degree $s$ then requires every exponent to be one. This includes $`s=0`$.

For each specialization the final row matrix $W$ has size $`d\times N`$. In the ordinary polynomial ring compute

```math
 p^2 \det(W\,\mathrm{diag}(x)\,W^{\mathsf T})
   =\sum_{|S|=d}(p\det W_S)^2\prod_{j\in S} x_j .
```

Cauchy–Binet gives the identity, also when the matrix is singular. Squaring doubles the parameter exponents and leaves the binary coefficients unchanged. Each input variable on the right still has exponent at most one. Thus use degree $`2s`$ after the specialization sum. The calculation needs no Boolean reductions on the formal circuit output. The projected proof of (2) uses only this determinant with no extra placeholder columns.

Here is my gate count for this construction, with the specialization chosen in advance.

1. Over the parameter ring, the column and scalar updates use at most $`r(dN+2)`$ gates. Weight rows by the variables using $`dN`$ products and compute all dot products with at most $`2d^2N`$ gates. Allow three more gates for squaring the scalar, multiplying and accumulating the result. These costs sum to at most $`8(N+L)L^2`$.
2. For a matrix $M$ of order $j$ write its first entry as $a$, its off-diagonal row and column as $v$ and $w$, and its trailing block as $T$. Compute the coefficients through degree $j$ of $`\det(I+tM)`$ by multiplying the coefficients for $T$ by those of

```math
 1+ta+t^2\sum_{i=0}^{j-2} t^i vT^i w.
```

The identity follows by block elimination using the geometric series for $`(I+tT)^{-1}`$ in characteristic two. The circuit computes successive vectors $`T^i w`$, takes dot products with $v$ and convolves the coefficients. At most $j$ vector steps cost at most $`2j^2`$ gates each including the dot product. This costs at most $`2j^3+2(j+1)^2\le10j^3`$ gates at this order, with the empty determinant equal to one. The coefficient of degree $j$ gives the determinant. Summing over the trailing orders costs at most $`10L^4`$.

3. For the outer parameter $z$, truncate through $`2s`$, with $`2s+1\le D`$ coefficients. A binary sum costs at most $D$ gates, and a product costs at most $`2D^2`$ by convolution. Truncation commutes with these operations. The per-specialization budget is at most

```math
 2D^2\big(8(N+L)L^2+10L^4\big)\le 100(N+L)L^3D^2 .
```

Each product uses $`\binom rs`$ choices of steps and $`2^s`$ subsets per choice. Summing over the retained products gives the same upper bound $B$ as in the derivative calculation. The resulting formal circuit establishes (2). The case $`g=0`$ has one affine factor and no losses. When $`d\gt N`$ the entire layer is zero.

## Adverse tests and coverage

[checks.py](checks.py) recursively recovered the cube coefficients from the two restrictions at each input. It independently eliminated pivots, checked the full product sum, and used binary row reduction on explicit derivative coefficient matrices. Both ports of the second gate in the exhaustive family use the first output, with all 256 pairs of affine offsets on three inputs. Other cases include constants, repeated factors, dependent products and dense fan-out.

* All 4,622 order tests across 1,358 layers of 385 DAGs passed, including 204 cases at $`h=1`$ with both $`P_g`$ and $`P_{g+1}`$ nonzero. In 594 cases the sharper sum applied. Of these, 42 had a surviving requested layer and a higher layer that cancelled across products.
* A directed cancellation test with two identical products uses $`y_1=y_2=x_1x_2`$ and output $`(y_1+y_2+x_4)x_3`$. The cubic terms cancel and the quadratic layer remains. The test also measures the joint rank of the differences of the retained sum.
* For 822 layers the check evaluated the counted circuit as a formal polynomial, keeping multiplicities of input letters through all intermediate products. It computed 9,170 determinants by the coefficient recurrence and compared every retained branch to the exact layer. The largest counted circuit in this test used 273,144 binary gates.
* The pinned Python replay passed its 98,580 direct schedules, 7,532 projected schedules, 19,226 determinant calculations and 1,275 price identities. The pinned Lean checks cover the linear coefficient, support sieve and exponent condition. The added Lean checks cover the pivot, span under differences, projection with the stated vanishing hypothesis and finite cover. All printed dependencies are among `propext`, `Classical.choice` and `Quot.sound`.
* The cube identification, assembly of the branch count, lifting of the derivative bases and general circuit construction with its cost are hand proofs. The experiments check finite instances. The result controls the selected homogeneous layer at the stated distance from the degree bound. It gives no general small cost for all layers at once.

Replay from the repository root with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling checkout.

```sh
set -eo pipefail
base=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets
rev=da7a3ee3fedc35dc327f750c27d99968164e7f29
export LEAN_PATH="$(find "$PWD/../math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
git show "$rev:$base/bt-exterior/exterior.py" | python3 -B -
git show "$rev:$base/bt-exterior/Loss.lean" | (cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin)
python3 -B "$base/bt-review-ten/checks.py"
for file in Band.lean Differences.lean; do
  (cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin) < "$base/bt-review-ten/$file"
done
```
