# Grid parity under products on overlapping bands

**All three answers are yes.** This checks the three statements in [grid.md](https://github.com/amcnamara/research-complexity/blob/8575d43b633cb3cc5fb43b8cc55792af3205f222/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-moments/grid.md) at `8575d43b633cb3cc5fb43b8cc55792af3205f222`. The [review record](../../results/bt-review-eleven.json) contains the statement, prior exposure, independent test and eight source hashes. The calculation by successive refinements below is separate from the verdict on the pinned argument.

Take $`d=r^2`$ vertices on the square grid and $`Q\ge2`$ labels per edge. A vertex has one bit per incident tuple. The binary function $P$ agrees with the parity $Z$ of enabled edge labelings whenever every vertex enables at most $k$ tuples, including zero. Put $`D=d+h`$ for the degree of the canonical multilinear representative of $P$ over $`\mathbb F_2`$. On the **entire** cube assume

```math
 P(X)=\bigoplus_\nu\lambda_\nu\left(\prod_j f_{\nu j}(X)\right),\qquad
 R=\sum_\nu[F_\nu:\mathbb F_2].
```

Each product uses a finite extension $`F_\nu`$ with a binary linear output map. Each factor may depend arbitrarily on all tables in its own band of at most $`L+1`$ consecutive rows or columns. There is no bound on reuse, gate count or intermediate degrees. The fixed integer $`L\ge1`$ is common to the three answers.

1. **Polynomial total dimension.** As $`r,k\to\infty`$ with $`k\lt Q`$, $`R\le(dQ)^{O(1)}`$ implies $`h=\Omega_L(d\log k/\log\log k)`$.
2. **Linear excess.** In the same regime $`h=O(d)`$ implies $`R\ge Q^{\Omega_L(d)}`$.
3. **Cap at least the alphabet.** For $`k\ge Q`$ the dimension conclusion holds at any degree, uniformly even for fixed $`Q=2`$ as $`r\to\infty`$.

The masks count enabled tuples at each vertex separately. The representation off the promise is essential for applying the rank charge there. The arithmetic DAG language of the pinned proof adds no assumption here. Any function on this finite cube has a circuit given by its multilinear representative. These statements concern the band model. They give no lower bound for unrestricted Boolean circuits.

## Audit of the pinned proof

**A common separation.** In (19) the paths with turns at $`(3L-i,i)`$ are disjoint. As $i$ increases, the vertical segment starts farther right and turns before reaching any earlier horizontal segment. The start and end ranges in each coordinate are separated by at least $`2L`$ within a tile and at least $`L+4`$ across consecutive tiles. Consequently no allowed factor sees any start and any end together, including terminals of different paths.

Write $`m_0=(L+1)\lfloor r/(4(L+1))\rfloor^2`$ and let $p$ count internal vertices. Pin nonpath edges to a default label and allow only equal path labels at internal vertices. For each setting of the internal tables and availability of the other vertices, index rows and columns by start and end words. Every summand separates over its extension as $`\lambda_\nu(U_\nu(x)V_\nu(y))`$. Expanding $`U_\nu`$ in a binary basis costs at most $`[F_\nu:\mathbb F_2]`$ outer products because the map is binary linear. This charge survives arbitrary mixtures and overlaps. All rows and columns must use the same settings.

**Why blanks and total degree suffice.** For any squarefree support the XOR over its subsets extracts exactly its coefficient. Thus all coefficients within the local cap agree with the parity polynomial, even if other coefficients are unrestricted. This uses masks with blanks. Also $`D\ge d`$ for $`k\ge1`$ by allowing one fixed labeling and independently blanking its vertex tuples. The restricted function is the product of the $d$ availability bits.

The XOR over the $`2^d`$ choices of blanking entire tables kills monomials missing any vertex. On setting the exterior availability bits to one, each surviving internal support $`S_v`$ is nonempty and $`\sum_v(|S_v|-1)\le h`$. The moments needed in [interpolation.md, equation (1)](https://github.com/amcnamara/research-complexity/blob/8575d43b633cb3cc5fb43b8cc55792af3205f222/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-moments/interpolation.md#moment-problem) accept all singleton choices and reject supports exceeding the cap. The remaining in-cap coefficients already vanish unless they belong to (20). Each diagonal entry there has exactly one compatible labeling.

**The small-alphabet case.** I checked [the prefix construction](https://github.com/amcnamara/research-complexity/blob/8575d43b633cb3cc5fb43b8cc55792af3205f222/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-moments/branching.md) directly because the introduction to the interpolation problem assumes $`Q\ge h+2`$. The needed construction is valid without this condition. Take $b$ maximal with $`b^b\le k`$ and encode each label by $b$ digits from $`n=\lceil Q^{1/b}\rceil`$ symbols. Summing occupied child counts minus one over occupied internal nodes gives leaves minus roots. Therefore at most $`H=\lfloor h/b\rfloor`$ nodes have more than $b$ occupied children. If none do, each tree has at most $`b^b`$ leaves.

Write $`H_v`$ for the indicator of more than $b$ occupied children at node $v$. In the expansion of $`\prod_v(1+H_v)`$, products on more than $H$ nodes vanish in this range. At a node with occupied children $C$, the parity of sets $E$ between $C$ and $B$ is one exactly for $`C=B`$, including the empty case. Restricting the next symbol below the node to $E$ evaluates $`[C\subseteq E]`$ on the monomial. Sum over $`E\subseteq B`$ and then over $`|B|\le b`$ to obtain $`[|C|\le b]`$. Adding the full evaluation gives $`H_v`$ as in (13). Intersections implement products of the tests on each monomial even for nested nodes. Linearity then extends the construction to the whole output. The prefix set and the expansion are fixed across entries.

There are at most $`N=pbQ`$ nodes and $`U=8^bQ`$ settings per selected node, because $`1+(2n+1)^b\le (4n)^b\le 8^b Q`$. The padded list encodes the symbols in $B$ along with membership in $E$. In counting subsets put $`z=bQ`$. Since $`zU\ge1`$, the number $T$ of joint settings satisfies

```math
 T\le\sum_{j=0}^{\min(N,H)}\binom Nj U^j
 \le(zU)^H(1+1/z)^N
 \le (b\,8^bQ^2)^H\exp(p).
```

This recovers (24) even for $`H=0`$. Hence $`Q^{m_0}\le 2^d RT`$. For growing $`k\lt Q`$ we have $`b\sim\log k/\log\log k`$, $`b/\log Q\le1/\log b=o(1)`$ and $`p\le d`$. In base $Q$ the two costs from $`2^d`$ and $`\exp(p)`$ are $`o(d)`$ in total, uniformly in the relative growth of $Q$ and $r$. Thus

```math
 m_0\le\log_Q R+o(d)+(2+o(1))\lfloor h/b\rfloor .
```

Since $`m_0=\Omega_L(d)`$, polynomial dimension makes $`\log_Q R=O(1+\log_2 d)=o(d)`$ and gives answer 1. At linear excess the last term is $`o(d)`$, giving answer 2. For answer 3, every internal vertex can enable all $Q$ equal-label tuples. No degree argument or blanking is needed. The matrix is already the identity and $`R\ge Q^{m_0}`$.

## Independent test by successively refining masks

This is a separate derivation of the requested implications. I recorded the construction before reading the pinned argument. I had prior exposure to earlier grid estimates. The question that mattered for this test was whether arbitrary errors above the local cap could spoil many paths at low total degree.

Tile by squares of side $`2(L+1)`$. In each complete square use one path from the local origin, first right by $`L+1`$ and then down by $`L+1`$. Put $`m=\lfloor r/(2(L+1))\rfloor^2`$. For each axis the start and end coordinates differ by an odd multiple of $`L+1`$ even across squares. The same rank argument applies.

Give each path $i$ one common mask $`z_i\in\{0,1\}^Q`$ on its internal equal-label tuples. Unused vertices and terminals have one prescribed tuple, with the endpoint labels selected by words $`x,y\in[Q]^m`$. All off-path labels are fixed. The resulting matrix $`M(z)`$ has binary rank at most $R$ for every setting. When every mask has size at most $k$,

```math
 M(z)_{xy}=[x=y]\prod_{i=1}^m z_{i,x_i}.
```

The restricted entries have degree at most $D$ by substitution of constants and repeated variables followed by Boolean reduction. This argument uses the **full degree** $`D=d+h`$. It never assumes that tying the internal masks preserves the excess $h$.

### One path

Suppose $`2\le k\lt Q`$. Use

```math
 J=\lfloor\log_2 k\rfloor,\qquad a=\lceil Q^{1/J}\rceil\ge2,\qquad
 t_j=2^{j-1}\quad(1\le j\le J).
```

Start with the single evaluation $`\Phi_0`$ at the full mask. In step $j$ replace each evaluation at a set $A$ in $`\Phi_{j-1}`$ as follows. Partition $A$ into $`at_j`$ buckets with sizes differing by at most one, allowing empty buckets. Write $`c(i)`$ for the bucket of label $i$ in $A$. Replace the evaluation by the binary sum

```math
 \bigoplus_{\substack{U\subseteq[at_j]\\[0pt]|U|\le t_j}}
 \ \bigoplus_{V\subseteq U}\ \mathrm{ev}_{\{i\in A:\ c(i)\in V\}} .
```

Call the resulting functional $`\Phi_j`$. A monomial involving a label outside $A$ vanishes before and after the replacement. Otherwise, if its label set is $S$, the inner sum counts the interval from $`c(S)`$ to $U$ modulo two. Only $`U=c(S)`$ contributes. Hence this operation preserves all monomials of degree at most $`t_j`$, including the constant. [Bucket.lean](Bucket.lean) checks this exact identity. Fix the partitions in advance.

Each new mask has size at most $`t_j\lceil |A|/(at_j)\rceil\le |A|/a+t_j`$. Consequently the largest mask in $`\Phi_J`$ has size at most

```math
 Q/a^J+\sum_{j=1}^J t_j/a^{J-j}
 \le 1+\frac{4}{3}2^{J-1}\le k
```

for $`k\ge3`$. At $`k=2`$ the one step uses singletons and possibly the empty mask. Since all steps preserve degree one, every individual bit has moment one under $`\Phi_J`$.

After cancelling duplicates the number of possible output masks from one evaluation is at most the number of sets $V$ with $`|V|\le t_j`$. For $`t=t_j`$ this is

```math
 \sum_{i=0}^{t}\binom{at}{i}\le a^t(1+1/a)^{at}\le (3a)^t.
```

[Size.lean](Size.lean) verifies this estimate. Set $`\Delta_0=\Phi_0`$ and $`\Delta_j=\Phi_j+\Phi_{j-1}`$ for positive $j$. The support of $`\Phi_j`$ is at most $`(3a)^{2t_j-1}`$ by summing the geometric series of orders. Thus $`\Delta_j`$ uses at most $`(3a)^{2t_j}`$ evaluations and kills every monomial of degree at most $`t_j`$ in that mask.

### Joint settings and the degree budget

Apply $`\Phi_J^{\otimes m}`$ to $M$ entrywise. All settings in this expression are promised. Its result is the identity by the singleton moments. To price it, expand the telescoping sum on each path and give level zero weight zero, $`w_j=t_j`$ for $`j\gt0`$. For a fixed vector of levels $`(j_1,\ldots,j_m)`$ of total weight above $D$, every monomial in every entry has some local degree strictly below the corresponding weight. Indeed its local degrees sum to at most $D$. That increment kills the monomial. One common truncation is therefore valid for the entire matrix. [Tensor.lean](Tensor.lean) checks the product expansion and truncation under these local zero conditions.

There are at most $`(J+1)^m`$ remaining level vectors. Their products of increments use at most $`(3a)^{2D}`$ joint settings each. Many settings now exceed the cap. We use only the all-input rank bound at those settings. [Fields.lean](Fields.lean) verifies the dimension charge by applying the column functionals to any linear relation among row vectors in the product of the extension spaces over all settings. It follows that

```math
 Q^m\le R(J+1)^m(3a)^{2D},\qquad
 \log_Q R\ge m(1-\log_Q(J+1))-\frac{8D}{J}.
```

Indeed $`3a\le 6Q^{1/J}`$ and $`\log_2 Q\ge J`$ imply $`\log_Q(3a)\le4/J`$. The overhead $`\log_Q(J+1)`$ tends to zero. This independently gives answer 2. With polynomial dimension the same estimate gives $`D\ge mJ/16`$ eventually. Since $`m\ge d/(16(L+1)^2)`$ for large $r$, subtracting $d$ gives answer 1.

**Separate quantitative consequence.** The last calculation in fact gives $`h=\Omega_L(d\log k)`$ under the same polynomial-dimension assumption. This is an independent estimate from the refinement test. The pinned verdict concerns the requested rate only. No priority conclusion is drawn.

## Reproducible checks and remaining scope

* The pinned [prefix tests](https://github.com/amcnamara/research-complexity/blob/8575d43b633cb3cc5fb43b8cc55792af3205f222/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-moments/branching.py) and [grid tests](https://github.com/amcnamara/research-complexity/blob/8575d43b633cb3cc5fb43b8cc55792af3205f222/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-moments/grid.py) passed. These include nested selections, padding, the need for blanking in the excess proof, an adverse example for unadjusted tying, 1,536 geometry checks and 180 finite counting checks. [Tree.lean](https://github.com/amcnamara/research-complexity/blob/8575d43b633cb3cc5fb43b8cc55792af3205f222/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-moments/Tree.lean) checks the branching cost, capacity, truncated flag sum and local child-mask rule on the stated tree data.
* [checks.py](checks.py) tests the independent placement on 264 grid sizes and widths. It directly enumerates 11,920 assignments of path labels and internal masks, checking the diagonal entries and rank, including the dense boundary. It checks 120 mask hierarchies and 150 mixed monomials.
* For a separate restricted-matrix test with three paths, $`Q=21`$, $`k=4`$ and degree budget five, 25,865 settings recover all 9,261 diagonal entries. Every one of the 61,047 monomial supports of degree at most five overflowing a mask is killed. The test therefore also permits arbitrary matrix coefficients on such supports. A correction using five labels on the first path and three each on the other two survives at this same truncation. Its degree is eleven. This is a control on the truncation, independent of the grid size.
* All printed Lean dependencies are among `propext`, `Classical.choice` and `Quot.sound`. The grid restrictions, passage from the cube to the monomial hypotheses, iteration of the local cost and mask recurrences, and asymptotic deductions are hand proofs. The eight-file pin identifies the supplied directory. The applications and other comparisons in it are outside this verdict.

Run at the repository root with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling checkout.

```sh
set -eo pipefail
base=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets
rev=8575d43b633cb3cc5fb43b8cc55792af3205f222
export LEAN_PATH="$(find "$PWD/../math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
python3 -B - "$rev:$base/bt-moments" <<'PY'
import pathlib, subprocess, sys, tempfile
with tempfile.TemporaryDirectory() as tmp:
    for name in ("branching.py", "grid.py"):
        path = pathlib.Path(tmp, name)
        path.write_bytes(subprocess.check_output(["git", "show", sys.argv[1]+"/"+name]))
        subprocess.run([sys.executable, "-B", name], cwd=tmp, check=True)
PY
git show "$rev:$base/bt-moments/Tree.lean" | (cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin)
python3 -B "$base/bt-review-eleven/checks.py"
for file in Bucket.lean Size.lean Tensor.lean Fields.lean; do
  (cd lean && ~/.elan/bin/lean --trust=0 -t0 -DwarningAsError=true --stdin) < "$base/bt-review-eleven/$file"
done
```
