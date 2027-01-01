# Independent check of the calibrated gap bounds

I checked the [pinned statement](https://github.com/amcnamara/research-complexity/blob/9ce143a83cf1eba80aa279286cc45846ba8f32cc/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-gap-stability/result.md#L5-L15) at `9ce143a83cf1eba80aa279286cc45846ba8f32cc`, including its [result record](https://github.com/amcnamara/research-complexity/blob/9ce143a83cf1eba80aa279286cc45846ba8f32cc/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/results/cv-gap-stability.json). All thirteen pinned files matched the recorded hashes. This review covers only the following three claims. Write $`D=n(n+1)/2`$, $`t=\lfloor n/2\rfloor`$, $`m=n-t`$ and $`d=tm`$.

| Claim | Verdict |
|---|---|
| For $`n\ge2`$, every real price $u$ satisfies $`\lvert h_R(u)-h_Q(u)-h_{C_n}(u)\rvert\le 2^{30}n\varepsilon\lVert u\rVert_2`$. | Confirmed |
| For fixed $`K\gt0`$, $`0\lt\gamma\le2`$ and $`\varepsilon\le K n^{-1-\gamma}`$, the positive lift needs $`b\ge(\gamma/2)d\log_2 n-O_K(n^2)`$ inequalities at all sufficiently large sizes. | Confirmed |
| For $`n\ge8`$ and $`\varepsilon\le2^{-31}n^{-5}`$, $`2^b\ge(m!)^t`$. | Confirmed |

**Hypotheses.** Use [the closed cones and anchors](https://github.com/amcnamara/research-complexity/blob/9ce143a83cf1eba80aa279286cc45846ba8f32cc/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-gap-stability/walls.md#L5-L38). For a binary word $i$, $`p_i`$ lists its singles and distinct pair products. Put $`h=h_{C_n}`$, $`f=h_R-h_Q`$ and $`F=f-h`$, using one fixed pair of nonempty compact polytopes for all signed real prices. For each $`i\ne j`$ let $`N_{ij}`$ consist of prices where $i$ maximizes and $j$ minimizes among the displayed words, including all ties. Assume

```math
\begin{aligned}
g_f(x,y)&=f(x)+f(y)-f(x+y),\\[0pt]
|g_f(x,y)|&\le\varepsilon(\|x\|+\|y\|) \qquad (x,y\in N_{ij}),\\[0pt]
f(e_a)&=1 \qquad\text{for all single and pair axes},\\[0pt]
g_f(s,v)&=0,\qquad g_f(-s,-v)=1,\qquad s=4e_{12}+e_1,\quad v=4e_{12}-e_1 .
\end{aligned}
```

Here $`\varepsilon\ge0`$ and norms are Euclidean unless marked. The same defect bound applies to $F$ because $h$ is linear on each cone. Both real affine lifts are charged, with free affine equations and possibly unbounded fibers. The lower bounds use only the $b$ inequalities for $R$. Each redesigned pair must satisfy these same hypotheses. No sum identity, diameter bound or common maximizer of $Q$ is used.

## Frozen test on the smallest display

Earlier checks exposed me to the model, prefix ties, active supports, facets and counts. The freeze records the five previous reviews and deferred reading. I used only the pinned parent here. My first test looked for independent perturbations on the cuts of the tetrahedron at $`n=2`$, with zero defect.

The four scores modulo constants uniquely specify a price. For a nonempty proper subset $S$ of labels let $`r_S`$ have scores $`\mathbf1_S`$ modulo constants. Abbreviate singleton and doubleton subscripts. Write $`a_i=f(r_i)`$, $`b_i=f(-r_i)`$ and $`x_{ij}=f(r_{ij})`$. For distinct $`i,j,k,l`$ all four prices in $`r_{ik}+r_{il}=r_i+(-r_j)`$ belong to $`N_{ij}`$. Thus $`x_{ik}+x_{il}=a_i+b_j`$.

Put $`S_i=\sum_{k\ne i}x_{ik}`$ and $`B=\sum_i b_i`$. Symmetry of $`x_{ij}=S_i-a_i-b_j`$ makes $`c=S_i-a_i+b_i`$ independent of $i$. Consequently $`x_{ij}=c-b_i-b_j`$ and $`a_i=2c-B-b_i`$. On every cut this gives

```math
f(r_S)=\alpha+\sum_{i\in S}\lambda_i,\qquad
\alpha=3c-2B,\qquad \lambda_i=B-c-b_i .
```

Equivalently the values agree with $`\sum_i\lambda_i p_i\cdot u+\alpha h(u)+\beta h(-u)`$ at $`u=r_S`$, where $`\beta=\alpha+\sum_i\lambda_i`$. Subtracting the score at the zero word accounts for the constant in the representative. Sorting the four scores expresses the price as a sum of nested upper cuts weighted by consecutive score differences. They share its two extremal labels, so exact additivity and positive homogeneity extend the agreement. The forward probe reads $`\beta`$ and the reverse probe reads $`\alpha`$. The axes then eliminate the linear term. This excludes extra exact cut freedom in the smallest case. The following estimates check stability independently of that exact calculation.

## Wall comparison and calibration

**A common linear estimate on each cone.** For [the local estimate](https://github.com/amcnamara/research-complexity/blob/9ce143a83cf1eba80aa279286cc45846ba8f32cc/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-gap-stability/walls.md#L32-L51) include bits one and two together with the at most three bits used by the tested price. The resulting space has at most fifteen coordinates and at least four labels. Extending a pair of distinct restricted labels by fixed outside bits preserves the entire restricted cone, since outside bits do not affect the scores. The restriction retains both probes.

For $`\varepsilon\gt0`$ take the graph of $f$ over the cone intersected with the unit ball. For a convex combination of at most 32 points, a binary tree of height five charges at most $`\varepsilon`$ per level. Indeed, each input norm is at most its subtree weight and the weights at a level sum to one. Every point of the compact convex hull uses at most 17 graph points by affine dependence in dimension at most 16. Thus each vertical fiber has length at most $`10\varepsilon`$. The hull and its upward translate by $`12\varepsilon`$ are strictly separable. The separating normal has positive vertical component when oriented toward the translate, by comparing corresponding points. The resulting affine graph lies between $f$ and $`f+12\varepsilon`$. Subtracting the value at zero subtracts a deviation in the same interval. Scaling gives a single vector $`d_{ij}`$ with error at most $`12\varepsilon\|x\|`$ on the whole cone. At zero defect the final estimate holds for every positive tolerance and thus in the limit.

**Testing both sides of a wall.** In [the three-label comparison](https://github.com/amcnamara/research-complexity/blob/9ce143a83cf1eba80aa279286cc45846ba8f32cc/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-gap-stability/walls.md#L53-L86) set $`P=p_i-p_k`$. Choose a distinguishing singleton $b$ and a second bit separating the two labels of $`i,k,j`$ that agree there. For coordinate $a$ the tangent $`z=e_a-(P_a/P_b)e_b`$ has $`P\cdot z=0`$, score range at most two and norm at most two. Keep the square and the bits used by $a$.

The prescribed square scores $`0,0,-14,-7`$ separate the top pair, bottom and unused corner. For each of at most two further bits, interpolate the signed mismatch penalties from the three occupied corners affinely in the square bits. At each fixed value of that bit the missing corner is a signed sum of three values of magnitude at most one. Its total score therefore stays in $`[-13,-1]`$. At occupied corners each wrong bit moves one unit away from the designated end. Bits discarded by the test remain free even under the tangent perturbation.

The original square contributes at most 14 per singleton and 21 on the pair. Each square direction has an edge with both ends occupied, so the affine correction to its singleton coefficient is at most four in magnitude. This correction contributes nothing to the square pair. Each remaining bit contributes a singleton bounded by three and two mixed coefficients bounded by two. The resulting vector $w$ has squared norm at most $`2(18)^2+21^2+2(3^2+2\cdot2^2)=1123\lt34^2`$. Both $`w\pm z/2`$ preserve the required extrema, even if a unit margin closes. They have norm at most 35. Subtracting both comparisons on the common wall costs at most $`4\cdot12\cdot35\varepsilon\le A=2^{11}\varepsilon`$. Using the same $b$ in every coordinate and taking slope $`(d_{ij}-d_{kj})_b/P_b`$ thus bounds the coordinatewise residual of $`d_{ij}-d_{kj}`$ from a multiple of $`p_i-p_k`$ by $A$. Reversing the wall prices gives the row comparison along $`p_l-p_j`$ for $`d_{ij}-d_{il}`$.

**Consistency of the slopes.** I checked [the propagation](https://github.com/amcnamara/research-complexity/blob/9ce143a83cf1eba80aa279286cc45846ba8f32cc/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-gap-stability/walls.md#L88-L109) also with only four labels. Two distinct unoriented chords cannot be parallel. After orienting them consistently, changed singles determine their own endpoint values and a product with a changed bit recovers any unchanged bit. A nonzero minor therefore has absolute value at least one. A combination of two such chords bounded by $L$ in maximum norm has each coefficient bounded by $`2L`$.

Triangle differences cost $`3A`$ before the minor estimate, hence at most $`6A`$ between adjacent slopes and $`12A`$ within a column. On four distinct labels a rectangle costs $`4A`$, hence $`8A`$ between slopes on a shared edge. For two columns there are always two remaining rows to use. Thus column slopes have diameter at most $`32A`$, as do row slopes. With their two midranges $`\alpha,\beta`$, the residual $`d_{ij}-\alpha p_i+\beta p_j`$ changes by at most $`17A`$ per edge in maximum norm. A row avoiding both column labels gives paths of length at most three. Taking coordinatewise midranges gives a common vector $`w_0`$ with error at most $`26A`$. Since $`12\varepsilon+26A\le E=2^{16}\varepsilon`$, the model $`w_0\cdot x+\alpha h(x)+\beta h(-x)`$ approximates $f$ to $`E\|x\|_1`$.

The scores give support triples $`(5,3,8)`$ and $`(0,1,0)`$ at the forward and reverse probes and their sums. The one-norms total 18 in each orientation. Thus $`|\beta|,|\alpha-1|\le18E`$, and $`|(w_0)_a|\le19E`$ by the positive axes. Since the target supports in both signs are at most $`\|x\|_1`$, the local error is at most $`56E\|x\|_1\le224E\|x\|\le H\varepsilon\|x\|`$ with $`H=2^{24}`$.

## Global norm accounting

I checked [the two sums](https://github.com/amcnamara/research-complexity/blob/9ce143a83cf1eba80aa279286cc45846ba8f32cc/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-gap-stability/stability.md#L13-L62) for an arbitrary vector $y$, including $y$ outside the comparison cone $N$. Choose a distinguishing bit for each coordinate $a$. In the score $`d_j+l(3-d_i-d_j)`$, $l$ is the chosen bit or its complement, equal to one at the top. The Hamming distances to $i$ and $j$ use only the other bits of $a$. Their sizes are at most two. The top and bottom ties fix the bits of $a$, and all strict losses are at least one. Thus the constant-free vector $`B_a`$ and both $`B_a\pm e_a`$ lie in $N$. The pivot coefficient has magnitude at most three, the two other singles at most one each and the two interactions at most two each. Thus $`\|B_a\|^2\le9+2+8=19`$ and all three norms are below six. Write

```math
Y^-=\sum_a |y_a|B_a,\qquad
Y^+=\sum_a |y_a|(B_a+\mathrm{sgn}(y_a)e_a),\qquad
y=Y^+-Y^- .
```

All summands lie in $N$. The defect hypothesis is applied only to additions in $N$. Each sum has norm at most $`6\|y\|_1`$. Each leaf uses at most three bits. A balanced tree of depth $`J=\lceil\log_2 D\rceil\le8n^{1/4}`$ gives $`|F(Y^\pm)|\le6(H+J)\varepsilon\|y\|_1`$, since the total of input norms at each level never exceeds the sum at the leaves. The depth bound follows from $`D\le n^2`$ and $`\ln n\le(4/\mathrm e)n^{1/4}`$.

With $`h_0\ge\sqrt n`$ distinguishing bits, distribute the pivots with multiplicity at most $`\lceil D/h_0\rceil`$. Each bit occurs in $n$ original coordinates, counting its single and its pairs. Each term therefore meets at most $`3(n+\lceil D/h_0\rceil-1)`$ others in bit positions. Greedy coloring uses $`q\le\min(D,10n^{3/2})`$ nonempty groups with orthogonal supports inside each group.

* For $r$ leaves of a group let $`b_0`$ be the Euclidean norm of the corresponding entries of $y$. Pad to a power of two $`M\lt2r`$. Orthogonality bounds the sum of squared input norms at any level by $`36b_0^2`$. The total defect costs at most $`6\varepsilon b_0\sqrt M/(1-1/\sqrt2)\le30\varepsilon b_0\sqrt r`$. Summing by Cauchy–Schwarz costs at most $`30\varepsilon\sqrt D\|y\|`$.
* The group sums have total norm at most $`6\sqrt q\|y\|\le20n^{3/4}\|y\|`$. Their balanced addition costs at most $`160n\varepsilon\|y\|`$. With the leaf values this gives $`|F(Y^\pm)|\le(6H+190)n\varepsilon\|y\|`$.

**Changing cones at a tie.** In [the few-bit case](https://github.com/amcnamara/research-complexity/blob/9ce143a83cf1eba80aa279286cc45846ba8f32cc/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-gap-stability/stability.md#L64-L97) take unit $u$ in $N$. Substitute the shared values of $`\max(0,\lceil\sqrt n\rceil-h_0)`$ common bits into its score, dropping constants. Since $`h_0\ge1`$ this uses fewer than $`\sqrt n`$ bits. The resulting $z$ retains both extrema in $N$. The substituted positions are absent, so $z$ also belongs to a cone $`N'`$ with at least $`\sqrt n`$ distinguishing bits. At most $`n^{3/2}`$ entries are removed, each contributing at most its magnitude to a surviving single. Hence $`r=z-u`$ satisfies $`\|r\|_1\le2n^{3/4}`$ and $`\|z\|\le3n`$.

In $`N'`$ represent $u,r$ by $`U^\pm,T^\pm`$ respectively. In $N$ represent $r$ by $`W^\pm`$. The two identities are

```math
z+U^-+T^-=U^++T^+,\qquad u+W^+=z+W^- .
```

The first uses only prices in $`N'`$, the second only prices in $N$. In particular $u$ need not be in $`N'`$. Each $U$ norm is at most $`6n`$ and each $T$ or $W$ norm at most $`12n^{3/4}`$. Twice the sum of the five norms in the first identity costs at most $`78n\varepsilon`$ in defects, the four norms on return at most $`28n\varepsilon`$. The stronger group estimate applies to both $U$ terms and the depth estimate gives $`12(H+8)n\varepsilon`$ for each of the four remaining terms. The coefficient of $`n\varepsilon`$ is at most

```math
2(6H+190)+48(H+8)+78+28=60H+870\le2^{30}.
```

Every direction has a pair of distinct extremal labels, allowing arbitrary distinct choices for a constant score. Homogeneity gives the stated estimate for every $u$.

## Centering the error before counting

In the [price box](https://github.com/amcnamara/research-complexity/blob/9ce143a83cf1eba80aa279286cc45846ba8f32cc/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-gap-stability/faces.md#L33-L44), take $`X\in[-2m,0]^{t\times m}`$, $`P=m^2+1`$. For a selector set $I$ and payload set $S$ the score of $`u(X)`$ is

```math
P-P(|I|-1)^2+|S|^2+\sum_{i\in I,j\in S}X_{ij}.
```

The constant cancels. The selector coefficients are $P$ and $`-2P`$, the payload coefficients one and two. Let $w$ be the selector part alone. To check [centering](https://github.com/amcnamara/research-complexity/blob/9ce143a83cf1eba80aa279286cc45846ba8f32cc/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-gap-stability/centered.md#L29-L48), hold the payload fixed. All selectors give a strictly lower score than any proper subset since $`(t-1)^2\gt(k-1)^2`$ for $`0\le k\lt t`$ and the mixed entries are nonpositive. A top label has exactly one selector since all other counts give at most $`m^2`$ and a single selector with empty payload gives $P$. Both extrema are compatible with $w$. They differ on at least $`t-1\ge\sqrt n`$ positions for $`n\ge8`$. This holds directly at eight and with equality at nine, and $`(n-3)/2\ge\sqrt n`$ thereafter.

The pair may vary across the box. The price $w$ stays fixed. Write $`r=u(X)-w`$. Both prices have norms at most $`2n^3`$, and the remaining entries give $`\|r\|\le2n^2`$, $`\|r\|_1\le2n^3`$. Apply the group estimate to $r$ in the common cone, with sums $`T^\pm`$ of norm at most $`12n^3`$. The equality $`u(X)+T^-=w+T^+`$ therefore gives

```math
|F(u(X))-F(w)|\le[4(6H+190)+28]n^3\varepsilon
\le\delta=2^{29}n^3\varepsilon .
```

The improvement over using the global estimate directly depends on applying the stronger sum bound to the difference. There is no assumption that $`F(w)`$ is small.

## Can different orders use the same positive face?

For an array $`\pi`$ of $t$ permutations set $`X^\pi_{ij}=1-2\pi_i(j)`$ with positions starting at one. At $`u^\pi=u(X^\pi)`$ the first $k$ odd numbers sum to $`k^2`$. Thus each single selector with any prefix gives price $P$, which is the target maximum by the same inequality for any other $k$ positions. Write $`L=t(m+1)`$ and let $`c_\pi`$ be the mean of these $L$ displayed labels.

**Choosing a price.** For [the averaging step](https://github.com/amcnamara/research-complexity/blob/9ce143a83cf1eba80aa279286cc45846ba8f32cc/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-gap-stability/faces.md#L46-L66) choose a vertex of $R$ winning at $`u^\pi`$ and intersect its closed maximizing region in $X$ with the box. This bounded polytope contains $`X^\pi`$ even if the region is lower dimensional. Express $`X^\pi`$ as a convex combination of its vertices. Write brackets for the corresponding average over their prices $u$. By affinity of $`h_R`$ there and $`u^\pi\cdot c_\pi=h(u^\pi)`$,

```math
\langle h(u)-u\cdot c_\pi\rangle
=F(u^\pi)-\langle F(u)\rangle
-\big(\langle h_Q(u)\rangle-h_Q(u^\pi)\big)
\le2\delta .
```

Convexity gives the required sign even if $Q$ changes maximizers. The common constant $`F(w)`$ cancels exactly. Thus some vertex has total deficit at most $`2\delta L`$ over all the prefixes. The estimate uses the selected price. It requires no preservation of the target ties by $R$ at the original price.

**Identifying the price.** Record the whole exposed face of $R$ at the selected vertex and the lower, upper or interior status of every box coordinate. If another selected vertex has the same record, the first chosen winning vertex of $R$ belongs to that face at both prices. All tight comparisons against it and all tight box inequalities agree. A nonzero difference would permit a small movement in both signs at the first vertex, since all other finitely many inequalities are strict. This contradicts extremality even if the original winning vertices differed.

There are at most $`2^b`$ possible faces. In the preimage of each exposed face average points witnessing slack in every inequality that is sometimes strict there. If there are none take any preimage. A feasible point outside the preimage satisfying all the universally tight rows would permit continuation from it a short distance past that average. This would keep the equations and inequalities feasible and strictly improve the exposing score. Thus the set of tight rows identifies the preimage and hence the visible face. This argument tolerates unbounded fibers.

**Finite threshold.** At $`\varepsilon\le2^{-31}n^{-5}`$ we have $`2\delta L\le L/(2n^2)\le1/2`$. All deficits are nonnegative. The earlier deficit minus the later one across a prefix step adding $j$ is $`X_{ij}-X^\pi_{ij}`$. Its magnitude is at most one half. Each odd entry of $`X^\pi`$ is at least one from the boundary and two from any different odd value. All statuses are interior, and two distinct arrays cannot use the same selected price. This gives the [face-only count](https://github.com/amcnamara/research-complexity/blob/9ce143a83cf1eba80aa279286cc45846ba8f32cc/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-gap-stability/faces.md#L68) $`2^b\ge(m!)^t`$.

**Larger tolerance.** For [a collision](https://github.com/amcnamara/research-complexity/blob/9ce143a83cf1eba80aa279286cc45846ba8f32cc/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-gap-stability/faces.md#L70-L99) compare two arrays $`\pi,\sigma`$ with the same record, hence the same price. For their prefixes $A,B$ of length $k$ at row $i$ put $`r_{ik}=|A\setminus B|=|B\setminus A|`$. The combined score of the union and intersection minus the two prefix scores is $`2r_{ik}^2`$ because the mixed terms cancel. Both are allowed competitors. Summing against the two arrays' loss bounds gives $`\sum r_{ik}^2\le2\delta L`$. Counting the lengths separating each payload's two positions yields

```math
\sum_{i,j}|\pi_i(j)-\sigma_i(j)|=2\sum_{i,k}r_{ik}
\le 2L\sqrt{2\delta}\le4d\sqrt{2\delta}.
```

From a fixed array at that record, displacement vectors identify the others. Counting signs and nonnegative integer magnitudes with a slack entry gives at most $`2^d\binom{d+\lfloor4d\sqrt{2\delta}\rfloor}{d}\le[2\mathrm e(1+4\sqrt{2\delta})]^d`$ choices. There are at most $`3^d2^b`$ records. For $`\varepsilon\le K n^{-1-\gamma}`$ and $`0\lt\gamma\le2`$, we have $`1+4\sqrt{2\delta}\le(1+2^{17}\sqrt K)n^{1-\gamma/2}`$, including the endpoint $`\gamma=2`$. Using $`m!\ge(m/\mathrm e)^m`$ and $`m\ge n/2`$ gives

```math
b\ge(\gamma/2)d\log_2 n-d\log_2\!\big(12\mathrm e^2(1+2^{17}\sqrt K)\big).
```

This supplies the [claimed remainder](https://github.com/amcnamara/research-complexity/blob/9ce143a83cf1eba80aa279286cc45846ba8f32cc/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-gap-stability/centered.md#L10-L25) uniformly in the given range of $`\gamma`$.

## Formal coverage and limits

I replayed twelve declarations using Lean 4.19.0. [Walls](https://github.com/amcnamara/research-complexity/blob/9ce143a83cf1eba80aa279286cc45846ba8f32cc/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-gap-stability/Walls.lean) checks the minor bound, subtraction at the two wall endpoints and probe error. [Sums](https://github.com/amcnamara/research-complexity/blob/9ce143a83cf1eba80aa279286cc45846ba8f32cc/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-gap-stability/Sums.lean) checks the orthogonal tree estimate and scalar transport between two domains. [Faces](https://github.com/amcnamara/research-complexity/blob/9ce143a83cf1eba80aa279286cc45846ba8f32cc/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-gap-stability/Faces.lean) checks the averaging implication, adjacent deficits, the collision inequality and its sum. In [Centered](https://github.com/amcnamara/research-complexity/blob/9ce143a83cf1eba80aa279286cc45846ba8f32cc/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-gap-stability/Centered.lean) I used the selector comparison, the two-addition bound and the weighted cancellation inequality with the reflected term set to zero. Only the following scoped sources were passed to Lean, from the checkout root.

```sh
set -eo pipefail
rev=9ce143a83cf1eba80aa279286cc45846ba8f32cc
dir=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-gap-stability
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" --version
for file in Walls Sums Faces; do
  git show "${rev}:${dir}/${file}.lean" | "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
done
git show "${rev}:${dir}/Centered.lean" | sed -n '1,20p;27,50p;52,55p' | "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
```

All passed with only `propext`, `Classical.choice` and `Quot.sound` reported as axioms. The geometry, choice of cones and walls, norm and dimension bounds, realization of the average, identification and count of records, and final rates were checked by hand. No linked proof or external lower bound was needed. This verdict does not address sharpness, other calibration regimes, controls or priority.
