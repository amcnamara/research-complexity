# A lower bound for separate polyhedra on the word intervals

SWITCH · [pin](../../../../../../OBLIGATIONS.md) · author test under the [same common-winner model](menu.md#model-and-first-adverse-tests). The [shorter depth](charges.md) pays $`\exp(O(\sqrt r\log r))`$ under the stated comparison premise. The [first obstruction](families.md) counted all the listed weight variables. Here the same order of cost is forced even for **arbitrary real lifts of the individual leaf cones in pair space**. The proof uses three properties of each polyhedron, including admission of certain honest laws supported on at most two masks. The lower bound does not cover an arbitrary intermediate $Q$.

## The class of descriptions

Use $k=3r$, the word readings $`F_U`$, admissibility (4) and [leaf (5)](trace.md#2-a-certificate-for-one-family-of-words). Write

```math
 d_i(y)=P_i(y)-\sum_{j\in U}y_{ij},\qquad
 T=\sum_{A:\, A\cap U=\varnothing,\ |A\cap D|\gt s} w_A |A\cap D|,
 \qquad G=\sum_{A:\,|A\cap U|\ge3}w_A .
```

For disjoint $U,D$ and integer $`1\le s\le k`$ allow a polyhedron $R$ in pair space with any lift. Require the following properties.

* On $R$ all readings $`F_{U\cup W}`$ for $`W\subseteq D`$ are nonnegative.
* $R$ contains the pair arrays of all laws on at most two masks with $`T\le sG`$.
* At the **successful witness** on the row tested below, the rescaled array $y$ obeys
  $`\sum_{i\in E} d_i(y)\le sF_U(y)`$ for every $`E\subseteq D`$. This last condition is only needed at that point.

Use one such polyhedron per successful certificate. Its witness is an admissible array in $R$ at the first live prefix. The rescaling for the third condition is by $`A_1/q_1`$ as in [the row calculation](families.md#one-row-with-separated-outside-frequencies). The exact projection of (5) onto $`y\ge0`$ before adding (4) meets all three requirements. The second follows from [splitting intersections](charges.md#extra-mass-pays-for-splitting-an-intersection). For the third, each nonnegative block weight supplies at most $s$ singleton terms.

**Claim.** On an open set of true exposures, any collection of such successes covering every mode $01$ word by $`U\subseteq V\subseteq U\cup D`$ must have

```math
 \max\big\{\#\{\text{distinct intervals used}\},
                     \ \max_R\mathrm{xc}(R)\big\}
               \ \ge\ \exp(\Omega(\sqrt r\log r)).                   \qquad (1)
```

Here $`\mathrm{xc}`$ for a polyhedron counts inequalities with equations free. It suffices that the budget dominate each cost separately. There is no addition of costs across overlapping tests. The lift inside a leaf may have unbounded fibers. The choice of $R$, cap, interval and first digits may vary even at the one exposure, subject to the three requirements.

## The amount of room outside an interval

Take the [tilted row](families.md#one-row-with-separated-outside-frequencies) with $`t=\lfloor\sqrt r\rfloor`$ and outside set $X$ of size $N=2r+t$. Its fixed core $K$ has size $r-t$. Denote the pair array by $w$. Use any generic full-support exposure in the indicated neighborhood, giving $`\|y-w\|_\infty\le3/C`$ for each rescaled witness. The comparison premise enters only through this estimate. Test all $`\lfloor t\log r\rfloor`$-sets inside $X$. By [the two small fractions](families.md#three-possible-prices), either (1) already follows from the interval count or some success has

```math
 U\subseteq X,\qquad |U|\lt t/16,\qquad
                  |D\cap X|\ge 7N/8 .
```

The same summed demand on $`D\cap X`$ gives $s\gt t/2$. It uses just the third condition. Put $`b=k-|U|-|D|`$. We need

```math
       r-b\le4s,\qquad
       |U|\le2\ \Longrightarrow\ r-b\le s.                         \qquad (2)
```

Here and below take $r$ sufficiently large. Let $`j=|A\cap U|`$ under the tilted law. Its mean is at most $`2t|U|/N\le1/16`$. Each core label has demand $`1-\mathbb E j\ge15/16`$ at $w$. On any subset of $D$ the change in the summed demands is bounded by $`(12k+3k^2)/C`$ and the change in $`F_U`$ by $`(36+12k+3k^2)/C`$, directly by the linear readings. Even the sum of the first bound and $k$ times the second is $`\eta=o(1)`$ by the [choice of the contraction constant](prefixes.md). We have $`F_U(w)\le9/8`$ by the outside pair estimate. Therefore

```math
                  (15/16)|D\cap K|\le(9/8)s+\eta .
```

In particular $`|D\cap K|\le2s`$. Since $U$ avoids $K$, at least $`r-t-|D\cap K|`$ core labels are outside the interval. This proves the first bound in (2).

Now let $`|U|\le2`$. Write $`p_i=\Pr(j=i)`$. Then $`F_U(w)=p_0\ge15/16`$. Each miss has at least $r-b$ labels in $D$. Each single hit has zero demand and each double hit contributes at worst $-(r-2)$ to the sum. Hence

```math
 (r-b)p_0-(r-2)p_2\le\sum_{i\in D}d_i(w)\le sp_0+\eta,\qquad
 p_2\le\frac{2t(t-1)}{N(N-1)}\le \frac1{2r}.
```

Consequently $`(r-b-s)p_0\lt p_0`$. Integrality gives the second bound in (2). This deals with the case in which no compensating third hit is available.

## One polyhedron has a large slack table

Inside $`D\cap X`$ fix a test set $L$ of size $r$. Put $`a=\lfloor t/4\rfloor`$. For each $a$-set $`I\subseteq L`$ take one mask $`A_I`$ missing $U$, meeting $L$ in exactly $I$ and meeting $D$ in exactly

```math
                          m=\max(a,r-b)
```

labels. Indeed fill the $r-a$ remaining positions first from outside $`U\cup D`$ and then from $`D\setminus L`$. There are $`2r-|U|\ge r-a`$ positions in total.

If $`m\le s`$, use this mask alone. Otherwise $`|U|\ge3`$ by (2). Use also one fixed mask meeting $U$ in exactly three labels and avoiding $L$. The same pool outside $`U\cup L`$ provides the other $r-3$ labels. Give the first mask weight $1/5$ and this additional mask weight $4/5$. We have $`T=m/5\le4s/5=sG`$ in the latter case and $T=0$ in the first. All these rows thus belong to $R$ by the second requirement.

Use columns $`F_{U\cup W}`$ for all $`W\subseteq L`$. The table has entries

```math
              \frac{g_0(|I\cap W|)+c}{1+c},\qquad
         c\in\{0,4\},\qquad g_0(j)=1-j+\binom j2 ,
```

since the extra mask always has three hits. It is one on disjoint pairs and at most $4/5$ on single hits. By [Sinha, *Lower Bounds for Approximating the Matching Polytope*, (1.1) and Theorem 1.3](https://eccc.weizmann.ac.il/report/2017/185/download/#page=4) its nonnegative rank is $`\exp(\Omega(a\log(r/a)))`$. Here the gap is fixed at $1/5$, $`a\le r/2`$ and $`\log(r/a)`$ tends to infinity, so the theorem's numerical threshold holds eventually. The binomial lower index is a positive constant times $a$ up to rounding.

Any lift of $R$ with $q$ inequalities gives rank at most $q+1$. Choose one preimage of each admitted row. Each valid column is a nonnegative combination of the lift slacks plus a nonnegative constant on the affine equations, by Farkas' lemma. This proves (1).

## Boundary of the conclusion

In particular **replacing only the weight list in (5) by an exact smaller linear lift of its projection cannot improve the order of the exponent**. Even the two-mask admission requirement only refers to arrays in this projection. A system representing the final feasibility bit directly at discrete prefix data need not supply such a polyhedron. A lift may also share constraints without individually projecting to the specified $R$, change the demand rule or dispense with intervals. The polynomial question for $Q$ and the unrestricted benchmark remain open.

The [supervisor's exchange argument](../../reports/2027-01-01-exchanges.md#the-small-exchange-test) already applies the lopsided bound to an actual losing deficit. [GROUP](../om-group/sparse.md) addresses a varying gap by an average estimate. Here the fixed shift comes from an **honest extra mask** in a leaf before restricting to a prefix. Neither a bound on the displacement of an arbitrary optimizer nor a new rank theorem is claimed.

## Checks

[Exact arithmetic](leaves.py) checks 702 size choices, and separately six small illustrative intervals using a two-label test layer. It tests 51 unshifted and 77 shifted rows, including equality in the split budget. All 21,632 entries agree by direct pair readings. The examples check admission and padding. They do not test the asymptotic threshold of the external theorem. [Lean](Leaves.lean) checks the scalar core bound, both room inequalities, integer padding counts, the budget threshold and the shift. Six trust-zero reports used only `propext`, `Classical.choice` and `Quot.sound` or a subset. The assembly, perturbation estimates, coverage and duality are hand arguments. The nonnegative rank input is external. No independent review of this application or priority claim.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-switch-outer
python3 -B "$d/leaves.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Leaves.lean")
```
