# Checking the two visible displacement bounds

I checked the [two displacement statements](https://github.com/amcnamara/research-complexity/blob/1dd24d565bde8840eb8bd3f355a79e7b62126ea0/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-winning-faces/result.md#L5-L9) at `1dd24d565bde8840eb8bd3f355a79e7b62126ea0`. The complete pin, including its [result record](https://github.com/amcnamara/research-complexity/blob/1dd24d565bde8840eb8bd3f355a79e7b62126ea0/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/results/cv-winning-faces.json), matched all six recorded hashes. Both [slack restrictions](https://github.com/amcnamara/research-complexity/blob/1dd24d565bde8840eb8bd3f355a79e7b62126ea0/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-winning-faces/projection.md#L64-L71) are hypotheses here.

| Input test | Verdict |
|---|---|
| All binary words, with the prefix slack on a subcube of $`m\ge cn`$ free bits for fixed $`0\lt c\le1`$ | **Confirmed.** $`\dim S=\Omega_c(D)`$ at all sufficiently large sizes, uniformly over extensions of that slack. |
| Just the subcube with the two-level slack on $k$ free bits, $`k\ge9`$ and $`3\mid k`$ | **Confirmed.** $`\dim S\ge k-3`$. |

Write $`p(x)`$ for the singles and distinct pair products, $`C=C_n`$ for their hull and $`D=n(n+1)/2`$. Use one exact $`R=C+Q`$ for all signed prices and all ties, with nonempty compact polytope images. Both real affine lifts count, with free equations and possibly unbounded fibers. No size bound enters. Fix the price $u$ with target facet $`F=C^u`$ and put $`B=Q^u`$. Require $`(p(x)+q+S)\cap R^u\ne\varnothing`$ for every tested word $x$ and every vertex $q$ of $B$. The visible linear space $S$ is fixed for these pairs and may change with the price or the presentation. Both the displacement and its destination may depend on the pair.

The freeze records seven earlier reviews, including exposure to these slack families and the facet construction. I used only this pin to assess the two implications.

## First adverse test and cancellation

At the top edge of the square $`[0,1]^2`$ take $`Q=[0,e_1]`$, $`u=e_2`$ and $`S=\mathbb R(1,1)`$. Here $`B=Q`$ and $`R^u=[0,2]\times\{1\}`$. For $`q=0`$ every input $`(x_1,x_2)`$ in the square can reach that face by adding $`(1-x_2)(1,1)`$. But $`(1,0)+e_1`$ would have to reach $`(3,1)`$. The quotient coordinate $`x_1-x_2`$ shows the problem. The square projects to $`[-1,1]`$ and its top edge to $`[-1,0]`$. The added segment hides the difference for just the first endpoint.

For [the actual quantifiers](https://github.com/amcnamara/research-complexity/blob/1dd24d565bde8840eb8bd3f355a79e7b62126ea0/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-winning-faces/projection.md#L5-L23), the full ambient destination face is $`R^u=F+B`$. Fix any tested word $x$. For any linear functional $w$ annihilating $S$, take a vertex $q$ maximizing $w$ on $B$. The move hypothesis gives $`y\in F`$ and $`q'\in B`$ with $`p(x)+q-y-q'\in S`$. Hence

```math
w(p(x))+h_B(w)=w(y)+w(q')\le h_F(w)+h_B(w).
```

The finite common term cancels even when both destination points change with $w$. Separation in the quotient by $S$ now gives $`p(x)\in F+S`$, since the image of $F$ is compact convex. Thus for each tested word there is $`y_x\in F`$ with $`p(x)-y_x\in S`$. Conversely $`y_x+q`$ works for every $`q\in B`$. In the quotient, the convex hull of the tested images therefore lies in the facet image. For the full test the reverse inclusion follows from $`F\subseteq C`$.

## Full test with the prefix restriction

**Outside the given subcube.** In [the chain argument](https://github.com/amcnamara/research-complexity/blob/1dd24d565bde8840eb8bd3f355a79e7b62126ea0/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-winning-faces/projection.md#L73-L87) normalize the slack by the given positive factor. On the prescribed slice it equals

```math
\sum_{i=1}^m(2\pi(i)-1)a_i-\left(\sum_{i=1}^m a_i\right)^2 .
```

The alternating difference in any two free bits is $`-2`$. Globally the slack is multilinear of degree at most two on binary words. No other bit can change that pair coefficient. With any outside assignment $w$ and free support $I$ the slack therefore takes the form $`g_w(I)=c_w+\sum_{i\in I}\ell_{wi}-2\binom{|I|}{2}`$. Its nonnegativity holds on every word. For two tight sets $I,J$ with the same $w$,

```math
0\ge g_w(I)+g_w(J)-g_w(I\cup J)-g_w(I\cap J)
=2|I\setminus J|\,|J\setminus I|.
```

Thus these sets are nested. Each outside assignment contributes at most $`m+1`$ tight words, though its chain may change. The set $Y$ of **all** tight words has size at most $`(m+1)2^{n-m}`$. No restriction to the original chain or slice is imposed on destinations.

**Mixtures and isotropy.** For [the dimension estimate](https://github.com/amcnamara/research-complexity/blob/1dd24d565bde8840eb8bd3f355a79e7b62126ea0/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-winning-faces/projection.md#L25-L62), put $`s_0=1`$, $`s_i=2x_i-1`$ and $`v(x)=(s_i s_j)_{0\le i\lt j\le n}`$. This affine change is invertible since the signed singles have leading coefficient two and the signed pairs have coefficient four on their own products. Its linear part sends $S$ to a space $L$ of the same dimension. The whole facet is the convex hull of its tight word displays. For each tested word the preceding cancellation thus gives

```math
a=v(x)-z\in L,\qquad z\in\mathrm{conv}\{v(y):y\in Y\}.
```

All signed displays have squared norm $D$. For Hamming distance $d$ exactly $`d(n+1-d)`$ pairs cross the changed signs, so the squared distance of the displays is $`4d(n+1-d)`$. Let $`b_x\ge0`$ be a lower bound for $`d(n+1-d)`$ against every tight word. Squared distance to a mixture can decrease. Writing $`v=v(x)`$, equal norms give $`\langle v,v-v(y)\rangle\ge2b_x`$ for every $y$ in $Y$. This linear inequality survives averaging. Also $`\|z\|\le\|v\|`$, so

```math
2b_x\le\langle v,a\rangle,\qquad
\|a\|^2\le2\langle v,a\rangle .
```

Let $P$ project orthogonally onto $L$. By Cauchy–Schwarz,

```math
\langle v,a\rangle^2=\langle Pv,a\rangle^2
\le 2\|Pv\|^2\langle v,a\rangle .
```

If the inner product vanishes then $`b_x=0`$. Otherwise division gives $`\|Pv\|^2\ge b_x`$. Under the uniform average over **all** binary words, each coordinate of $v$ is a distinct nonempty product of one or two independent signs. Each product of unequal coordinates contains a sign to the first power, so its mean is zero. The diagonal second moments are one. Summing the squared correlations against an orthonormal basis of $L$ yields $`\dim S=\mathbb E\|Pv(x)\|^2\ge\mathbb E b_x`$. There is no linearity requirement on the choices of mixtures.

**Both tails.** [The upper tail](https://github.com/amcnamara/research-complexity/blob/1dd24d565bde8840eb8bd3f355a79e7b62126ea0/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-winning-faces/projection.md#L89-L101) matters because a complemented word changes only the anchored sign coordinates. For $`0\lt\delta\lt1/2`$ let $`r=\lfloor\delta n\rfloor`$. Delete the radius $r$ Hamming balls about each tight word and its bitwise complement. The fraction deleted is at most

```math
\eta=2(m+1)2^{-m}\sum_{j=0}^{r}\binom nj .
```

Every survivor has $`\delta n\lt d\lt(1-\delta)n`$ against every tight word. Indeed its distances to a word and the complement are $d$ and $`n-d`$, both at least $`r+1`$. Then $`d(n+1-d)\ge d(n-d)\ge\delta(1-\delta)n^2`$. Take that last value for $`b_x`$ on survivors and zero elsewhere.

For an explicit uniform choice let $`t=2^{c/4}-1`$ and $`\delta=\min\{1/4,c/(4\log_2(1/t))\}`$. Since $`0\lt t\lt1`$, the binomial sum is at most $`t^{-r}(1+t)^n`$. Thus $`\eta\le2(n+1)2^{-cn/2}`$. Once this is at most one half,

```math
\dim S\ge(1-\eta)\delta(1-\delta)n^2
\ge\tfrac12\delta(1-\delta)D .
```

The constant and size threshold depend only on $c$. This is conditional on the prescribed restriction, with no existence assertion for particular subcube sizes.

## Restricted test with the two-level slack

The restricted list has no assumed isotropy. I first tested $`k=9`$ with the three counted bits zero. The slack is then twice its positive factor for every choice of the other six signs. A winner may change any fixed bit, including one outside the nine. The following [orthant argument](https://github.com/amcnamara/research-complexity/blob/1dd24d565bde8840eb8bd3f355a79e7b62126ea0/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-winning-faces/projection.md#L103-L115) handles those changes.

For general $k$ the slack on the tested subcube is a positive multiple of $`(|A\cap U|-1)(|A\cap U|-2)`$, where $U$ is the support among the free bits. With $`|A|=k/3\ge3`$, fix three counted bits to one. Each completion loses because $`|A\cap U|\ge3`$. Even if $A$ were allowed to name fewer than three free positions, fixing those to zero and fixing additional free bits to reach three would give $`|A\cap U|=0`$ throughout. This leaves a fully tested losing subcube with $`k-3`$ free positions $J$. Let $I$ be the remaining positions **including the anchor zero**, with fixed signs $`\sigma_i`$. Define a linear map on signed coordinates, with symmetric indexing, by

```math
T_j(v)=\sum_{i\in I}\sigma_i v_{ij}\qquad(j\in J).
```

For each input on this smaller cube, $`T_j(v(x))=|I|s_j(x)`$. Any tight word $y$ differs on at least one fixed position, since the whole subcube loses. It also agrees at zero. Thus the number of mismatches on $I$ lies between one and $`|I|-1`$, giving

```math
|T_j(v(y))|=\left|\sum_{i\in I}\sigma_i s_i(y)\right|
\le |I|-2 .
```

The same bound holds on every mixture $z$ of ambient winners. Therefore $`s_j(x)T_j(v(x)-z)\ge2`$ simultaneously for all $j$ in $J$. This also gives a strict margin for all six free signs in the initial test. For each input take a mixture supplied by cancellation. Its difference from the input in signed coordinates belongs to $L$ because the affine offset cancels. As the free signs vary, the linear space $`T(L)`$ meets every open orthant. If a nonzero functional vanished on it, the orthant agreeing with each nonzero coefficient of that functional would give strictly positive values. This contradiction proves $`\dim S=\dim L\ge|J|=k-3`$. No untested input is needed.

## Verification boundary

I replayed [Shadow.lean](https://github.com/amcnamara/research-complexity/blob/1dd24d565bde8840eb8bd3f355a79e7b62126ea0/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-winning-faces/Shadow.lean) with Lean 4.19.0. The three declarations passed with only `propext`, `Classical.choice` and `Quot.sound` as reported axioms.

* `cancelSupport` checks the functional inequality given a maximizing point in $B$ and moves for all points of $B$. The extension from vertices follows by convex combinations of their destinations and linearity of $S$. The direct proof above needs just the maximizing vertex for each functional.
* `pointBound` checks the mixture bound from equal norms, distances and convex hull membership. `dimensionBound` sums it under the isotropy hypothesis.

The quotient separation, signed coordinates, isotropy, chain count, two tails and losing subcube argument were checked by hand. No external comparison or construction of the facet extensions is needed. This verdict excludes paying rows, controls, later work and priority.

Replay from the checkout root uses the immutable file.

```sh
set -eo pipefail
rev=1dd24d565bde8840eb8bd3f355a79e7b62126ea0
file=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-winning-faces/Shadow.lean
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
"$HOME/.elan/bin/lean" --version
git show "${rev}:${file}" | "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin
```
