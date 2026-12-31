# All linear rank tests at once admit a cheap fractional list

**DIMENSION · author obstruction.** [Paired construction](pair.md) · [Equation criterion](compression.md) · [Earlier directional test](tiles.md)

For all sufficiently large $u$ the original pairing in [pair.md](pair.md), with the extra groups specified here, gives a dense dictionary of at most $`u^3`$ real measurements with the following gap.

* The real query locus up to a constant times $`u^2`$ readings has a common nonzero annihilator of degree $`u^3`$. Some grid query therefore costs $`\Omega(u^2)`$ on this dictionary.
* One fractional list of mass at most $`48(3u-1)`$ passes every linear matrix rank test below, for **every** query at once. This includes tests of unbounded finite size that use all outputs and may depend on both the dictionary and the query.

The result rules out a particular way of producing polynomials even at the $`u^{3/2}`$ threshold. It leaves genuine list selection, comparisons between lists and nonlinear tests available. The gap is on one dictionary and does not bound $`T(u)`$ from below.

## Which rank tests?

Fix $`k\ge1`$ and $`Z\in\mathbb R^{u\times k}`$ with columns $`z_j`$. Write $`H(a,Z)=(az_j^\top)_{j=1}^k`$ and $`D_i\otimes v=(v_j D_i)_{j=1}^k`$. For any real linear map $A$ from $k$ copies of the matrix space to any finite rectangular matrix space, set

```math
 c_i(A)=\max_{v\in\mathbb R^k}\mathrm{rank}\, A(D_i\otimes v).
```

A common list with indicators $`\lambda_i`$ must satisfy

```math
 \mathrm{rank}\, A(H(a,Z))\ \le\ \sum_i \lambda_i c_i(A) . \qquad (1)
```

Indeed the same list gives a sum with one unrestricted coefficient vector per reading. Apply linearity and rank subadditivity. Conversely we ask only for weights in $`[0,1]`$ satisfying (1) for all tests. Their sum is the fractional cost. This is also an obstruction to nonnegative mixtures of these inequalities. In particular if each atom has rank charge at most $b$ and a minor of order greater than $bs$ survives at some query, the minor supplies an annihilator at budget $s$. The gap rules out this inference at any superlinear $s$ on the example. It does not limit all uses of minors.

## A prior moment argument and the form needed here

The rank input is the scaling and fourth-moment argument of [Lakhani and Mukhopadhyay, ECCC TR26-185 revision 1, Section 3.1, Lemma 3.3 and Theorem 3.5](https://eccc.weizmann.ac.il/report/2026/185/revision/1/download/#page=12). They seek a matrix of constant relative rank in a rational matrix space and prove a lower bound on the expected rank for a scaled full-rank minor. Their displayed sign construction in Section 2.2 uses a degree-three random polynomial with up to $`q^4`$ seeds. Here we need a bound on the **average**, a quadratic number of probe labels per block and arbitrary real matrices. We include the deduction to specify constants and remove any reliance on an unaudited preprint. We claim no priority for the moment argument.

For real matrices $`A_1,\ldots,A_l`$ of one shape and signs whose second and fourth joint moments match independent uniform signs, put $`A(x)=\sum_j x_j A_j`$. Then

```math
 \max_{x\in\mathbb R^l}\mathrm{rank}\, A(x)
 \ \le\ 3\,\mathbb E_\epsilon\mathrm{rank}\, A(\epsilon). \qquad (2)
```

To see this, let the maximum be $`r\gt0`$ and restrict to an invertible minor of that size at a maximizing input. Keep the notation $`A_j`$ for the square restrictions. Sample ranks can only decrease. By multiplying all matrices on the left by the same invertible matrix, assume $`\sum \alpha_j A_j=I`$. For a positive definite symmetric matrix $X$ write $`T(X)=\sum A_j X A_j^\top`$. Cauchy–Schwarz gives $`T(X)\succeq X/\|\alpha\|^2`$, so the infimum $c$ of $`\det T(X)/\det X`$ is positive.

Along a minimizing sequence let $`B_j=T(X)^{-1/2} A_j X^{1/2}`$ and $`C=\sum B_j^\top B_j`$. Then $`\sum B_jB_j^\top=I`$ and $C$ is positive definite of trace $r$. For $`X'=X^{1/2} C^{-1}X^{1/2}`$, the matrix $`\sum B_j C^{-1}B_j^\top`$ has trace $r$ and determinant at most one. Hence

```math
 c\le\frac{\det T(X')}{\det X'}\le
 \frac{\det T(X)}{\det X}\det C.
```

Thus $`\det C\to1`$ and $`\mathrm{tr}(C^2)\to r`$ by compactness of the normalized eigenvalue lists and equality in AM–GM.

Take $`S=\sum\epsilon_j B_j`$, $`X_2=\mathrm{tr}(S^\top S)`$ and $`X_4=\mathrm{tr}((S^\top S)^2)`$. We have $`\mathbb E X_2=r`$. The adjacent and outer pairings in the fourth moment give $`\mathrm{tr}(C^2)`$ and $r$. The crossing pairing is at most $r$ since

```math
 \sum_{i,j}\mathrm{tr}((B_i^\top B_j)^2)
 \ \le\ \sum_{i,j}\|B_i^\top B_j\|_F^2=r.
```

The three pairings overcount the all-equal terms by two nonnegative copies. Thus $`\mathbb E X_4\le\mathrm{tr}(C^2)+2r`$. Cauchy–Schwarz on singular values and then on the samples gives $`r^2\le\mathbb E[\mathrm{rank}\,S]\mathbb E X_4`$. Sample ranks stay fixed under the invertible scalings. Passing to the limit proves (2). The zero-rank case is immediate.

## Probe sizes and weights

Split the $u$ coordinates into 16 nearly equal blocks. Let $q$ be the largest power of two at most $`u/8`$, so $`q\gt u/16`$. Within each block label the coordinates by distinct elements $t$ of the field of order $q$, starting with zero. For uniformly random $`p,r`$ from the field let

```math
 \epsilon_t=(-1)^{f(pt+rt^3)}
```

where $f$ is a fixed nonzero binary linear functional on the field. These are the even moments of the usual binary BCH sign construction, compare [Alon and Spencer, The Probabilistic Method, third edition, Chapter 16](https://math.bme.hu/~gabor/oktatas/SztoM/AlonSpencer.ProbMethod3ed.pdf#page=300). The first entry is always one. Any two distinct labels have nonzero sum. For four distinct labels of sum zero the sum of their cubes is $`(x+y)(x+z)(y+z)\ne0`$ using the first three labels. Thus every second or fourth product has expectation zero unless indices pair, by cancellation in $p$ or $r$. Repeated indices reduce by squaring. This proves exactly the moments needed.

Pad the sign vector by zeros outside its block, obtaining $w$. Let $e$ indicate the first coordinate of each block, $`\mathbf 1`$ the all-ones vector and $`B=I+2\mathbf 1 e^\top`$. Then $B$ is invertible, since $`1+2e^\top\mathbf 1=33`$. The probes $`b=Bw=w+2\mathbf 1`$ lie in $`\{1,2,3\}^u`$. Include one group per distinct probe in [pair.md](pair.md). There are at most $`16q^2\le u^2/4`$. The other groups use $`o(u^2)`$ vectors, so the total is below $`u^2/3`$ eventually. Distinct blocks give distinct probes. Each probe has probability at most $`1/l`$ within a block of length $l$, since the second moment matrix is identity and a point mass $p_0$ on a sign vector contributes an eigenvalue $`p_0 l`$.

Give each of the $`3u-1`$ labels of a probe weight three times its probability in its block. These weights are at most one for large $u$. All remaining labels have weight zero. The mass is exactly $`48(3u-1)`$.

Write $`B^{-1}a`$ as the sum of its block restrictions. The matrix $`A(H(Bw,Z))`$ depends linearly on one block vector $w$. By rank subadditivity, (2) on each block, and the actual common lists of the probe queries,

```math
 \mathrm{rank}\,A(H(a,Z))
 \le 3\sum_{\text{blocks}}\mathbb E_w\mathrm{rank}\, A(H(Bw,Z))
 \le\sum_i\lambda_i c_i(A).
```

These same weights work for all finite numbers of copies, rectangular sizes, maps, output tests and real queries. The test may use any invertible changes of coordinates. No conditioning, bounded-coefficient or sampling assumption on the dictionary being tested by (1) enters the inference.

[check.py](check.py) checks all 4,096 fourth moments of the eight-coordinate version over 64 labels. The scaling argument and the application to fractional lists are hand proofs. The [linear rank framework of Efremenko, Garg, Oliveira and Wigderson](https://doi.org/10.4230/LIPIcs.ITCS.2018.1) measures maximal matrix rank versus rank on simple inputs. Their tensor-rank and Waring barriers concern different generating families. Here the generators are a fixed finite dictionary with an arbitrary coefficient vector per generator. The evidence concerns this specific relaxation, without a priority claim.
