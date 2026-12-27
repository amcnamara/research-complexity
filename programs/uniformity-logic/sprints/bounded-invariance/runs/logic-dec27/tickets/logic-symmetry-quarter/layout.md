# Realizing the quadratic count with a single first-point test

Fix a two-variable source sentence $`\varphi`$ on two genuine linear orders, their directed successors and finitely many unary predicates. On $`y\ge1`$ points let $`A_\varphi(y)`$ count the second orders and unary interpretations making it true when the first order is natural. We build one ordinary two-variable sentence on simple graphs, using equality and the first-point singleton $F$. For the fixed quarter comparison the number of passing graphs on $`[n]`$ will be

```math
 \begin{cases}
 n!\,A_\varphi(y)&n=N(y),\quad y\ge1,\\[0pt]
 0&\text{otherwise}
 \end{cases}
```

with $N$ from [the numerical test](arithmetic.md). We give the construction for its general constants so the same proof covers the other stated comparisons. For quarter set $`h=1,c=4,d=2,\sigma=1`$ throughout.

## The positions to reserve

The construction uses three families of private stars, called $`X,Y,Z`$ here. These letters on roles are names of sets, different from the numerical shifted sizes $`X=x+M,Y=y+M`$. A star of family $T$ has one root in role $`T_0`$ and one partner in each role $`T_i`$ of that family with $`i\gt0`$. The following are fixed constants once the source and comparison are given. We choose $M$ below.

| Family | Positions per star | True starts per certified star | Quarter positions |
|---|---:|---:|---:|
| $X$ | $`4(2+c)M`$ | $4hM$ | $24M$ |
| $Y$ | $`4(2d+c)M`$ | $4hM$ | $32M$ |
| $Z$ | $4c$ | $4h$ | $16$ |

Provide one distinct role per slot index in each family. Require nonempty $`X_0,Y_0`$. Add four distinct roles $`P_{X,j}`$ and $4d$ distinct roles $`P_{Y,j}`$ for square products, indexed from one in each case. Points in these roles are always false. No population of a role is assumed known. Besides data roles provide

```math
 s=4(1+c+d)M^2-\sigma
```

structural positions, of which exactly $`4hM^2`$ vote true whenever the graph parses. In particular **quarter uses $`28M^2-1`$ structural positions**, including the whole constant part of the cross term.

The only free data edges at the parsing stage are the following unordered pairs of roles.

* Each root role $`T_0`$ against each of its own partner roles.
* $`Z_0`$ against $`X_0`$ and $`Y_0`$.
* For $`T=X,Y`$, each $`P_{T,j}`$ against $`T_0`$ and $`T_1`$.
* For $`T=X,Y`$, the row role $`T_2`$ against the column role $`T_3`$. In the $Y$ family also allow $`Y_2`$ against $`Y_4`$.

These pairs of roles are distinct. In particular a partner has only one possible kind of edge to its own root role. Bits on $`Y_2`$ are read through separate structural markers. The square roles do not carry bits. Forbid all unlisted edges.

## Structural recovery in two names

Use the [two long arms and singleton layers](https://github.com/amcnamara/research-complexity/blob/2504539b0fd5839747ceb0fd45f75c076a105dd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-balance/stars.md#one-partition-on-the-whole-graph) with the following exact lengths and marker coding. Let $R$ be the total number of data roles, the sum of the three position counts and $`4+4d`$. Choose the least $j$ with $`2^j-1\ge R`$. Let $r$ be the required number of input and quantified-occurrence bits for the source. Set $`g=j+r`$. Use a center and paths meeting only there, of lengths

```math
 3,\ldots,g+2,\quad f,\quad L,\quad L+1,
 \qquad L=(s-g(g+5)/2-f-2)/2 .
```

Exactly one of $`f=g+3,g+4`$ gives an integer $L$. Use the first positive $M$ for which $`L\gt g+4`$ and $`4hM^2\le s`$. Such an $M$ exists since $R$ is linear in $M$, $g$ grows at most logarithmically and $`1+c+d\gt h`$. The center plus these paths cost exactly $s$ positions. This search depends only on the fixed description.

Use the first steps of the first $j$ arms as markers. Number the roles from one in the order of families $`X,Y,Z`$, then the two sets of square roles, with indices increasing within each. Every data vertex must meet the markers exactly according to the nonzero binary code of its role. The next $r$ first steps allow arbitrary bits on $`Y_2`$ only. The three last arms have no data attachments. Require precisely these edges between structural and data vertices, exactly the paths inside the structural part, and the data restrictions above.

For clarity, the parser uses the actual $F$ even when a later check uses a different designated singleton.

1. Require the ball of radius $`2L+1`$ from $F$ to cover the graph. Require its last nonempty layer to have a unique point. From that point take layer $`L+1`$ if it has a single point, otherwise require and take a singleton layer $L$. Use this as center.
2. From the center compute layers through $`L+2`$. For each listed length $`\ell`$ take the unique vertex of layer $`\ell`$ with no neighbor in the next layer, requiring its existence and uniqueness. Follow unique neighbors one layer inward to depth one. Require mutually distinct slots for all path positions and the center. Require all other vertices at depth two, and enforce exactly the coding and edge tests.
3. These are fixed finite formulas. A ball grows by union with the vertices having a neighbor in it. Layers are successive differences. For a unary predicate, require existence and forbid two different members with two quantifiers. The choice of last layer is a finite disjunction. Unary formulas may rebind the other name inside their own scope.

A passing parse displays a graph with precisely these structural paths and edges. On such a graph the two longest paths can be reached from outside only through the center. Every data point has depth two because its code is nonzero. From outside the longest two arms the longest tip is uniquely farthest. At depth $`i\ge1`$ on the longest arm the other tip is uniquely farthest since $`i+L\gt L+1-i`$, and from the shorter guide the longest tip wins. The longest tip sees only the center at distance $`L+1`$. The other sees it alone at distance $L$, with multiple first steps at distance $`L+1`$. At depths at least three only the actual tips have no outward neighbors, and their inward paths are unique. Thus every start recovers the same structural positions, roles and bits. In particular adding more than one marker edge to a data vertex has not altered the distance argument. If there is no passing parse the sentence is false at all starts.

## Designated groups and products

At a designated singleton root in $`T_0`$ test that its neighbors in each $`T_i`$ for $`i\gt0`$ form a singleton, and that each of those partners has no other neighbor in $`T_0`$. Call the resulting star private. Two private stars of one family are disjoint. At a partner start first require a unique root neighbor in that family. At a root start use $F$ itself. For a unary singleton $H$, its neighbors in any named role $S$ are the unary test

```math
 S(v)\land\exists w\,(H(w)\land E(w,v)).
```

This both implements the designation and supplies a singleton formula for every slot in a private star. At a partner start passing this test, that partner must be the unique one at its index.

### Square products

For a private star of $`T=X`$ or $Y$ designate its slots $`T_0,T_1`$ by $`H_0,H_1`$ respectively. For each corresponding product role $`P=P_{T,j}`$ put

```math
 I_i(v)=P(v)\land\exists w\,(H_i(w)\land E(w,v)) .
```

For each $`i=0,1`$ require both

```math
 \begin{aligned}
 &\forall v\,(I_i(v)\to
    \forall w\,((T_i(w)\land E(w,v))\to H_i(w))),\\[0pt]
 &\forall w\,(T_{1-i}(w)\to\exists v\,(I_i(v)\land E(w,v))).
 \end{aligned}
```

The first requirement prevents an incident product vertex from representing two endpoints **on the designated side**. The second covers all opposite endpoints, including the opposite endpoint in the same star. Each formula uses only two names. The two sides are disjoint roles even on the diagonal.

Suppose $a$ private stars in this family pass these checks. For each ordered pair of such stars, coverage from the first star forces a product vertex for its slot zero and the second star's slot one. The uniqueness checks at the first and second stars force these two endpoints to be its only neighbors in the two roles. Hence different ordered pairs require disjoint nonempty sets of product vertices. There are at least $`a^2`$ vertices **in each** product role. Equality gives exactly one for every ordered pair with no extra neighbor in either role. This argument needs no success at any other star. A coverage condition alone would allow one product vertex to touch all endpoints.

### Orders and source checks

At a private $X$ or $Y$ star use its slot two as designated row and slot three as its own column. For $Y$ repeat with column four for the second order. In each block, compare every row's neighborhood in the column set to the designated row's, requiring strict inclusion in one direction except at the designated row itself. These two inclusions compare a row to a **unary** neighborhood by quantifying a column. The rows with strictly larger neighborhoods are called later. Require that the designated column has as row neighbors exactly the designated row and all later rows. The latter equality is one universal row test using the unary designated column.

When every star passes and covers its family, the row sets form a strict chain. Its induced order is linear. Every column is assigned to its own row by a private star, so the condition above fixes precisely the incidences $`E(a_i,b_j)\leftrightarrow j\le i`$ in rank order. Conversely each order gives a unique such block. In particular there is **no independent permutation of columns** given the order on the stars. The $X$ block only orders the $X$ stars to give them recoverable ranks.

At each designated $Y$ row also enforce $`\varphi`$ using the [two-name equation construction](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/transfer.md#the-two-names-in-an-equation) with [relative successors](https://github.com/amcnamara/research-complexity/blob/b5914b18711a853d4f231497f9ed9d8000cf1228/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-simple/incidence.md#relative-successor-with-just-two-names). Here is its use in the current layout.

* Normalize quantifiers to existentials. Store one bit for each quantified occurrence on each row, in addition to the source unary bits. Each such occurrence has at most one free name. Store closed values at every row.
* Relative to the designated row a candidate is next if it is later and each column it touches is touched by all later rows. The innermost quantifier rebinds the candidate name locally, leaving the column free. For previous, require an earlier candidate touching every column touched by any earlier row. These are intersection and union in a strict chain. Equality, both comparisons and both directions of successor can therefore be read relative to the designated row. Atoms with a repeated argument use the diagonal values.
* Check each occurrence bit at the designated row by quantifying a candidate for the bound name and reading the Boolean body with nested bits substituted at the appropriate arguments. Also require the outer sentence with those bits substituted. The designated singleton stays readable from either name. On full coverage, induction on occurrences forces all bits uniquely and gives precisely the satisfying source interpretations. No soundness of a guessed bit at a defective row is assumed for the product bound.

Call an $X$ or $Y$ star **certified** when it is private and passes its square, order and applicable source checks. The test is a sentence with a unary predicate for its designated root. Its result does not depend on which start supplied that root once the layout is recovered.

### Cross pairs

For a private $Z$ star require its root to have exactly one neighbor in each of $`X_0,Y_0`$. Require certification of those two roots, using the two unary singleton definitions just obtained. Require the designated $Z$ root to be the only member of $`Z_0`$ adjacent to both designated endpoints. The latter test quantifies a candidate root and tests its two unary neighborhood memberships separately. A $Z$ star is certified exactly when all these conditions hold. Certification uses no recursion, since $`X,Y`$ certification never invokes $Z$ certification.

For $`x,y`$ certified stars of the two families there are thus $`z\le xy`$ certified $Z$ stars. At equality there is exactly one private star per ordered choice of endpoints. These tests also allow a partner of a $Z$ root to evaluate exactly the same conditions from its own start. In each substitution only the designated singleton changes. All markers and roles continue to be parsed from the original $F$.

## Votes, defects and multiplicities

Require the layout. Among structural slots accept the first $`4hM^2`$ in the fixed list of center, then paths by length and position. At a star slot accept exactly if its index is below the number of true starts in the table and it belongs to a certified star, using the root or partner designation above. Never accept a square product start. These are finite disjunctions over fixed indices. No numerical comparison inside the graph language depends on the size.

By disjointness and the product bound, reserve the structural slots, certified stars and one square product per required ordered pair in each applicable role. Let $e$ count every remaining vertex. Then

```math
 \begin{aligned}
 n&=s+4(2+c)Mx+4(2d+c)My+4cz+4x^2+4dy^2+e,\\[0pt]
 b&=4hM^2+4hM(x+y)+4hz .
 \end{aligned}
```

These are exactly the [numerical hypotheses](arithmetic.md). Indistinguishable copies count individually. Multiple witnesses for a product can be chosen arbitrarily for this lower bound. No witnesses are counted as additional graphs. An uncovered root, a duplicate partner, an unused code position in a data role or an additional square vertex costs at least one excess point when outside the reservations. A missing cross pair is charged even when it saves a whole $Z$ star. Failed local tests can change the populations used in the estimate. The identity holds with the **actual certified** populations, with no intended populations assumed.

Passing forces $`e=0`$ and $`z=xy`$. Thus all stars are certified, the full squares and rectangle are present with their unique incidences, and $`x,y\ge1`$ by the root nonemptiness tests. Every order and source check now holds. For any $`y\ge1`$ the numerical test determines exactly one $x$ and gives $`n=N(y)`$. Conversely choose a source model on the first $Y$ order, the forced number of $X$ stars in rank order, and form the specified products and private groups. Every required check passes and the disagreement test holds.

Finally assign the $n$ labels to the structural slots, the indexed positions of the ranked $X$ and $Y$ stars, the square positions by family, copy and ordered endpoint ranks, and the cross-star positions by endpoint ranks and index. Every edge is determined, including the source truth bits. Each list and bit can be read back intrinsically, even when the two orders coincide. This proves the factorial identity and zero at all other sizes. Negating the sentence exchanges the two start fractions and leaves the probability unchanged.
