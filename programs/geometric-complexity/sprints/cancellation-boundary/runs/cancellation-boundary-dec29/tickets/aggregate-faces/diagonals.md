# Independently ordered matchings in one display

Consider the [mixed experiment](../../../../EXPERIMENT.md) at `d3e8bf007d295f201c6dd7126941b1b8586c5724` with $`m\in4\mathbb Z_{\gt0}`$ and $`q=9m/2`$ matching rows. Use the [two-port coordinates and one sum](../aggregate-cost/result.md) at `c312c680337d40247466c4af8a0bb7f2b7b9d88f`. Thus every bit $`x_i`$, row pair and exit is displayed. For port $a$ of bit $i$ write $`y_{ia}`$ for the exit to $i$, zero when matched, and $`z_{ia}=x_i y_{ia}`$. We see $`z_{i1},z_{i2}`$ separately and just $`T=\sum_i z_{i3}`$ at the third ports. Denote the hull by $K$. Retaining all redundant internal readings changes nothing by the [row identities](../one-host/faces.md) at `8e1ef549228e75845525898c0b52a5d73d57f770`.

**Claim.** For $`p=2^h`$, $`h\ge1`$, $`1100p\le m`$, there is one fixed face of $K$ containing at least

```math
B_p=p!\prod_{j=1}^{p-1}(j!)^2
```

distinct exposed simplices of dimension $`p^2`$. Each has exactly $`p^2+1`$ maximizing configurations. Only $`p^2`$ row-pair prices need to vary. The sum coefficient is positive and **the same** for all of them. All prices can be integral with $`O(\log m)`$ bits per entry. Every exposed simplex projects injectively on its own affine span to the same array of row-pair coordinates. None of their sets of winning configurations is obtainable from the old display.

The assignment supplied the independent orders in [the supervisor's correlation construction](../../reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2`. [Castillo and Ferroni, v1, Theorem 3.1](https://arxiv.org/pdf/2608.27247v1#page=6) already use the triangular height and the equality test for permutation prefixes on a cube. The issue here is realizing many such orders simultaneously **inside the original matching display**. The array uses actual row pairs and needs no separate product reading or extra label per cell.

## Why the orders can coexist

Take two disjoint arrays of $p$ rows each, indexed $`0,\ldots,p-1`$ on either side. Keep all $`p^2`$ cross edges. Let $`E_c=\{(a,b):a+b=c\}`$. These anti-diagonals partition the array and each is itself a matching. Ideally a fixed exposed restriction would allow the empty matching and every subset of **any one** $`E_c`$, with unique remaining coordinates. Suppose also that the height

```math
H=t(t+1)/2
```

were an affine observation there, where $t$ is the number of used array edges. For every diagonal order the edges arbitrarily with ranks starting at one. In a **single** maximization direction use the height minus the sum of ranks of selected edges. Within any diagonal the $t$ ranks sum to at least $H$, with equality exactly on its first $t$ edges. All prefixes of all diagonals tie at zero, including the empty choice once.

Writing $`M_{ab}`$ for the actual edge indicators, each successive difference of prefix vectors projects to a new unit vector in the array. The $`p^2`$ differences therefore are independent. The projected simplex has determinant of absolute value one by these successive subtractions. The tied configurations recover every order by restriction to a diagonal and sorting by cardinality. Thus the independent orders give exactly $`B_p`$ different tie sets in this family. We next realize both the restriction and the height, including uniqueness.

## The few quantities needed about a matching

For a selected matching $A$ let $u_a$ and $v_b$ indicate occupied endpoints in the arrays. The required numbers are

```math
t=\sum_a u_a=\sum_b v_b,\qquad
S=\sum_a a u_a+\sum_b b v_b=\sum_{(a,b)\in A}(a+b).
```

Use one integer selector $`0\le c\le 2p-1`$. Introduce $`0\le w\lt 2p^2`$ with $`c+w=(2p-1)t`$. This permits every selector at positive size, with unique slack, and forces $`c=w=0`$ at size zero. On these choices require zero of the nonnegative expression

```math
V=\sum_{a,b}(a+b)^2 M_{ab} - 2cS + tc^2
  =\sum_{(a,b)\in A}(a+b-c)^2 .
```

The coefficient at each actual edge is fixed. All other terms will use only bit products on a sparse list. Zero forces a common index sum, hence a single diagonal. Conversely every nonempty subset of a diagonal fixes one $c$ and gives zero. There is no assumption that cross-diagonal matchings are disallowed by the row rules.

**Dyadic counts.** For each side independently, let the leaf signal be the vacancy bit, so the count is one minus that bit and the moment is zero. At height $j$ combine adjacent blocks of length $`2^{j-1}`$. Use $`j+1`$ bits for the count $U$ and $`2j`$ for the moment $D$ relative to the start of the block. Require

```math
U=U_L+U_R,\qquad
D=D_L+D_R+2^{j-1}U_R .
```

These ranges suffice even when all endpoints are used. The left root count supplies $t$, and the sum of the two root moments gives $S$. Use ordinary unsigned binary throughout. Take $`h+1`$ bits for $c$, $`2h+1`$ for $w$. For each unordered pair of different selector digits $a,b$ introduce a bit $r$ for $ab$. Enforce all linear equations by sums of squares of their residuals, adding for each such triple the penalty

```math
ab-2ar-2br+3r .
```

For $r=0$ this costs $ab$. For $r=1$ it costs $3,1,0$ at input sums $0,1,2$ respectively. Thus the total $G$ is nonnegative and vanishes exactly at the specified arithmetic data. Given endpoints and $c$ there is at most one zero-cost completion. Replace squares of individual bits by themselves and use the $r$ bits to write $`c^2`$ linearly on $`G=0`$. The three expressions $`G,V,H`$ now require only singles, pairs of signals and the array edges. The coefficients of $H$ are integral after expansion because each diagonal coefficient is triangular and cross coefficients were doubled.

**Size.** At most $`2p+2p\sum_{j\ge1}(3j+1)2^{-j}=16p`$ signals are used by the arrays and trees. Each node's two equations involve at most $`4j,7j`$ signals respectively, counting the variables on both sides. The number of unordered pairs in all these squares is at most

```math
2p\sum_{j\ge1}\frac{(16+49)j^2}{2^{j+1}}=390p .
```

Put $`k=h+1`$. The remaining selector, slack and digit products add at most $`3k+k^2/2`$ signals. The slack equation, digit penalties, $cS$, height and $`tc^2`$ together add at most $`8k^2+3k^2/2+4k^2+k^2/2+k^3`$ pairs. Since $`k\le p`$ and $`k^3\le8p`$ (check $`k=2,3,4`$ then use the ratio), this gives at most $`23p`$ signals and $`510p`$ distinct pairs overall. The large matching array does **not** enter this pair budget.


## Wiring with one aggregate

Use the path principle from [the earlier copy construction](../face-transfer/paths.md) at `7cecdb211e36eaa20dd5b92ace30cbc71a817810`. The [aggregate availability test](../aggregate-ports/availability.md) at `d1b2f9edefd5f2aa8d66fc69f5b2b81c9eae3b5c` also uses simultaneous bindings. Here **every third port** is bound and every product needed individually uses a first port.

For each signal count one incidence for each required pair touching it, plus one for a vacancy signal's array endpoint. Give the signal as many copy labels as this count, with a minimum of two. Allocate all its incidences to distinct first ports of its copies. A link between two port rows allows each its own exit or their mutual pair, with no other choices. Thus both own flags are equal, and the common flag determines the row choices uniquely. A bound port must have own flag equal to its copy bit.

* Along a copy path of length $l$ in labels, link the third port of label $j$ to the second of $`j+1`$ for $`1\le j\lt l-1`$. Link the last two labels by their **third** ports. Bind both ends of every link here. This uses every third port exactly once, makes all copies equal and also works for $l=2$.
* For each product of two different signals link the two allocated first ports. Bind one end, called the source. At the other end the displayed first product now equals the product of the two signals. Leave this second flag unbound.
* At the allocated first port of each vacancy signal allow the own exit or any edge to the opposite array. Bind this port. It exits exactly when the endpoint is vacant. Thus any partial matching across the arrays fixes the vacancy signals.
* Pin padding bits to zero. At every unused row set one fixed exit, different from the own exit at a port. Bind also all third ports of padding bits. No other choices are allowed.

Let $D$ now denote the initial penalty. Count rows making disallowed choices (two for a disallowed pair), add all padding bits, and add the bound-port disagreement sum

```math
\sum_{(i,a)\ {\rm bound}}(x_i+y_{ia}-2z_{ia}).
```

The third-product contribution is exactly $-2T$. This penalty is a globally nonnegative integer on configurations and is zero exactly under the listed rules. The number of labels required, rounded up to a multiple of four, is at most $`2(23p)+2(510p)+2p+3\le1100p`$. Extra labels cause no difficulty. The assigned order of port rows is unchanged. Center rows are among the unused rows. All row labels and all required directions can be printed directly from the public size and orders.

Read each signal at one copy and each pair at its allocated reader. After imposing $`D=0`$ these readings give the displayed quadratic expressions exactly. Next impose $`G=0`$, then $`V=0`$. Each step minimizes a nonnegative affine functional on the current face. Every allowed array subset on one diagonal and the empty choice have **unique** complete configurations by the wiring and the arithmetic. This proves the claimed restriction. The height-minus-ranks face now gives all the asserted ties. Every generator is a vertex since its binary singles, row pairs and exits determine it. Even though $T$ may be larger than one, the exposed simplices have no further generating labels inside them.

**One signed integer direction.** Write $J$ for $H$ minus the rank sum. Take one integer $L$ exceeding the sum of the absolute coefficient sums of $`G,V,H`$ (including constants) plus $`p^3+1`$, uniformly in the ranks. Use

```math
-L^3 D-L^2 G-LV+J .
```

On arbitrary configurations the lower-order terms need not have their intended signs, but the coefficient bound controls their combined magnitudes even there. In fact they involve only binary variables and fixed constants. At the first violation the higher power loses strictly. At fully correct data $`J\le0`$ with equality at exactly the announced prefixes. The empty choice attains zero, including the constants. There is at least a unit gap to each excluded generator. The fixing face uses the same direction with $J$ omitted. One can take $`L=O(p^5)`$, since each linear residual has absolute coefficient sum $`O(p^2)`$, there are $`O(p)`$ squares and the other polynomials have absolute coefficient sums $`O(p^3)`$ in total. The coefficient of $T$ is $`2L^3`$. The array prices are $`-L(a+b)^2`$ minus the ranks, with no disallowed-pair penalty on them. The initial penalty has bounded individual coefficients and $`O(m^2)`$ entries. Indexed printing uses $`O(m^2\log m)`$ bits including the orders. No tie-breaking perturbation is used.

## Why the old display cannot keep even one of these tie sets

For a vacancy signal, consider the terminal link between the two third rows. It has an exit state and a paired state. Even off the fixing face either state can replace the other while the other choices and bits stay fixed. In the old display the score change between the states is a **constant** independent of the rest of the configuration. Only the two rows and their pair change. All their internal readings are affine in the row choices and there is no old product at either third port.

Every simplex includes the empty choice and the full prefix of each diagonal, so both values of every vacancy signal occur. Both terminal states occur among the winners. Any old direction tying all those winners at the top must therefore have zero price difference on each of the $`2p`$ terminal links. At each of the $`p^2+1`$ configurations, change any subset of these links. This gives $`2^{2p}`$ old winners per original label, with no coincidences between labels since the array remains visible. Every nontrivial change violates a bound equality. Thus any such old face contains at least $`(p^2+1)(2^{2p}-1)`$ extraneous configurations. This argument allows the old direction to depend arbitrarily on the entire new price.

Only the actual mixed configuration description was used. Under the host correspondence each winner carries **all** its original cover classes. Extra classes with the same readings neither split a face nor identify different arrays. The proof does not assume uniqueness of a cover.

## Verification boundary

[Prefixes.lean](Prefixes.lean) verifies the moment shift, expansion and vanishing test for the variance, and the equal-cardinality prefix inequality with its exact equality case. [arrays.py](arrays.py) tests the actual sparse polynomials, disjoint port allocations, aggregate disagreement, integer ranges and ranks. It checks the $25$ and $1665$ matching and selector choices at sides two and four, respectively. All $3456$ tuples of orders at side four give distinct simplices, each with $17$ configurations. Larger wiring checks go through side $512$. The counting, asymptotic budget, exposure and old-display arguments are hand proofs. The finite tests enumerate only ordinary matching labels and subsets of a diagonal.
