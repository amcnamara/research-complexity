# Counting faces and physical ties from the number of winners

**Both assigned inequalities are confirmed.** I checked the [general winner argument](../downset-test/fibers.md) in the complete local parent `downset-test` pinned at `ea01e6db6a7f0d77b9806f6b36509466d0e81764`. The verdict excludes the separate downset question, other controls and approximate circuits.

Write $`p(x)\in\mathbb R^D`$ for the singles and unordered pair products of a Boolean word on $n$ bits, $`D=n(n+1)/2`$ and $`P(B)=\mathrm{conv}\{p(x):x\in B\}`$. Let $W$ be the **entire** family maximizing a price $w$ on a nonempty family $A$. Put $`L=|W|`$, $`\ell=\log_2 L`$ and $`H=\ell^2\log_2\ell`$. All unmarked logarithms are binary.

1. **Face count confirmed.** For every such sequence with $`\ell\to\infty`$, the number $N$ of nonempty faces of $`P(W)`$, including the whole polytope, satisfies $`\liminf\big((\log N)/H\big)\ge1/8`$. In fact the argument works for arbitrary $W$, as required already by $A=W$ and $w=0$.
2. **Circuit count confirmed.** For any finite acyclic real affine and binary maximum circuit computing the scalar support of $`P(A)`$ exactly at all real inputs, the number $k$ of physical maxima tied at $w$ satisfies $`\liminf(k/H)\ge1/8`$. The circuit may change with the instance. There is no bound on coefficients, biases, depth, signed reuse or fan-out.

Before opening the proof I froze tests of sparse layers, products of one-hot blocks, parity, redundant coordinates and directional comparisons at shared gates. I had already reviewed the full-cube prefix count, triangular restrictions, incidence and the edge-slack bound in this sprint. The compression and majority choices I found independently agree with the parent. I give a different counting argument using volumes of hulls enlarged by a box, a recursive selector penalty and a circuit bound that uses the size of the projected winning sets.

## 1. Produce many faces with few projected winners each

### Reduce the number of coordinates

Let $`b=\dim P(W)`$. If $`b\ge H`$ we are done for part 1 because $`N\ge2^b`$. Indeed, each nonempty face within a facet is also its intersection with a face extending outside that facet. Start with a price exposing it within the facet, add a large multiple of the facet normal, and decrease the multiple to the first tie with an outside vertex. This doubles the inductive count starting at dimension zero. For part 2 we prove $`k\ge b`$ below.

Suppose $`b\lt H`$. Inspect the squarefree monomials on $W$ in degree order, breaking ties lexicographically by incidence vectors. Retain each column independent of the earlier evaluation columns. If a column is redundant, multiply its dependence by a missing bit and reduce squares. All terms on the right remain earlier than the enlarged monomial, by a degree drop or preservation of lexicographic order. Thus the retained supports are closed under subsets. There are $L$ of them because polynomial point indicators span all functions. Exactly $b$ are singles and pairs by the affine rank formula including the constant.

Use the retained singles as vertices and retained pairs as edges of a graph. Every nonempty retained support is a clique. Delete vertices successively in order of minimum current degree. Each has at most $`\sqrt{2b}`$ later neighbors, since minimum degree $a$ requires at least $`a(a+1)/2`$ edges. Group the nonempty retained supports by their earliest vertex. One group has at least $`(L-1)/b`$ members. Project **all** words onto that vertex and its later neighbors. All columns in this group still have distinct independent evaluations on the resulting set $F$, since a relation would pull back to $W$. For large $`\ell`$ the number $m$ of projected bits and the family size therefore satisfy

```math
 m\le1+\sqrt{2b}=O(\ell\sqrt{\log\ell}),\qquad
 \log |F|\ge\ell-O(\log\ell).                                               \qquad (1)
```

The downset here consists of monomial indices. We have used no assertion that $F$ contains a large subcube or downset of words.

### Obtain many large groups with a common quadratic selector

Take $`t=\lfloor\ell/2\rfloor`$ successive majority choices in $F$. With $M$ words left, at most one equals the coordinatewise majority vector. Counting the disagreements gives a coordinate whose minority side has size at least $`(M-1)/m\ge M/(2m)`$. Retain its majority side and save the other group. At every step $`M\ge |F|/2^t`$ grows without bound, so a new coordinate exists. Complement the selected bits as needed to represent the retained path by $`y^0=0`$. Complementation preserves degree at most two.

In the group saved at step $i$, fix the most frequent pattern of the $`t-i`$ later selected bits. Its complete selector word $`y^i`$ starts with $`i-1`$ zeros and a one. Let $`d=m-t`$, denote the remaining bits by $x$, and use the full fibers $`A_i=\{x:(y^i,x)\in F\}`$. The first $`i-1`$ splits, the minority bound and the suffix choice together give

```math
 |A_i|\ge\frac{|F|}{m\,2^t},\qquad
 \log|A_i|\ge\ell/2-O(\log\ell)\qquad(0\le i\le t).                          \qquad (2)
```

For $i=0$ the majority path alone suffices. The selector words are affinely independent by triangularity. To expose just these patterns, start at $`B_{t+1}=0`$ and for $`i=t,\ldots,1`$ put $`c_i=B_{i+1}(y^i)`$ and

```math
 B_i(y)=B_{i+1}(y)+y_i\left((1+c_i)\sum_{j\gt i}|y_j-y_j^i|-c_i\right).
```

Each distance to a fixed bit is affine on bits, so the penalty is quadratic. With $`y_i=0`$ the penalty is inherited. With $`y_i=1`$, an exact suffix match gives zero since $`B_{i+1}`$ uses only the suffix. A mismatch gives at least one by induction. Hence $`B_1`$ vanishes exactly on the listed patterns and is positive elsewhere. This also shows why the order of the selector bits matters.

### Count cells by volume, including for flat fibers

Fix one real quadratic $q$ on the $d$ payload bits, generic simultaneously for all fibers. To see why this is possible, take any minimal affinely dependent subset of the cube with nonzero dependence coefficients. If this dependence also annihilated all products, multiplying its coefficients by a varying bit would give a nonzero affine dependence on a proper subset. Thus some pair term detects the dependence. Avoid the finitely many proper hyperplanes of quadratic coefficients so obtained.

For a nonempty payload family $U$, consider the different winning sets of $`q(x)+u\cdot x`$ as $u$ varies. Each is affinely independent, hence has at most $`d+1`$ points. Their convex hulls, called cells here, cover $`K=\mathrm{conv}(U)`$. Given a mean in $K$, maximize the mean height among distributions on $U$ with that mean. Finite linear programming duality supplies an affine majorant of $q$ tight on the support of an optimal distribution. Its negative linear part gives the required tilt. The argument includes boundary means and lower-dimensional hulls.

Let $`T_U`$ be the number of winning sets. I claim that for any integer $`a\ge1`$ and $`R=1+a2^a`$,

```math
 |U|^a\le T_U\,4^d\exp\big((d+R^2)/2\big).                                \qquad (3)
```

**Lower estimate.** Write $`V(U)=\mathrm{vol}_d(RK+[0,1]^d)`$. Adding the box ensures positive volume even for a single word. We show $`V(U)\ge|U|^a`$ by induction on the family size. A singleton has volume one. Split at a varying coordinate, with side sizes $`g\ge h\gt0`$. Reflect that coordinate if necessary to put the larger side at zero. Denote the enlarged hulls on the remaining coordinates by $`K_0,K_1`$. Their volumes are at least $`g^a,h^a`$ by induction, because the fixed coordinate of each side would contribute length one.

The portion at coordinate heights in $`[0,1]`$ already supplies $`g^a`$. At height $`1+(R-1)s`$ the section contains $`(1-s)K_0+sK_1`$ by convexity, using the sections at heights one and $R$. By the [Brunn–Minkowski inequality, Gardner (2002), equation (2)](https://sites.stat.washington.edu/jaw/COURSES/520s/523/HO.523.20/Gardner.BullAMS.02.pdf#page=1) and weighted arithmetic-geometric mean, its volume is at least $`g^{a(1-s)}h^{as}`$. In dimension zero the same statement holds with volume one. For $`0\le s\le1/a`$ this is at least $`g^{a-1}h`$. The height interval has length $`(R-1)/a=2^a`$, disjoint from the first slab except at its endpoint. Hence

```math
 V(U)\ge g^a+2^a g^{a-1}h\ge (g+h)^a.
```

Every term of the binomial expansion involving $h$ has monomial at most $`g^{a-1}h`$. This proves the lower estimate.

**Upper estimate for one cell.** For a cell $C$ and coordinate projection $`\pi_J`$, successively adding the $d$ unit coordinate segments gives

```math
 \mathrm{vol}_d(RC+[0,1]^d)
   =\sum_{J\subseteq[d]}R^{|J|}\,\mathrm{vol}_{|J|}(\pi_J C).
```

Indeed, integration along one coordinate shows that adding its segment increases the volume by the volume of the orthogonal projection, since each nonempty fiber is an interval or point. The same rule on the projected bodies gives the sum, including the empty projection of volume one.

For $`s=|J|`$ the projected hull is covered by at most $`\binom{d+1}{s+1}`$ simplices on the projected vertices by Carathéodory's theorem. If there are fewer than $`s+1`$ vertices and $`s\gt0`$, its $s$-volume is zero. Differences between Boolean vertices have norm at most $`\sqrt s`$. By the determinant formula and Hadamard's inequality each simplex has volume at most $`(\sqrt s)^s/s!`$. At $s=0$ use one. For every $`0\le s\le d`$,

```math
 \left(\frac{(R\sqrt s)^s}{s!}\right)^2
   =\frac{(R^2)^s}{s!}\frac{s^s}{s!}
   \le\exp(R^2+s)\le\exp(R^2+d).
```

The middle inequality keeps just one term from each exponential series. There are $`2^d`$ projections and $`\binom{d+1}{s+1}\le2^d`$ by Pascal's identity. Thus one enlarged cell has volume at most $`4^d\exp((d+R^2)/2)`$. Enlargement distributes over the covering union, so subadditivity proves (3).

### Combine the choices

For sufficiently large $`\ell`$ take $`a=\lfloor(\log\ell)/2-\log\log\ell\rfloor`$. Then $`R^2=O(\ell)`$. The binary logarithm of the cost per cell in (3) is $`O(d+R^2)=O(\ell\sqrt{\log\ell})`$ by (1). With (2), every selected fiber satisfies

```math
 \log T_{A_i}\ge a\log|A_i|-2d-\frac{d+R^2}{2\ln 2}
                  \ge(1/4-o(1))\ell\log\ell .                             \qquad (4)
```

Choose any such winning set in each fiber, witnessed by a tilt $`u_i`$ with maximum value $`b_i`$. Let $`\lambda_i(y)`$ be the affine interpolation functions equal to one at $`y^i`$ and zero on the other selected patterns. On the entire projected family use

```math
 q(x)+\sum_{i=0}^t\lambda_i(y)(u_i\cdot x-b_i)-M B_1(y).
```

The same $q$ occurs only once. Independent quadratic heights would in general introduce cubic terms. Choose $M$ greater than the largest absolute unpenalized score on the finite family. At unselected patterns the score is negative. At selected patterns the maximum is zero exactly on the chosen sets. Dropping the constant and reducing squares gives a legal price. Reading the winning words by selector recovers the whole tuple.

Thus $`P(F)`$ has at least $`\prod_i T_{A_i}`$ distinct faces of at most $`r=(t+1)(d+1)`$ winning words each. Every displayed word is a vertex, exposed using just signed singles. Pulling each price back by ignoring omitted coordinates preserves distinctness, since all words in $F$ have a preimage. The number of winners may grow on pullback. By (4),

```math
 \log N\ge\sum_{i=0}^t\log T_{A_i}\ge(1/8-o(1))H,\qquad
 r=O(\ell^2\sqrt{\log\ell})=o(H).                                          \qquad (5)
```

The size bound $r$ in (5) applies on the projection. Part 2 uses it there.

## 2. Count the physical ties at the original price

### One circuit for all directions

At $w$ take the right derivative in a direction $v$. Each affine operation passes the corresponding linear combination of derivatives. A strict comparison keeps its winning input by continuity. At a tie subtract the common input value and take the maximum of the two derivatives. These rules apply in topological order once per physical gate. A given $v$ needs only a sufficiently small positive step, since there are finitely many gates and words. The resulting single homogeneous graph, with $k$ binary maxima, computes

```math
 v\longmapsto \max_{x\in W}v\cdot p(x)
```

for every direction. Indeed the strict losing words have positive gaps at $w$, and among all tied words the largest slope wins. This uses all the winners, including for $w=0$.

To see $`k\ge b`$, express a maximum as one input plus the positive part of the input difference. Eliminate affine wires. Each positive part receives one direct linear form on $v$ plus a combination of earlier positive parts. In the common kernel of the $k$ direct forms, all positive parts vanish for both $v$ and $`-v`$. Therefore the support values there sum to zero, so all winning generators agree on that kernel. Their differences span a space of dimension at most $k$. This settles the large-dimension case.

In the remaining case restrict the input directions to price just the projected singles and pairs, undoing the selector flips in the prices when needed. Equivalently use the original coordinates on $F$ and write all objectives there. The derivative graph computes the support of $`P(F)`$ with at most the original $k$ comparisons. Projection duplicates do not change this scalar function.

### Decode a face from a branch and a few row indices

Here is a finite bound independent of the dimension of the price space. For a finite list of linear forms $`a_i`$, suppose a homogeneous binary maximum graph with $k$ comparisons and arbitrary signed linear operations gives $`\max_i a_i(v)`$ everywhere. The number of different winning sets of at most $r$ labels is at most

```math
 2^k\sum_{j=0}^r\binom kj ,                                                \qquad (6)
```

with zero binomial coefficients beyond $k$.

Choose a slot at every comparison and substitute in topological order. The branch is valid on the closed cone where its $k$ chosen-minus-other input gaps are nonnegative. Its output is one fixed linear form $u$ on that cone, by induction even at ties. These cones cover the space. Some may have empty interior.

Take a price exposing exactly a set $S$ of labels and fix $`i_0\in S`$. Let $M$ be the span of $`a_{i_0}-a_i`$ over $`i\in S`$. In the common kernel of $M$ one may perturb the price slightly while retaining strict gaps to every other label. Avoid every branch row hyperplane that is proper on this kernel. This is possible by finiteness. If the kernel is zero there are no proper hyperplanes to avoid.

At the perturbed price choose any valid branch. All its tight rows lie in $M$, so a basis of their span $B$ takes at most $`|S|`$ row indices because $M$ has at most that many generators. The exact decoder is

```math
 i\in S \quad\Longleftrightarrow\quad u-a_i\in B .
```

Every form in $B$ vanishes at the price, proving the reverse implication. For the forward implication, $`u-a_i`$ is nonnegative on the branch and vanishes at the price. In every direction annihilating its tight rows, both sufficiently small positive and negative steps stay in the branch. Hence $`u-a_i`$ annihilates that common kernel and belongs to $B$. This proves (6), including for redundant rows and branches whose output form is not itself a label.

For an adverse example, on two bits with prices $`(u,v,z)`$ take

```math
 a=\max(u+1,v+1)-1,\quad b'=\max(v+3,u+3)-3,\quad
 c=a+(a-b'),\quad d'=\max(c,0),\quad e=\max(d',d').
```

The output $`\max(e,u+v+z)`$ is exactly the full two-bit support. At $`(0,0,-1)`$ the first four maxima tie and the last is strict. In the resulting directional graph restricted to the first two variables, choosing the first slot at every tie gives the same binary record at $`(1,1)`$ and $`(0,0)`$. One direction exposes an edge and the other the whole triangle. The substituted output $`2u-v`$ is not a vertex form. Thus branch choices alone lose faces, and assuming the branch output is a vertex would also fail.

### Keep the coefficient

Use (6) for the projected sets in (5). If $`k\ge H`$, the desired estimate already holds. Otherwise put $`K=\lceil H\rceil`$. For large $`\ell`$ we have $`1\le r\le K`$. Weighting the binomial expansion by $`x=r/K`$ gives

```math
 \sum_{j=0}^r\binom kj
 \le x^{-r}(1+x)^K\le(\mathrm e K/r)^r .
```

Its logarithm is $`o(H)`$ since $`r/H\to0`$. Combining (5) and (6) gives $`k\ge(1/8-o(1))H`$. All losses above are uniform in the family, ambient dimension, circuit and price. Switching between the large- and small-dimension cases along a subsequence cannot lower either liminf. No costs at different prices are added.

## Dependencies and comparison with the pinned proof

**Part 1.** The independent proof uses the classical Brunn–Minkowski inequality on convex bodies with nonempty interiors in the section dimension. Its other geometric inputs are finite linear programming duality, Carathéodory's theorem, the simplex volume formula and Hadamard's determinant inequality. Equation (3) avoids a discrete sumset theorem and a random sampling argument.

I also checked the parent's [cell count](../downset-test/fibers.md#3-counting-cells-of-a-common-quadratic-lifting). The Boolean case recorded by [Gonçalves and Radchenko, July 2026 v1, pp. 1–2, Corollary 2](https://arxiv.org/pdf/2607.01458v1#page=2) gives at least $`|U|^{\log(j+1)}`$ distinct integer sums of $j$ elements with repetitions. On a dilated cell fix an integer point and sample $`s=\lceil4j^2\ln(4d)\rceil`$ vertices independently with that point divided by $j$ as mean. The parent's probability of rounding failure is at most $`2d\exp(-s/(2j^2))\lt1`$. One successful ordered sample therefore exists for each point and decodes it uniquely. With $`j=\lfloor\sqrt{\ell}/(\log\ell)^2\rfloor`$, the cost $`s\log(d+1)=O(\ell/(\log\ell)^2)`$ is lower order. The parent's integral barycentric penalty is valid because the triangular determinant is a unit and each integer $z$ satisfies $`z(z-1)\ge0`$ with equality only at zero and one. My verdict does not require the alternative entropy estimate in that file.

**Part 2.** The [prior winner estimate](../identified-inputs/ties.md) at `fe781bf8ad72686a1bca5cf448b479f877d7cfb8` had a squared iterated-logarithm loss. The parent applies the [earlier scalar record count](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` on a common price space. That space is spanned by the shared height, the selector penalty, the interpolation functions and each interpolation function times each payload bit. These give at most $`(t+1)(d+1)+2`$ directions, even when the coefficients vary between tuples. Within a binary branch, a basis of the vanishing rows recovers all ties. The resulting ternary record fixes every winning label by extending a segment slightly past the two prices and using nonnegative affine deficits. The argument here uses projected label counts instead. Both proofs use information about the constructed faces beyond the numerical lower bound on $N$.

### Attribution and coverage

[Moran and Rashtchian, v3, pp. 3–4](https://arxiv.org/pdf/1511.08245v3#page=3) relate down-shifts and low-degree evaluation spaces. The retained monomials above are used to bound the number of *original* coordinates needed. [Hanneke, Theorem 11, Appendix K](https://proceedings.mlr.press/v247/hanneke24a/hanneke24a.pdf#page=46) follows a most frequent label along a sequence of disagreements. Here the minority size after later coordinates are fixed is also critical. [Bliss and Su, Section 1](https://arxiv.org/pdf/math/0310142v1#page=1) discuss simplicial covers by vertices and the cube problem. The volume comparison here applies to arbitrary Boolean fibers in their given dimension, including flat ones.

I checked the program evidence and public lexical and semantic indexes for selector patterns, winner counts, simplicial covers, Hilbert functions, sumsets and Brunn–Minkowski. The citation search used arXiv 316 with updates through 2026-12-29, S2AG CS dated 2026-11-10, July 2026 Crossref and selected refreshes. I checked references and citing records under the preprints and the [Moran–Rashtchian](https://doi.org/10.4230/LIPIcs.MFCS.2016.70), [Bliss–Su](https://doi.org/10.1007/s00454-004-1128-0), [Hajela–Seymour](https://doi.org/10.1007/BF02579363) and [Gardner](https://doi.org/10.1090/S0273-0979-02-00941-2) publication identifiers. Outbound coverage was incomplete. The local citation graph lacked matches for Gardner and the July sumset preprint. Supplementary indexing requests were pending at review. These comparisons use the cited texts and leave priority open.

## Reproduction and verification limits

[Volume.lean](Volume.lean) checks the lower induction, the determinant term, the projection sum and the finite count given the slice and covering estimates. Its parameter $p$ is $`a-1`$ in (3). The geometric construction of the sections and the projection bound for each cell are hand proofs.

[Branches.lean](Branches.lean) proves (6) from a finite family of linear support forms and a covering system of exact branch cones. It uses `avoid`, `contained` and `selectRows` in [WallCount.lean](../check-incidence/WallCount.lean) at `0c60a6309632b1466b5aad38606dab4880394874`. The display compression, selector construction, lifting, circuit differentiation, construction of the branch cones and asymptotic estimates are by hand. The printed axiom lists on Lean 4.19.0 contain only `propext`, `Classical.choice` and `Quot.sound`.

[checks.py](checks.py) uses exact integer and rational arithmetic. For every nonempty three-bit family it checks the projection sum against the lower bound for $`a=1,2,3,4`$. It also checks the cover on all 151 full-dimensional families using 318 maximal cells. One common quadratic realizes $`5\cdot5\cdot4=100`$ different joint faces in three distinct fibers with a fourth fiber present. The compression and penalty tests include weight two, even parity, one-hot blocks and repeated or fixed coordinates. The biased graph example recovers all seven nonempty faces from branch and basis, including a collision of the branch choices alone. These checks are finite controls.

Run from the repository root with the pinned toolchain and built sibling Mathlib packages.

```sh
set -e
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-winner-count
python3 -B "$d/checks.py"
node graph/github_math.cjs "$d/review.md"
python3 -B - "$d" <<'PY'
import os, pathlib, subprocess, sys, tempfile
d = pathlib.Path(sys.argv[1]).resolve()
dependency = d.parent / "check-incidence"
libs = pathlib.Path("../math/.lake/packages").resolve().glob("*/.lake/build/lib/lean")
lean = [str(pathlib.Path.home()/".elan/bin/lean"), "-j2", "--trust=0", "-DwarningAsError=true"]
with tempfile.TemporaryDirectory() as tmp:
    os.environ["LEAN_PATH"] = os.pathsep.join([tmp, *map(str, libs)])
    subprocess.run(lean + [f"--root={dependency}", "-o", f"{tmp}/WallCount.olean",
                           dependency/"WallCount.lean"], cwd="lean", check=True)
    for f in ["Volume.lean", "Branches.lean"]:
        subprocess.run(lean + [d/f], cwd="lean", check=True)
PY
```
