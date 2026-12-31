# Which joint tests can the two lifts realize?

**AMPLIFY · structural lower bound · author candidate for [faces](../../../../../../OBLIGATIONS.md).** The [unrestricted cubic question](../../../../SPRINT.md) remains open.

On one face, two banks of selectors and one shared data bank give $`t^2`$ local tests with $`t`$ independent decisions each, using $`3(t+1)`$ bits. Every local test is a real price test. A single joint test keeping the prescribed boundary and excluding even one interior point **cannot** be a real target price, for any added body. This persists if the test imposes arbitrary hidden face conditions on the added body while using only output faces on the positive side.

Allow one affine test on all lift variables, with new translations and preimages chosen separately at each hit. All $`2^{t^3}`$ joint choices would force

```math
                      a+b\ge t^3=(1/27+o(1))n^3.                 \qquad (8)
```

I give an exact condition on the two lift faces for such tests. In particular, every proper anchored pattern needs a face of the positive lift whose projected image is a **strict subset** of the smallest output face containing it. This locates the missing premise in applying (8).

The [first charge](independence.md) uses fixed columns. The [mixture obstruction](mixtures.md) allows moving columns but tests an entire fiber at the mean. Here an individual hit only needs **one** favorable preimage. A disjoint atom must have no favorable preimage. No cap, polynomial behavior of hidden readings, or agreement of representatives across tests is assumed.

## The single face and its local choices

Take $`t=\lfloor n/3\rfloor-1\ge1`$. Give each of two selector banks $`z,w`$ and one data bank $`d`$ positions $`0,\ldots,t`$. On the correlation polytope $`C_n`$ of singles and distinct unordered pairs, minimize the linearization of

```math
      \left(\sum_i z_i-1\right)^2+\left(\sum_j w_j-1\right)^2
      +\sum_{\ell\ \text{unused}} x_\ell .
```

Its zero set is the face $`P`$ with exactly one selector on in each bank, all spare bits off and the data unrestricted at the generating words. For any pair $`i,j`$ and any nonempty set $`A`$ of data positions, restrict to that selector pair and expose the single hits by the score $`-(1-\sum_{k\in A}d_k)^2`$. Equivalently add $`z_i+w_j`$ to that score on $`P`$. The maximum is two, attained precisely at that pair with a single hit. Constants in the score are immaterial.

Use only the singleton data words in the joint challenge. Write $`c_{ijk}`$ for the atom with positions $`i,j,k`$ on in the three respective banks. Call a triple with a zero index a boundary point. At pairs with $`i=0`$ or $`j=0`$ take all data positions. At each remaining pair always select position zero and freely choose a subset of the other $`t`$ positions. Thus every boundary point is required, and the $`N=t^3`$ interior answers are independent. These singleton conditions are necessary also for joint tests requiring all sparse words at those labels.

Every affine reading of $`c_{ijk}`$ is a sum of functions of pairs of indices. Indeed every coordinate misses at least one bank. The identity

```math
 c_{ijk}=c_{ij0}+c_{i0k}+c_{0jk}
          -c_{i00}-c_{0j0}-c_{00k}+c_{000}                     \qquad (9)
```

follows by cancellation. So the boundary affinely spans all tested atoms. For example, already at $`t=1`$ the seven mandatory hits force the eighth at any price exposing those hits. For every $`t`$ a common price retaining the boundary retains **all** interiors. The same implication holds for any sequence of target faces containing the boundary.

Fix a nonempty real polytope $`Q_0`$ in $`D=n(n+1)/2`$ dimensions and the positive body $`C_n+Q_0`$. At the first face price write $`Q,R`$ for the respective exposed faces. Then $`R=P+Q`$, since support deficits add. For a further price, a point $`x\in P`$ has some translate $`x+q`$ with $`q\in Q`$ maximizing on $`R`$ exactly when $`x`$ maximizes on $`P`$. This uses both nonnegative deficits, and a maximizing $`q`$ exists. Hence changing translations at each atom cannot evade (9) for actual exposures. At a point addition this is the original eight-corner obstruction.

## A test with arbitrary favorable witnesses

Fix the two real lifts before the choices. Restriction to the displayed faces uses free equations. Write $`K=K_R\times K_Q`$ for their product with affine outputs $`y,q`$ and retain the original $`b,a`$ physical inequalities, respectively. Either lift may have unbounded fibers. A product point $`u`$ is compatible when $`x(u)=y(u)-q(u)\in P`$. For every $`x\in P`$ and $`q\in Q`$ there is at least one product point above $`(x+q,q)`$.

For each tuple allow any prior face of $`K`$ and any affine loss $`f`$ of the lift variables nonnegative on its compatible points. A tested atom is accepted if **there exists** a product point in that face over the atom with $`f=0`$. Thus even a common maximizing face or vertex of the addition can be chosen anew. Multiple supporting equalities with the same surviving witness per atom are allowed. Intersections and successive faces of the compatible polyhedron are faces, hence specified by one nonnegative affine loss there. A nonempty polyhedral face can be specified by the inequalities tight throughout it, as also seen by the extrapolation below.

### Recovery from the physical rows

The argument works for any finite set $`T`$ of tested points in $`P`$. Let $`Z`$ consist of **all** accepting product points over them. Record

* the set $`I`$ of physical inequalities tight throughout $`Z`$,
* the smallest face $`H`$ of $`P`$ containing the accepted points, using the empty face for no hits.

For every product point $`u\in K`$ over a tested point,

```math
 u\in Z\quad\Longleftrightarrow\quad
 x(u)\in H\ \text{ and every row of } I \text{ is tight at } u . \qquad (10)
```

Only the reverse implication needs proof. Suppose $`Z`$ is nonempty. Take a finite list in $`Z`$ including one witness per accepted point and, for each row outside $`I`$, a witness strict on it. Let $`u_0`$ be their average. Its slacks are strictly positive off $`I`$ and $`f(u_0)=0`$. Its target $`x_0`$ is a positive mixture of all accepted points. If $`u`$ satisfies the right side, it lies on the prior face, whose defining tight rows are among $`I`$.

For small enough $`r\gt0`$, put $`u'=u_0+r(u_0-u)`$. All free equations persist and all inequalities in $`I`$ stay tight. The finitely many remaining rows allow a common positive step by strictness. Also $`x_0+r(x_0-x(u))`$ remains in $`H`$. Indeed, in a relative facet description of $`P`$ every inequality tight at $`x_0`$ is tight at every accepted point, hence throughout $`H`$. All others have room for a small step, and the affine hull equations persist. This gives compatibility without charging any description of $`P`$. Hence $`0\le f(u')=-r f(u)`$, so $`f(u)=0`$. The same extrapolation without the target restriction proves the description of each exposed prior face by its tight physical rows. This proves (10).

Alternatively the affine span of the accepted points works in place of $`H`$ in (10). Write $`x(u)`$ as an affine combination of accepted points and shrink the step so every coefficient of the extrapolated mixture stays nonnegative. This also explains the positive steps in the finite replay.

### Exact condition on lift faces

Split $`I`$ between the two lifts and let $`G_R,G_Q`$ be the faces cut out by its tight rows. Write $`Y,B`$ for their images in $`R,Q`$. By (10) the accepted set is precisely

```math
            \{c\in T\cap H:(c+B)\cap Y\ne\varnothing\}.           \qquad (11)
```

Conversely take any target face $`H`$ and two lift faces. Their pattern (11) results by taking the product face as prior restriction and the support deficit exposing $`H`$ as loss on $`x`$. Use constant loss one for empty $`H`$. Thus (11) is an equivalence. A common face chosen in advance of the loss needs no extra entry in the count. The witness at each point may use any translation in $`B`$ which works there.

In the anchored challenge (9) forces $`H`$ to contain every tested atom. In fact $`H`$ is fixed, since the smallest face containing the boundary then contains all the atoms. A single pair of lift faces must therefore realize all the desired decisions by $`(c+B)\cap Y\ne\varnothing`$ alone.

### Why the positive lift matters

Suppose $`Y`$ in (11) itself fills a nonempty face of $`R`$. Expose it by $`v`$. Since $`R=P+Q`$, for $`c\in P`$ and $`q\in Q`$ one has $`c+q\in Y`$ exactly when $`c\in F_P(v)`$ and $`q\in F_Q(v)`$, where $`F_X(v)`$ denotes the maximizing face. If $`B`$ misses $`F_Q(v)`$ the pattern is empty. Otherwise it is exactly $`T\cap H\cap F_P(v)`$. Thus **every such profile on every fixed test set is the trace of one target face**, allowing the empty face. Arbitrary hidden face choices in the addition make no difference to this assertion. Even intersections of any number of these profiles remain face traces, with unrelated witnesses allowed at every test.

Consequently every realizing pair of faces for a proper anchored pattern has $`Y`$ strictly smaller than the smallest face of $`R`$ containing it. This necessity applies to the actual images, even if a lift face projecting onto a face omits part of each fiber.

A related conclusion holds when the **prior** restriction on $`K_R`$ projects onto a face of $`R`$ and $`f`$ reads that lift only through $`y`$. Indeed expose that face by $`v`$. A face of a product is a product of faces, by separation of its exposing functional. After forgetting the positive lift variables, compatible points in the prior face are exactly the product of $`F_P(v)`$ and the allowed negative lift points with $`q\in F_Q(v)`$. Every such combination has a positive preimage there. On this product $`f`$ splits as an affine function of $`x`$ plus an affine function of the negative lift point, since $`y=x+q`$. If a zero exists, both parts there must individually minimize, by nonnegativity and independence. Fix this negative witness. All minimizers of the first part on $`F_P(v)`$ are accepted when tested, and only those. This again gives a single face trace, even with hidden losses on the addition.

## The direct sum and the cost of repetitions

At fixed lifts there are at most $`2^{a+b}`$ anchored profiles by (10). Each physical row contributes one bit for membership in $`I`$, even if shared at every selector pair. In particular if $`\mathcal F_{ij}`$ are nonempty menus of distinct subsets of the $`t`$ interior positions and **every tuple in their product** is realized, then

```math
          a+b\ \ge\ \sum_{i,j=1}^{t}\log_2|\mathcal F_{ij}| .   \qquad (12)
```

Taking every menu to be the full power set proves (8). No extra copy of the added body is used. The joint hypothesis is essential. The summands measure independent choices, with no lower bound asserted on the separate extension complexities of the selector faces.

**Arbitrary test sets.** For every fixed $`T`$ the number of profiles is at most $`2^{a+b}L`$ with

```math
                    L=1+(D+2)^D .
```

Indeed $`H`$ has at most $`L`$ choices by the binary grid bound. For a nonempty face select an affine basis of vertices and repeat a vertex until there are $`D+1`$ entries. The coordinate sum belongs to $`\{0,\ldots,D+1\}^D`$. Its average identifies the smallest face containing the chosen vertices, which is the original face. Reserve one more label for the empty face. This works for any face of $`C_n`$ and remains valid for a fixed affine image by taking preimages of faces before counting. For tests giving only face traces the bound is just $`L`$, **regardless of lift size**, even for intersections as above. There is no dependence on the number of challenged points. In particular, no such exposure argument on any fixed embedding can produce $`2^{\Omega(n^3)}`$ independent answer strings.

**Errors and unanchored tests.** In the singleton challenge, allow errors on the entire boundary. For independent fair interior choices and $`0\le\theta\lt1/2`$ the probability that **some** test gets all but $`\theta N`$ interior answers right is at most

```math
        2^{a+b+\log_2 L-(1-H_2(\theta))N},                       \qquad (13)
```

where $`H_2`$ is binary entropy. Each profile covers at most $`\sum_{j\le\theta N}\binom Nj\le 2^{NH_2(\theta)}`$ interior strings. For positive $`\theta`$ this follows by weighting the terms with $`\theta^j(1-\theta)^{N-j}\ge2^{-NH_2(\theta)}`$, and at zero each ball is a singleton. Union bound gives (13). The lifts and embedding are fixed before the fair choices. The loss, prior face and all witnesses may depend on every choice. This is an error fraction in the answers, with exact zero testing.

On **any** hypothetical sequence with $`a+b=o(D^{3/2})`$ the exponent in (13) is $`-\Omega(n^3)`$ at every fixed $`\theta\lt1/2`$. This is where the subcubic premise enters. It remains so for a menu of $`2^{o(n^3)}`$ fixed pairs or embeddings by another union bound. The argument applies unchanged to every redesign, to entirely separate lists of rows and to the [padding test](https://github.com/amcnamara/research-complexity/blob/9a6915411e271543cc4797fdfd0969ec83aba1d9/programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) with bodies $`Q_0+(C_n+Q_0)`$ and $`2(C_n+Q_0)`$, using the new physical count.

For $`g`$ tests with separate existential witnesses and a fixed rule combining their answer strings, the log count is at most $`g(a+b+\log_2 L)`$. For conjunction with the boundary required, every test individually accepts it, giving $`g(a+b)`$ instead. Simultaneous equalities on **one witness per atom** pay once by (10). Allowing an arbitrary test-dependent choice between zero and positive preimages at a disjoint atom would lose the deterministic answer used in this argument.

## Consequence and first gap

The [overlapping deletions](https://github.com/amcnamara/research-complexity/blob/da4b188c5d52262e3e7399b5fb25710026ada755/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/overlapping-bases/common.md) retain whole blocks across many faces. Repeated survival of the same rows certifies no independent choices in (12). Here even genuine local masks on a single face cannot be combined into a single exposure. The boundary obstruction rules out this implication for every choice of addition, translation and lift.

To use the direct sum against an arbitrary subcubic pair one would still need to **force** simultaneous lift faces as in (11) on enough tuples. For example, a success probability $`2^{-o(n^3)}`$ in the experiment of (13) would contradict that budget. Separate successes at each selector pair give no such probability. The support identity guarantees the local choices. Its true face tests fail already on the eight corners. No implication from small total cost to the required joint hidden choices has been proved. The unrestricted decision and the possibility of a different lower-bound argument remain open.

## Prior comparisons and verification

[Fiorini, Kaibel, Pashkovich and Theis, v2 of 9 July 2012, p. 17, Proposition 5.2](https://arxiv.org/pdf/1111.0444v2#page=17) relate the logarithm of the face count to the rectangle covering number. The [earlier review, §§2 and 4](https://github.com/amcnamara/research-complexity/blob/7995a80a3cfed3df6e40979c78ce22c4dbd83a79/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) records the physical tight-row argument for exposed preimages and a bound for binary hulls. A complication here is that compatibility can impose many additional inequalities for free in the test. Recording the minimal target face in (10) permits extrapolation **inside** compatibility and recovers all favorable witnesses there. Identity (9) removes the target face cost entirely for anchored tests. The face-count argument and tight-row description are standard. The question here is which lift-face projections are necessary for independent tests on the same summand pair. The cancellation is the same three-index relation as the local exchange in [the mixture proof](mixtures.md#sources-and-checks).

In addition to the [shared-index and literature comparisons](independence.md#comparisons-and-coverage), I checked the primary preprint and local academic graph citations and references for arXiv 1111.0444 and [DOI 10.1016/j.disc.2012.09.015](https://doi.org/10.1016/j.disc.2012.09.015) at the same snapshot dates. S2AG returned no outgoing references for these seeds. Edition changes and priority remain unresolved. This is author verification.

[Witnesses.lean](Witnesses.lean) checks the cancellation for three arbitrary pair tables, existence of a common positive step for all physical rows given a positive target radius, the resulting zero-loss implication, the finite profile count assuming separation and recovery, and the common negative witness for a separable loss on a product. The five reports use only `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0. The geometry, production of the center and target radius, application of the count and error bound are hand proofs.

[Exact replay](check_witnesses.py) checks 441 instances of (9) through $`t=6`$ against 99,057 individual coordinates, with two unused bits. For $`t=2`$ it checks all 256 anchored profiles, including positive extrapolation from each hit mean away from every interior point, 2,048 steps in total. These finite checks address the target geometry only.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-amplify
python3 -B "$t/check_witnesses.py"
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Witnesses.lean"
)
node graph/github_math.cjs "$t/witnesses.md"
node --test graph/test_markdown_math.cjs
```
