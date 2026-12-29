# Polynomial mass requires almost linear rank even with count errors of two

**PROOF · mass · candidate.** On the original switched count chain, polynomial absolute real mass requires joint affine rank $`\Omega(n/\log n)`$. A term may use any single forbidden pattern, in **any** link. This includes every switch failure of count difference two. The earlier [general bound](../bit-extensions/affine.md) had $`\sqrt n`$ in place of $n$. The [odd-discrepancy bound](../bit-affine-budget/odd.md) has a different hypothesis.

Use the [reviewed chain](https://github.com/amcnamara/research-complexity/blob/5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen/review.md) at `5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb`. For $`n\ge2^{24}`$ set

```math
M=2^{\lceil\log_2(8n)\rceil},\qquad
D=\lfloor n/(64\cdot4097)\rfloor,\qquad q=\lfloor D/8\rfloor .
```

Every raw activity and wire is the XOR of two private lifted bits. Each original clause forbids one complete lifted preimage of a failed switch count or a failed final comparison. Take a finite weighted sum equal to one on every lifted input. Each term fixes one such violation and any further ordinary literals in either polarity, and may test any conjunction of affine bits over $`\mathbb F_2`$. The span $U$ of **all** their linear parts has rank $r$. After consistent evaluation, any charged proof with these readings on original terms gives such a sum, since wrong gate rows disappear. Let $A$ be the absolute coefficient sum on original terms. We prove

```math
A\ \ge\ \tfrac14\,2^{\lfloor q/(2r+1)\rfloor} . \qquad (1)
```

The proof gives a local criterion for a shared space and a stronger moment estimate of independent use.

## One law for linear-size observations

Use the [slice calculation](https://github.com/amcnamara/research-complexity/blob/225ec90248080657951072f4737a76a0d2d15358/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost/slice.md) at `225ec90248080657951072f4737a76a0d2d15358` and the [transfer law](https://github.com/amcnamara/research-complexity/blob/53d980c6d62e991edf32a5d1515cb1360507409f/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-sparse-cost/transfer.md) at `53d980c6d62e991edf32a5d1515cb1360507409f`. The unchanged physical law $`\mu`$ on raw assignments has these ingredients.

* Independent signed layers of $2n$ activities with population $`c_i=n+2^{-i}`$ for $`1\le i\le n`$. On $m$ bits with parameter $z$, the moment of a squarefree monomial of degree $s$ is $`(z)_{\underline s}/(m)_{\underline s}`$, using falling factorials. This is the uniform slice at integer populations. The Gram form on degree through $`\min(z,m-z)`$ is positive semidefinite, by the harmonic decomposition in the slice calculation.
* Link $i$ sends $n$ ones and the previous activities, starting with $`n+1`$ extra ones in link one, through 512 successive fixed Beneš networks. It compares the final word to two copies of every new activity. The terminal link sends the last activities and compares to $n$ ones. Pad by zeros to length $M$. The permutation in each copy is independent uniform, with a fixed route for each permutation. Every switch is correct.
* For each link multiply the weight by the sum through degree $D$ of the harmonic kernels $`K_j`$ in (3) of the slice calculation, on its final and target words, with parameter $`z_i=2n+2^{1-i}`$ in a main link and $n$ in the terminal link. Each unobserved link averages to one given any endpoints by the permutation mean of the positive levels. Thus $`\mu(1)=1`$.

Assign each activity test to its incoming link as a target factor. All internal and final wire tests belong to their own link. For a product $F$ of raw signs $`1-2x`$ or literals at distinct sites, allow **up to $q$ sites in each link separately**. We claim

```math
|\mu(F)|\le4,\qquad
|\mu(F)|\le4\cdot2^{-90D}
\quad\text{if the literals include a complete violation}. \qquad (2)
```

For a switch violation the second value is exactly zero, regardless of all other factors. For comparisons we need a uniform bound even in the presence of many signs. The earlier review gives a bound growing exponentially with their number. We change how the same law is analyzed.

### Cut after the first permutation

Keep the first permutation in link one as an independent random variable. Its output $Z$ is uniform of weight $`z_1=2n+1`$. Put all observations of this copy, including its last row, in a separate factor $f$ of absolute value at most one. The remaining 511 copies in this link start from $Z$. Given that first permutation and the activities, their observed expectation including the kernel sum depends on the permutation only through $Z$. A comparison failure in link one stays inside this remaining part.

This gives an interior interpolation problem for the left word. In a squared norm we may vary the population of $Z$ on $M$ positions. Varying the original fictitious layer of $`n+1`$ bits above count $`n+1`$ would not yield actual slices. The factor $f$ stays outside this interpolation, even when highly correlated with $Z$.

### Integer nodes on both sides

Use $`G_D`$ for the expectation over one link's remaining permutations with the observations and kernel sum, as in (6) of the slice calculation summed over levels. At matched endpoint weight $`D\le z\le M/3`$ and at most $`k\le q`$ observed positions,

```math
|G_D|\le1+\eta,\qquad
|G_D|\le\eta\ \text{on a forced comparison mismatch},\qquad
\eta=2^{-90D}. \qquad (3)
```

Here is the adjustment for the extra integer nodes and the missing permutation. At level $`j\gt D`$ through $z$, set $`R=M/j\ge3`$. As in the cited slice argument, multiplication by an observed product in one copy has degree at most its number of observations for each permutation. The total bandwidth is at most $k$. Thus every intermediate level $l$ is between $`j-k`$ and $`j+k`$, clipped at $z$. For $`l\le M/3`$ its dimension $`\binom Ml-\binom M{l-1}`$ is at least $`\binom Ml/2`$. By the orbit bound (5) and masked average (7) there, one copy contracts the squared norm by a factor at most

```math
2\binom Mk\big/\binom M{j-k}
\le 2(4/(3R))^{j-2k}
\le R^{-3j/8}.
```

Indeed $`4/(3R)\le R^{-2/3}`$, $`j-2k\ge3j/4`$ and $`2\le R^{j/8}`$. Evaluating on one endpoint and bounding the kernel norm on the other costs at most $`\binom M{j+k}\le R^{9j/4}`$. At least 511 copies give a level bound $`R^{9j/4-511\cdot3j/16}\le2^{-90j}`$. The tail is at most $`\eta`$. The full kernel gives a conditional expectation of absolute value at most one and zero on a forced comparison failure, proving (3).

### Reflect the clearing factor

For each main link take the independent incident layer forms with parameters $`z-n,z/2`$. In the first link take $Z$ with parameter $z$ and the activities with parameter $`z/2`$. Define

```math
B(z)=(z)_{\underline D}(M-z)_{\underline D},
\quad P(z)=E_z^{\rm incident}\big[(B(z)G_D(z))^2\big],
\quad Q(z)=P(z)B(2z_i-z)^2 . \qquad (4)
```

The cleared kernel has coefficient degree at most $2D$ and degree at most $`D+k`$ in each layer separately. This is (4) of the transfer calculation, with the first left layer now on $M$ variables, still with parameter affine in $z$. Multilinearize after squaring. Thus $`\deg P\le4D+4(D+k)\le10D`$ and $`\deg Q\le14D`$. At every node used below, every linear factor of $B$ is positive at both $z$ and $`2z_i-z`$. A factor with value $a$ at the center contributes $`(a+h)(a-h)\le a^2`$ to their product. In particular

```math
0\le B(z)B(2z_i-z)\le B(z_i)^2.
```

This reflection eliminates a large denominator ratio on the upper half of the grid. By (3), $`|Q(z)|\le B(z_i)^4(1+\eta)^2`$ on the grid and $`B(z_i)^4\eta^2`$ suffices for a mismatch.

### A symmetric grid with bounded weights

Write $`z=2n+2x`$, so the desired point is $`u=2^{-i}`$. Take $`H=8D`$, $`p=32`$ and the $`2H+1`$ nodes

```math
0,\quad \pm p(2j-1)\quad(1\le j\le H).
```

The populations $z$ are even and within $`1024D`$ of $2n$. In particular $`3n/2\le z\le 5n/2\lt M/3`$. Both incident populations are integral and feasible with matched weights. The reflected arguments also have positive factors, since they are within $`1024D+2`$ of $2n$.

Put $`a_j=2j-1`$. The central Lagrange weight $`\ell_0=\prod_j(1-u^2/(p a_j)^2)`$ is in $`(0,1]`$. At each signed nonzero node, division by this central weight gives

```math
\frac{|\ell_{\pm j}|}{\ell_0}
=\frac{u}{2|u\mp p a_j|}
  \prod_{k\ne j}\frac{a_k^2}{|a_k^2-a_j^2|}.
```

Pairing the differences and sums of odd integers yields

```math
\prod_{k\ne j}\frac{a_k^2}{|a_k^2-a_j^2|}
=\frac{4}{a_j}\left(\frac{\binom{2H}{H}}{4^H}\right)^2
  \frac{(H!)^2}{(H-j)!(H+j-1)!}
\le \frac4{a_j}. \qquad (5)
```

Indeed $`|a_k^2-a_j^2|=4|k-j|(k+j-1)`$. The final factorial ratio is $H$ at $`j=1`$ and then decreases. The squared central binomial ratio is at most $`1/(H+1)`$ by induction, multiplying at step $`h\to h+1`$ by $`((2h+1)/(2h+2))^2`$. Using $`|u\mp p a_j|\ge p a_j/2`$ and $`\sum_{j\ge1}a_j^{-2}\le2`$ gives

```math
\sum |\ell_j|\le1+16u/p\le e^{u/2}.
```

Interpolate $Q$ and divide by $`B(z_i)^4`$. The square root of the physical squared norm of $`G_D`$ is at most $`e^{u/4}(1+\eta)`$, with $`e^{u/4}\eta`$ for a forced comparison mismatch. The product of the exponential factors across all links is at most $`e^{1/4}`$.

### Composition

The terminal calculation (7) and the atom comparison in the pinned transfer proof apply unchanged. The squared norm changes by at most $`8n2^{-n+66D}\le2^{-500D}`$ from the genuine $n$-slice. Hence the terminal norm is at most $`1+2\eta`$, or $`2\eta`$ on a forced mismatch.

Group main and terminal links of odd index together and those of even index together. Include $f$ in the even group. The independent variables are now the first permutation and all signed activity layers. Within either group all factors use disjoint variables. In the odd group the first link uses the first permutation through $Z$, so its squared expectation is exactly the uniform first left slice used in (4). The two group products have degree at most $`D+q\le n-1`$ in each activity layer. They have no restriction in the genuine permutation variable. Tensor positivity therefore permits Cauchy between the groups, and both norms factor. The product is bounded by $`e^{1/4}(1+2\eta)^{n+1}\lt2`$, with an additional factor at most $`2\eta`$ if any comparison is forced wrong. This proves (2) with slack. No comparison across a fictitious overfull layer or positivity on arbitrary degrees was used.

## Local criterion for arbitrary affine readings

For a lifted character index $v$ let $s(v)$ count the raw sites touched by at least one of its two coordinates, and $`s_i(v)`$ the corresponding number assigned to link $i$. Fix an integer $`0\le t\le q`$. Form the subspace

```math
V=\mathop{\mathrm{span}}\nolimits\{v\in U:s(v)\le 2t\}.
```

It suffices for $`A\ge2^t/4`$ that

```math
\max_{v\in V,\,i}s_i(v)\le q-t . \qquad (6)
```

In particular $V$ can have directions spread across many links. A high-weight basis of $U$ alone provides no protection against short combinations.

Lift $`\mu`$ by independently uniform pairs conditional on each raw bit. Keep the moment at $`\chi_w`$ of this lift when $`\min_{v\in V}s(w+v)\le t`$, setting all others to zero. This defines one real functional $`\nu`$ by the Walsh basis. It is normalized. Any retained moment vanishes if a pair is touched just once. Otherwise it is a raw sign product with at most $q$ sites in each link by (6), hence has absolute value at most four by (2).

Consider a lifted ordinary cube $C$ containing a complete forbidden pattern. Write $b$ for the number of touched sites, and fix any $`u\in U`$.

1. If $`b\le t`$ and $`u\in V`$, every frequency of $`C\chi_u`$ is retained. Conditional averaging over each lifted pair gives zero or a scalar of modulus at most one times a raw sign or literal. A complete pair fixes its raw value, preserving the forbidden pattern. The product touches at most $q$ sites per link by (6), so (2) gives $`|\nu(C\chi_u)|\le4\eta`$.
2. If $`b\le t`$ and $`u\notin V`$, every such frequency is discarded. Otherwise for some $`v\in V`$ we have $`s(u+v)\le2t`$, forcing $`u+v\in V`$.
3. If $`b\gt t`$, the absolute Fourier weight of $`C\chi_u`$ on masks made of full pairs is at most $`2^{-b}`$. In the uniform Fourier support of the cube, each touched pair imposes one independent parity condition after translation by $u$. All other indices have value zero. Thus $`|\nu(C\chi_u)|\le4\cdot2^{-b}`$.

The conjunction of any affine tests expands into characters in $U$ with absolute coefficient sum at most one. The estimates give price at most $`4\cdot2^{-t}`$ for every term. Apply $`\nu`$ to the identity. Finally, a basis drawn from the indicated short vectors has at most $r$ members and covers at most $`2tr`$ sites. Taking $`t=\lfloor q/(2r+1)\rfloor`$ proves (1). In particular adding a second adjacent violation of opposite sign cannot rescue a term from this bound. The proof tests the complete forbidden pattern, even when the net count error of the two switches vanishes.
