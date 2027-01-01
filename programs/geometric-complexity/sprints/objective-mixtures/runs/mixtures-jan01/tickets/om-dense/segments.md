# One dense section pays every two-mask segment

DENSE · author candidate · [model](../../../../MODEL.md) at `8260d9f6d8e0fdb95caf9871c93a1034d85aece1`. Let $`d=\binom k2`$, $`k=3r`$, $`r=\lfloor n/12\rfloor\ge8`$. For every $n$ in this range there is one body $Q$ with the following costs.

| Test on the same body | Bound |
|---|---|
| Inequalities in the displayed lift | $`10k+3d`$ |
| Branchwidth on all changes of its slacks | $`\Omega(d)`$ |
| Dimension invisible to all pure prices | at most $6k$ |
| Joint nonnegative width on **all** mixtures supported on at most two masks | at most $`4+26k+18d`$ |
| Joint width on the full simplex | at least $`2^{\Omega(n/\log n)}`$ and at most $`10k+3d+\binom kr`$ |

The segment upper bound keeps one dictionary on the union of the segments, their continuum of weights, **all** words and all vertices, including losing ones. The full-simplex lower bound uses [the hidden-width argument](directions.md) at `839bf9d0ffee6cdb042a145ee883d67cd28ac92b`. Thus testing only pairwise mixing cannot give even a superlinear bound in $D$ after redesign. This particular dense section fails on the full table. The unrestricted minimum remains open.

## A single lift

Write $a_i$ for the bit of label $i$ in a pure mask. In this note $p_i$ denotes its probability under the mixture. Use two positive weights on a mask,

```math
 W_0(a)=1,\qquad W_1(a)=1+\sum_{i=1}^k 2^{i-1-k}a_i .
```

The second is less than two and separates distinct masks by at least $`2^{-k}`$. Use the row readings

```math
 D_i^j=\mathbb E[(2a_i-1)W_j(a)]\quad(j=0,1),\qquad
 c_{il}=\mathbb E[a_i+a_l-3a_i a_l]\quad(i\lt l).
```

Fix a real $d$ by $d$ matrix $C$ with positive entries at most $`1.01/d`$, every row sum one and every square minor nonzero. For example take $`1/(200d+i+j)`$ and normalize each row by its sum. The ratio within one row is less than $1.01$. A dependence on any $h$ chosen columns vanishing on $h$ rows would give a sum of simple fractions with numerator of degree below $h$ having $h$ distinct roots. Clearing the denominators and evaluating at each pole forces all coefficients zero. Let $`\tau_e=\sum_j C_{je}`$, using the same fixed ordering of the $d$ pairs throughout.

Use $`y^0,y^1,u,v\in[0,1]^k`$, $`z\in[0,1]^d`$ and

```math
 0\le h_i\le R=\frac{1+\sum_l(u_l+v_l)}{2k},\qquad
 Cz\le \left(\frac34+\frac{\sum_i y_i^0}{16k}\right)\mathbf 1 .
 \qquad (1)
```

There is no extra unit bound on $h$. This couples the pair coordinates in one section. Put $`K=k\,2^{k+4}`$. The score defining its affine image $Q$ is

```math
 K\left[\sum_{i,j} D_i^j y_i^j+
   \sum_i\big(p_i u_i+(1-p_i)v_i+(2p_i-1)h_i-p_i R\big)\right]
    +\sum_e \tau_e c_e z_e .
 \qquad (2)
```

Indeed at a pure mask (2) is a quadratic in its bits, with coefficients affine in the lift variables. Place the negative of its constant at coordinate $t$, its singles at $`t v_i`$, and the negatives of its pairs at $`v_i v_l`$, setting the other moment coordinates to zero. Here the coordinate labels refer to the original model. Then $`u_A(q)`$ is exactly (2) at every mask and averaging gives every mixture. The lift is bounded and has nonempty interior by taking all variables positive and small. The stated cost counts each interval bound and each coupled inequality once.

### The width is real, but most of it is visible

On a tree of the displayed slacks, mark the lower bounds of $z$ and the rows of $C$. Some edge has at least $`2d/3`$ marked leaves on each side, by taking a vertex with all incident components of marked mass at most half and the largest such component. Restricted to $z$ changes, any $d$ marked rows are independent by the minor property. Thus for $j$ marks on one side the two row spans have dimensions at least $`\min(j,d)`$ and $`\min(2d-j,d)`$. The whole slack space has dimension $`d+5k`$. Rank-nullity gives the cut charge as the sum of the two ranks minus this dimension, at least $`2d/3-5k`$. This is a claim about the supplied lift.

The pair monomials on the layer are independent. In a vanishing linear combination compare masks exchanging $i$ and $j$. The differences of the incident coefficients sum to zero on all choices of $r-1$ other labels, hence are all equal by exchanges and all zero by summing. All pair coefficients are therefore equal, then zero. Modulo the span of singles, the $z$ readings give the pair monomials multiplied by $`-3\tau_e`$. They have rank at least $d-k$. Thus the invisible dimension is at most $6k$. The lower bound in the table follows from (3) of [the two-bank proof](directions.md#finite-charge).

The dense caps can all be essential. At the uniform distribution on masks each $`c_e=2/3-(r-1)/(3r-1)`$ is the same positive number. For any fixed $`y^0`$ the maximizing $z$ is uniquely the constant vector at the right side of (1), since the pair score is proportional to the sum of the cap left sides and $C$ is invertible. The uncut box would allow every entry one. With the other variables fixed, moving a single cap value slightly up while keeping all others equalities is possible within the box by invertibility. Thus none of the dense rows is redundant. Each pure mask leaves every pair outside the mask at zero bid and allow those coordinates to vary near zero even on the maximizing face.

## Actual support on the entire union of segments

For $`x\in[0,1]`$ define $`[x:b]=|x-b|`$ for a bit $b$. Write $`z_+=\max(z,0)`$ for a scalar. Every positive pair bid lies in the union of the cuts of the two masks, since a pure pair bids $1$ across its cut, $-1$ inside and $0$ outside. If the intersection size is $j$, the common cut edges number $`j(r+j)+(r-j)^2`$. Thus the union size is at most $`25r^2/8`$. Setting $z=1$ on positive bids and zero elsewhere uses in every cap at most $`1.01(25r^2/8)/d\lt3/4`$ for $`r\ge8`$, independently of the other variables. The separate support maxima therefore agree with the actual support on every segment.

For fixed $u,v$, optimizing the intervals for $h$ contributes $`R\sum_i(2p_i-1)_+`$ inside the brackets. Together with the negative $`p_i R`$ terms this gives $`-2kR\sigma`$, where

```math
 \sigma=\frac1{2k}\sum_i\min(p_i,1-p_i).
```

The resulting bids on $u,v$ are $`p_i-\sigma`$ and $`1-p_i-\sigma`$. Write $`U_i=\mathbf1_{p_i\gt0}`$, $`V_i=\mathbf1_{p_i\lt1}`$. For a nontrivial two-mask mixture let $\theta$ be the smaller weight. If both masks coincide or the row is pure, put $`\theta=0`$. For distinct masks of positive weight, $`\theta/k\le\sigma\le\theta/2`$ by counting differing bits. So the two bids favor $`U_i,V_i`$ respectively with absolute values at least $`\theta/k`$. This choice is still optimal at pure masks, allowing ties.

Let $`b_i^j=\mathbf1_{D_i^j\gt0}`$. The exact negative deficit is the sum of the following three nonnegative expressions.

```math
 \begin{aligned}
 P_i&=K\left(\sum_{j=0}^1 |D_i^j|[y_i^j:b_i^j]+
    |p_i-\sigma|[u_i:U_i]+|1-p_i-\sigma|[v_i:V_i]\right),\\[0pt]
 T&=\sum_i P_i+
 K\sum_i\big((2p_i-1)_+(R-h_i)+(1-2p_i)_+h_i\big)\\[0pt]
 &\quad+\sum_e\tau_e\big((c_e)_+(1-z_e)+(-c_e)_+z_e\big).
 \end{aligned}
 \qquad (3)
```

The last two sums cost $`2k+2d`$ factors. For the proof it suffices to treat $`y^0,y^1,u,v`$ binary, leaving $h,z$ as in the relaxed product without the caps. Indeed any actual lift point is a fixed mixture of such points of the relaxed product. Take independent bits of the given means in those four lists, keep $z$ fixed, and keep $`h_i/R`$ fixed as $R$ varies. This preserves the point in expectation, and (3) uses the actual support even on these interpolating columns. Interpolate their factor columns with the same weights for all segment rows. In particular no feasibility of the rounded columns under the caps is presumed.

## One set of factors including inconsistent columns

At every row, choose one index $`j\in\{0,1\}`$ for which all $`|D_i^j|\ge\eta=2^{-k-3}`$ and the signs favor one whole mask $A$. Write the other mask as $B$, with respective weights $\alpha,\beta$. We may ensure $`\beta\le4\theta`$.

Indeed, at a pure mask use index zero and repeat that mask with weights one and zero. Otherwise call the heavier and lighter masks $a,a'$, allowing either order at equality. If $`1-2\theta\ge\eta`$, index zero favors $a$ throughout and $`\beta=\theta`$. Otherwise use index one. At differing bits the signed values, up to a sign, all equal

```math
 (1-\theta)W_1(a)-\theta W_1(a')
  =\tfrac12(W_1(a)-W_1(a'))+
      \tfrac12(1-2\theta)(W_1(a)+W_1(a')) .
```

Its magnitude is at least $`2^{-k-1}-2\eta\ge\eta`$. Its sign chooses the same mask at every difference. Common bits have margin at least one. Here $`\theta\gt1/4`$, so either choice has $`\beta\le4\theta`$.

For each fixed index $j$ let the two provisional bit lists on a binary column be

```math
 X_i^j=y_i^j,\qquad
 Y_i^j=\min(1,\max(0,u_i+1-v_i-y_i^j)).
```

At the true bits $`A_i+B_i=U_i+1-V_i`$. Put $`\epsilon_i=[X_i^j:A_i]`$ and $`\delta_i=[Y_i^j:B_i]`$ for the index chosen by the row. Clipping gives $`\delta_i\le\epsilon_i+[u_i:U_i]+[v_i:V_i]`$. Consequently

```math
 P_i-k(\alpha\epsilon_i+\beta\delta_i)\ge0 .
 \qquad (4)
```

This uses $`K\eta\ge k`$ and $`K\theta/k\ge4k\theta`$. The remainder costs at most $16k$ factors by the sixteen local patterns of $`(y_i^0,y_i^1,u_i,v_i)`$ at each position. Each pattern is a fixed column indicator. Its coefficient is the whole corresponding value in (4).

For any binary label list $F$, let $`H_x(F)=t(1-s)+(s-t)\sum_i F_i v_i^x+\sum_{i\lt l}F_i F_l v_i^x v_l^x`$ be the actual target loss at word $x$ with label bits $`v_i^x`$. It remains nonnegative on lists of arbitrary size by the same $g$ identity. For a provisional list $G$, let $`e_i=|F_i-G_i|`$. Then

```math
 \begin{aligned}
 H_x(F)+k\sum_i e_i
 &=H_x(G)+\sum_i\big(e_i+(s-t)(F_i-G_i)v_i^x\big)\\[0pt]
 &\quad+\sum_{i\lt l}\big(e_i+e_l+
       (F_iF_l-G_iG_l)v_i^x v_l^x\big).
 \end{aligned}
 \qquad (5)
```

Every bracket is nonnegative by the bit difference bound. The first term is a column function. Each single or pair bracket has only two or four patterns of the true mask bits, so one copy costs $`1+2k+4d`$ terms.

Use (5) for $`(A,X^j)`$ and $`(B,Y^j)`$ weighted by $\alpha,\beta$. Keep both possible indices in advance and include the index indicator in each row coefficient. These four copies, (4) and the last two sums of (3) give exactly the advertised fixed width. The column vectors are independent of the chosen mixture. The argument covers both choices of maximizing coordinates at every tie, all losing sums and all values of the two special target bits.

## What fails on extending the test

For all mixtures a complete, expensive dictionary on this very body uses its lift slacks for $T$, plus a target column coordinate $`H_x(A)`$ per pure mask with coefficient $`\lambda_A`$. One fixed preimage per vertex and support duality suffice. The [lower estimate](directions.md) rules out replacing this with polynomially many factors, even with arbitrary changes in the dictionary and in signed corrections. In particular additivity over the exposed cells of a segment cannot justify extension to the full simplex.

The segment proof uses only the given mixtures with a fixed common target winner. [Complete columns](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-complete-columns.md) at `4da9a12d2695bc44a1b1b56aa968f02750b50a3a` paid the pure rows by mismatch on a different body. [Price mixtures](../../../../../cost-of-convolution/runs/convolution-dec31/reports/2027-01-01-price-mixtures.md) at `5cb26f97436ee5a16be9c8e44627db583e8f5ff2` broke those controls using mixtures supported on many masks. Here an interval length produces a common threshold and two weighted signs distinguish the masks even at half weight. These small parts already pay the segment test without the dense cap section. The coupled section tests whether maintaining high ordinary width and adding all the new vertices changes that conclusion. The answer is negative. Unlike the [interval comparison](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-pair/intervals.md) at `a4ac09f91123b776256b82e65c977517b6daade1`, this example keeps the target fixed and makes no claim that every possible lift must have high ordinary width.

## Checks

[Segments.lean](Segments.lean) verifies the threshold identity, interval deficit, sign margin, two-mask compensation inequality, pair error bound and cut union estimate. All six axiom reports use only standard axioms under Lean 4.19.0 at trust zero. [Exact arithmetic](segments.py) checked 131,072 target replacements, 108,768 local payment patterns on 914 rows and the actual 276 normalized caps at $r=8$. The sign tests include both orders of the masks, pure prices, near ties, exact ties, tiny positive weights and the smallest binary weight separation. The smaller $r=2$ tests concern the relaxed identities only. The projection, interpolation, rank accounts, global cost and application of the lower estimate are hand arguments. Independent verification and priority remain open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense
python3 -B "$d/segments.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Segments.lean"
)
```
