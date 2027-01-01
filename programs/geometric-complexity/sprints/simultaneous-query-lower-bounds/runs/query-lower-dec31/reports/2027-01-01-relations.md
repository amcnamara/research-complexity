# How many relations can make a common retraction expensive?

**Supervisor comparison · 1 January 2027 UTC · [slack and signed](../../../../../OBLIGATIONS.md).** A price bound for every independent list need not apply to a dependent family. How many ordinary linear relations are needed for a large separation? The answer below gives a necessary number quadratic in the larger price when the smaller price is bounded. It also localizes those relations to one subfamily and gives a separate input dimension test. This is a supervisor deduction outside the independent review of [VECTOR's example](../tickets/ql-vector-retract/schedule.md).

## Statement

On $u\ge2$ uniform signs take a real space $V$ of vector functions with $u$ outputs containing $`\mathcal H=\{x\mapsto W^\top x\}`$ for all real square matrices $W$. For a finite indexed family $F$ in $V$ write $p_i$ for the probability that the whole vector $f_i$ is nonzero. Put

```math
 \begin{aligned}
 V_S&=\mathrm{span}\{f_i:i\in S\},\qquad E_S=V_S\cap\mathcal H,\\[0pt]
 d(S)&=\dim E_S,\qquad k(S)=|S|-\dim V_S,\qquad s(S)=\sum_{i\in S}p_i .
 \end{aligned}
```

The [common factor](../tickets/ql-vector/layers.md#a-precise-test-after-discarding-functions) $`B=B(V,F)`$ is the least number permitting one distribution of linear retractions $`P:V\to\mathcal H`$, fixing $`\mathcal H`$ pointwise, with $`\Pr[P f_i\ne0]\le B p_i`$ for every $i$. A hit means that the image function is not identically zero. Define

```math
            C=\max_{I\subseteq F\ \mathrm{independent},\ s(I)\gt 0}
                 \frac{d(I)}{s(I)},\qquad k=k(F)
```

with empty maximum zero. By the [independent threshold argument](../tickets/ql-vector-retract/retention.md#independent-lists-and-upper-controls), $C$ is also the largest common factor on those independent sublists. One can check this by keeping a greedy basis modulo $`\mathcal H`$ in descending weight order. At each threshold exactly $d(I)$ members of the independent prefix $I$ must be hit, and killing the basis attains all those counts.

For any such family,

```math
          C\le B,\qquad (B-1)(B-C)\le C k,\qquad
          B\le\max(1,C)+\sqrt{Ck}.                                  \qquad (1)
```

Here $k$ counts dependencies **before** quotienting by the linear functions. It can vanish even in a very large space modulo $`\mathcal H`$. No external sparsification or compatibility theorem is used.

More precisely, if $`B\gt0`$ take **any** inclusion-minimal $S$ with $B(V,S)=B$. Write $d,k_S,s$ for the three quantities on $S$, and $r(J)$ for the rank of the images of $J$ in $`V/\mathcal H`$. Then

```math
 \begin{aligned}
 B\,s(J)&\le |J|-r(S)+r(S\setminus J)\quad(J\subseteq S),\\[0pt]
 B\,s&\le d+k_S,\qquad d\le C s,\qquad B\le d+1 .                   \qquad (2)
 \end{aligned}
```

In particular $`(B-1)(B-C)\le C k_S`$. When $B$ is large compared to $1+C$, the price of the independent sublists forces $`k_S=\Omega(B^2/C)`$. A subfamily with this property cannot be explained by aggregating independent groups of quotient directions. If $S$ splits into two nonempty parts with quotient spans in direct sum, choose separate optimal maps on the two parts and combine their values by linearity, since on the common linear functions they agree. The larger of the two smaller factors then suffices, contradicting minimality.

## 1. Saturation on the minimal family

Discard zero members, which cannot belong to $S$. The hit vectors of all retractions form a finite set of binary patterns. For any family the common factor equals

```math
      \max_{w_i\ge0,\ \sum_i w_i p_i=1}\ \min_P
                         \sum_i w_i \mathbf1_{\{P f_i\ne0\}} .
```

Indeed the point with coordinates $B p_i$ must belong to the convex hull of the hit vectors plus the nonnegative orthant. Separating a point outside that closed convex set gives nonnegative weights, which we can normalize. Both optima are attained by finite dimensional compactness.

On $S$ every maximizing weighting is positive on every member, since otherwise its support witnesses the same factor on a proper subset. Under an optimal distribution each retraction in its support has minimum hit weight. Also **each** member has hit probability exactly $B p_i$. Otherwise the weighted mean would be strictly below the minimum. In particular $p_i\le 1/B$.

For any such retraction the killed members span the whole quotient image of $S$. If one more member is independent of them modulo $`\mathcal H`$, the enlarged killed span is still disjoint from $`\mathcal H`$. Killing it by linear extension would save positive weight. This is the optimality observation in [VECTOR's handback](../tickets/ql-vector-retract/result.md#handback).

The killed members outside $J$ contribute rank at most $r(S\setminus J)$. At least $`r(S)-r(S\setminus J)`$ members in $J$ must also be killed. Take expectations to get the first line of (2). Taking $J=S$ gives the next bound since $`|S|-r(S)=d+k_S`$. A basis from $S$ has intersection dimension $d$ and activity at most $s$, proving $d\le C s$. On every independent list the hit images span its linear intersection, proving $C\le B$. If $`B\gt0`$ then $`d\gt0`$, since otherwise one map could kill all of $S$.

**Additional check on individual relations.** Fix a basis of the quotient from the killed members of a minimum-weight retraction. Express any hit member in this basis modulo $`\mathcal H`$. The difference is a nonzero linear function, since the retraction kills the basis but fixes linear functions. A nonzero scalar coordinate is nonzero on at least half the cube by conditioning on one sign. Thus the relation on the original list, including that hit, uses at least $B/2$ members by a union bound. For different hits the coefficient rows of these relations are independent because each has its own hit coordinate. The relations just described vanish in the **quotient**. The quantity $k_S$ instead counts relations vanishing already in $V$.

## 2. Interpolate the actual linear intersection

For any nonzero linear space $`E\subseteq\mathcal H`$ choose an ordered basis of output linear functionals $`\ell_1,\ldots,\ell_u`$. Let $E_i$ consist of the elements of $E$ on which the first $i$ outputs vanish identically, with $E_0=E$. Form the scalar linear space

```math
                 R=\sum_{i=1}^u \ell_i(E_{i-1}).
```

Each summand has dimension $`\dim E_{i-1}-\dim E_i`$. Thus $`a=\dim R\le\min(u,\dim E)`$. We may minimize $a$ over the ordered bases. Evaluations separating $R$ also separate $E$. Indeed if a member of $E$ vanishes on all those words, its first output is zero identically. It now belongs to $E_1$, so the second output is zero identically as well. Continue to $E_u=0$. Using only the first nonzero coordinate of each member of a supplied basis of $E$ could lose cancellations.

For $E=E_S$, take any nonnegative weights on $S$. Give word $x$ price $`c(x)=\sum_i w_i\mathbf1_{\{f_i(x)\ne0\}}`$. Select a basis of evaluation functionals on $R$ greedily in order of increasing price. Their span exists because the sign cube spans the real input space. At every price threshold $t$ the selected words of price below $t$ attain the evaluation rank on all words below $t$. If this rank is $a-l$, those cheap words annihilate $l$ independent scalar forms. By fixing the nonpivot signs they have probability at most $`2^{-l}`$. So the number of selected words of price at least $t$ satisfies

```math
 l\le\frac{a}{1-2^{-a}}(1-2^{-l})
   \le\frac{a}{1-2^{-a}}\Pr[c(x)\ge t].
```

The first inequality for $`l\gt0`$ follows because $`(1-2^{-l})/l`$ is the average of the first $l$ terms of a decreasing geometric sequence starting at $1/2$. Integrate the thresholds. The sum of prices on the selected basis is at most $`a\sum_i w_i p_i/(1-2^{-a})`$.

All members vanishing at the selected words span a space disjoint from $`\mathcal H`$, since any linear member would belong to $E_S$ and those words separate it. A retraction can kill their span. This bounds the minimum hit weight for **every** weighting. The finite separation argument gives

```math
              B\le\frac{a}{1-2^{-a}}\le a+1\le d+1 .              \qquad (3)
```

The middle inequality uses $`2^a\ge a+1`$. This finishes (2). Multiply $B-1\le d$ by $B-C\ge0$. Since $`d B\le C s B\le C(d+k_S)`$, we obtain (1) with $k_S$. Ordinary nullity is monotone under adding members, so the global bound follows too. The last inequality in (1) follows directly by considering $`B\gt \max(1,C)`$.

## 3. Why the subfamily is essential

On $u=4$ signs take $`h=(x_1+x_2)e_1`$. Put $`v=h\phi`$ where $`\phi`$ takes the four values $0,1,2,3$ bijectively on the last two signs. A linear function in the first output supported on $`x_1=x_2`$ must be a multiple of $h$, so $`v\notin\mathcal H`$. Use the four functions $v-jh$ for $`j=0,1,2,3`$. They each cost $3/8$. Their quotient classes coincide. At most one can be killed, and each choice is possible by setting $P v=jh$. Thus $B=2$ by uniform choice. Every proper nonempty sublist of size $l$ has factor $`8(l-1)/(3l)`$. This gives $C=4/3$, $d=1$, $k_S=2$, and equality in both $B s=d+k_S$ and (3).

Append $`v+10g`$ for every matrix-unit linear function $g$ except $`x_1 e_1`$. All fifteen have activity one and **the very same nonzero quotient class** as the first four. The uniform retraction choice still suffices, so $B$ stays two. But now the full-list ratio $`(d+k)/s=18/(33/2)=12/11`$ would give a false upper bound. Even connectedness modulo the linear functions cannot replace minimization.

**Control under mixing.** For one output on three signs the four oriented antipodal indicators are independent and contain the three linear signs. On sublists obtained by omitting $l$ of them the intersection dimension is $`3-\min(3,l)`$, since any three sign directions normalized at the first coordinate are independent. Activity $1/4$ per label gives $C=B=3$. Mix the four columns by a Vandermonde matrix on nodes $1,2,3,4$. All columns now have full support. The node one yields a linear sign, forcing $B=1$. On nodes $2,3,4,5$ none of the new columns are linear. The missing Fourier coefficient is proportional to $`1-z-z^2+z^3`$ at node $z$, so each nonempty sublist has exactly one more member than linear dimensions, giving $B=3/4$. This control extends blockwise to separate inputs and outputs, with independent choices on the quotient summands. Recompute the price after a measurement basis change.

## 4. Consequence and boundary

If every independent sublist has $`C=O(\log u)`$, the square-root bound holds for all lists of ordinary nullity $`O(u/\log u)`$. If instead the independent estimate is $`O(\sqrt u)`$, the same order survives $`O(\sqrt u)`$ relations. Conversely the separation $`B=\Omega(u^\beta)`$ with $`C=O(\log u)`$ in VECTOR's [proposed example](../tickets/ql-vector-retract/schedule.md) would require an inclusion-minimal witness with $`\Omega(u^{2\beta}/\log u)`$ ordinary relations and scalar space dimension $`\Omega(u^\beta)`$ even after optimizing the output order. This consequence is conditional on that example. Neither (1) nor its proof needs it.

The [entropy bound](../tickets/ql-vector-retract/entropy.md) prices dimension above the target. The [compatibility bound](../tickets/ql-vector-retract/glue.md) counts relations among separate local spaces modulo the target. Here only ordinary dependencies in the tested list enter $k$, with a necessary independent-list estimate. At cubic storage a generating family for balanced signs gives $`u^2\le B s`$. Once the list is independent the bound reduces to $B=C$ and controlling $C$ still requires the actual rank inequality. The [strict list reduction](2027-01-01-strict.md) keeps that difficulty even on a unique maximizing sublist. The [checked grid construction](../tickets/ql-check-build/review.md) already contradicts a universal logarithmic $C$ on independent balanced lists, since one can take an independent generating sublist after complementary sign requests. Thus this comparison supplies no unrestricted lower bound.

**Coverage.** This builds on VECTOR's deletion criterion, threshold counts and optimality observation. The new parts are the local cut inequalities, scalar interpolation on the successive kernels and their combined ordinary nullity bound. The argument uses elementary linear algebra and finite convex separation. No external research premise, independent verdict or priority claim.

[RetractionRelations.lean](RetractionRelations.lean) checks the conditional scalar price inequality, saturation from positive weights, the expected rank cut, nullity arithmetic and circuit count on standard axioms. The geometric average, flag construction, extension and optimality arguments are by hand. [Exact checks](check_relations.py) include the four-function example and its padding, 360,447 nonempty independent sublists counted by type, 7,680 evaluation thresholds, 8,010 weighted bases and all nonempty sublists of the three width-three displays. Taking just the first coordinate of two functions that agree there loses one necessary scalar test.

```sh
R=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/reports
python3 -B "$R/check_relations.py"
node graph/github_math.cjs "$R/2027-01-01-relations.md"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$R/RetractionRelations.lean")
```
