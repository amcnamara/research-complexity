# Moving the substitution anywhere and the cost of a rank test

The [physical pair count](pairs.md) is cheap but depends on a common way of reading the slots. There is a different, layout-independent obstruction for wire substitutions with few repeated variables. Its implementation has a serious cost. I give both the algebra and a lower bound explaining that cost.

## One fixed rank

Use [the representation with one column per port](../l2-escape/bounds.md). Over the binary field let

```math
 v_{w,z}=c_w e_*+\sum_{e\ni w} e_{e,z_e},
 \qquad R(Z)=\dim\langle v_{w,z}:z\in Z_w\rangle .
```

Here $c$ is the fixed singleton charge and the target is $`e_*`$. A coherent row sums to that target. A Bob column gives a functional with value one on the target and zero on all its enabled columns. Hence on both full closures membership of the target is exactly the required sign. No assertion about gap words is needed. The rank is nondecreasing and at most $`1+4v`$.

**Test.** Take the [same binary matrix of logical pairs](pairs.md#the-class) on $n$ variables, with $`t=\lfloor n/2\rfloor`$ pairs. Permit arbitrary host placements and arbitrary constants. The only requirements are a wire substitution sending the whole middle layer of weight $t$ to the correct closures, and $a\ge2$ logical pairs **each of whose variables is used at most once anywhere**. Other variables may have arbitrary repetitions. In particular, this class allows every map with at most $`o(n)`$ repeated labels. It does not prescribe a guest graph, known syntactic form, visible projection, filling, or behavior outside the layer.

Freeze one member on in each other pair and put a possible leftover bit at zero. Quotient by all now constant enabled columns. Write $u$ for the target modulo this subspace. For each free pair write $`v_i,w_i`$ for its two columns in the quotient, treating an absent occurrence as zero. On the remaining layer every transversal is a no. Fix the transversal selecting all $`v_i`$. Its span omits $u$. For any $i$ and any other $j$, the word adding $`w_i`$ and dropping $`v_j`$ is a yes on this same layer. Thus

```math
 u\in\langle w_i,\ v_l\ (l\ne j)\rangle
 \quad\text{for every }j\ne i .
```

The $`v_i`$ are independent. Otherwise some $`v_i`$ is redundant. The transversal switching that $i$ to $`w_i`$ would span $u$ by the displayed inclusion, a contradiction. In each displayed representation $`w_i`$ must be used. The unique expansion of $`u+w_i`$ in the independent transversal therefore has coefficient zero at every $`j\ne i`$. Its coefficient at $i$ must be one, again by the switched transversal. Consequently

```math
 w_i=u+v_i\quad\text{for every free pair}. \qquad (13)
```

The argument also rules out absent occurrences. The quotient rank of the original no is $a$. Double any $`\lfloor a/2\rfloor`$ free pairs and add one singleton if $a$ is odd. This yes has rank $`\lceil a/2\rceil+1`$ by (13) and independence of $u$ from the transversal. Adding back the common constant rank, we have

```math
 R(N)-R(Y)=\lfloor a/2\rfloor-1 . \qquad (14)
```

In particular $`\lfloor R/\lceil\log P\rceil\rfloor`$ blocks (1) on **all** such maps simultaneously whenever the right side is at least $`\lceil\log P\rceil`$. This works for every fixed positive power below one with almost all variables used once, even if membership in the equal-weight two-vertex task is required as well. Nonvacuous examples come from [the single-occurrence span routing](../l2-residual/span.md) or the direct arm construction. The calculation is over positions of the **actual host**, regardless of how one found their images.

The binned rank is an increasing integer with $`O(P/\log P)`$ values. All its thresholds have an elementary monotone implementation with at most $`O(P2^P)`$ binary gates by enumerating independent sets and collecting the conjunctions by size. The [level circuit](pairs.md#physical-circuit-and-legal-continuation) uses one NOT per binary digit and linear additional size in the number of values. The same row enumeration and identity wrappers give a legal unrestricted-size continuation. This is not a circuit at the required cap.

## A cheap producer cannot order even large gaps by this rank

Here is a quantitative limitation that applies to every actual producer network of size at most $`P^8`$, regardless of the continuation. The lower bound uses **one additional external Boolean result** below, separate from the checked family theorem. The stronger choice of $L$ also uses the minor theorem.

* Without a minor premise fix any $`0\lt\lambda\lt1/2`$ and take $`L=\lfloor P^\lambda\rfloor`$.
* With [Chuzhoy and Nimavat v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3), take $`L=\lfloor v/\log^{10} P\rfloor`$.

At all large orders **some** positive $Y$ and negative $N$ satisfy

```math
 R(N)-R(Y)\ge L-1,\qquad p(N)\le p(Y). \qquad (15)
```

Both words admit [the six equal-weight wire witnesses](../l2-residual/span.md#six-equal-weights) at individual weights in $`[3v,6v]`$. They need not come from one common pair product or have equal weights to each other. In particular the rank test proposed after (14), even if only required to have its ordering on those products, **cannot** be the transcript at the assigned cap.

### An arbitrary full row rank predicate in the variation of $R$

Take a binary matrix $M$ of width $w$ and full row rank $h$, with $`h\le w`$. Let $`M_x`$ retain its enabled columns. On one guest, with free values $`z_1,\ldots,z_h`$ and one bit $`y_i`$ per column, express the homogeneous system

```math
 y_i=\sum_j M_{ji}z_j,\qquad y_i=0\ \text{if }x_i=1 .
```

Use equality and binary parity trees as before with the unary restriction at its own endpoint. Put a free end at each free input. The first equations without the restrictions relay every assignment to $z$ uniquely through the circuit. Wires are edges. At a degree-one permission vertex the local system has no equation when disabled, and the equation setting its incident bit to zero when enabled. Handle zero columns with the equation $`y_i=0`$ at their producing end. Use $L$ disjoint copies, all controlled by the same $x$. Add two disjoint spare edges. Embed a subdivision with $`O(Lw^2)`$ original vertices plus edges, imposing equality on extra relays.

There is an important change to the [ordinary span embedding](scores.md#choose-permission-sites-after-routing). At each used vertex include the zero tuple and the **coefficient rows** of its homogeneous equations, extended by zero on spare incidences. We do not list the solutions to the equations. In particular the permission port adds one tuple on input one. The ranks below measure the equation space itself.

To compute the resulting rank, project both address basis vectors of each edge to the same coordinate and retain the target coordinate. The images of one column per nonempty vertex are independent. A dependence has to be constant across edges by the incidence equations and the all-vertex sum has first coordinate one. Thus the full rank is the number of nonempty vertices plus the dimension generated by within-vertex column differences. The latter differences use the independent vectors $`e_{e,0}+e_{e,1}`$, one per edge. Relative to the zero tuple, the routed part is precisely the row space of the homogeneous equations. By rank-nullity its dimension is the number of routed edge variables minus $`L(h-\mathrm{rank} M_x)`$, because each remaining input assignment to $z$ has a unique extension in each copy.

Give every unused vertex the zero tuple. On the first spare edge give one endpoint a hole and the other both values of this bit, with all spare incidences zero. On the second edge use singleton zeros. Denote this host word by $`N(x)`$. Add the zero tuple at the hole to get $`Y(x)`$. Thus $`N(x)\subseteq Y(x)`$, the former is below a Bob column by the hole and the latter contains the all-zero address row. Their ranks satisfy for one constant $C$,

```math
 R(N(x))=C+L\mathrm{rank} M_x,\qquad R(Y(x))=R(N(x))+1 . \qquad (16)
```

Fillings preserving these equations are available. At unused vertices add tuples to reach any size through eight. On extra relays add tuples whose two routed coefficients agree, keeping the original zero and equation tuples. All new differences there are sums of the old equality row and vectors on spare edges. Hence the entire additional subspace is generated on spare edges alone, with dimension independent of $x$. Do not fill the two spare components. Initial size is at most $`2v+O(Lw^2)`$. The capacity is at least $`8(v-O(Lw^2))`$. Set the all-off negative weight to $`4v`$. Then the two weights are $`4v+L|x|`$ and one higher. For $`Lw=o(v)`$ both lie in the claimed range.

For the negative witnesses, vary the endpoints of the first spare edge by the two-vertex product using one port per value and keeping the other incidences zero. The original hole column gives $`N(x)`$. For the positive witnesses use the second spare edge and recover $`Y(x)`$ on the zero row. Outside either varied edge all remaining tables contain zero. Thus both rows lift, opposite columns are covered by opposite addresses on one slope, and hole columns by the corresponding hole. All six images use two ports at the varied endpoints. These are genuine wire witnesses for each word.

### Apply a hard full row rank matrix

Following [the full rank input in the basis work](../l2-basis-gap/exchanges.md#completing-the-scalar-count), I use [Cavalar, Fabris, Mukhopadhyay, Srinivasan and Yehudayoff, v1, Theorem 4.16 and proof, printed page 28](https://arxiv.org/pdf/2512.19515v1#page=30), with the [definition of the Boolean function](https://arxiv.org/pdf/2512.19515v1#page=6). For every sufficiently large $t$ put $`m=\lceil t^{3/2}(\log t)^2\rceil`$ and $`b=\lceil\log_2 m\rceil`$. There is a binary matrix of $`h=bt`$ rows and $`w=bm`$ columns whose full row rank predicate requires monotone Boolean size at least $`2^{w^{1/3-o(1)}}`$ on **all** words. This is used as a premise. Use the first such width at least $`(\log P)^4`$. Consecutive ratios tend to one so $`w=(\log P)^{4+o(1)}`$ and the lower bound exceeds $`P^8`$.

For the smaller $L$, $`O(Lw^2)`$ fits [the sparse tile routing](adaptive.md#place-dispersed-sites-with-no-minor-premise). Indeed choose a guest size exponent strictly between $`\lambda`$ and half and a tile exponent strictly between that guest exponent and its complement. No special unary placement is required. For the larger $L$, $`Lw^2=o(v/\log v)`$, fitting the cited minor theorem with median subdivision. In either case (16) holds on the same host.

If (15) failed, for every full rank $x$ and deficient $y$ we would have $`p(N(x))\gt p(Y(y))`$. Since $`p(N(y))\le p(Y(y))`$, one integer threshold of $`p(N(\cdot))`$ would decide full row rank. Use the [fixed comparison](scores.md) with its tie answer set to one for the first accepting integer. This costs no more binary gates than the original physical size, and $`x\mapsto N(x)`$ uses only wires and constants. This contradicts the threshold cost above. The inclusion step matters because the two endpoint families have different constants.

## What this rules out

Equation (14) obstructs near-single-occurrence embeddings for a **hypothetical** global rank producer, independently of location. Equation (15) excludes that producer at the actual gate cap under the stated external premise. It gives only one ordered pair of witnesses. It does not produce a matrix substitution whose **entire** yes and no sets are ordered. A different producer could depend on finer structure than rank, and repeated variable ports need not obey (13). Neither (14) nor (15) answers the general wire question.

## A cut for a whole cube under a within-sign order condition

We can turn the last argument into a **single input map** if the actual transcript respects large rank differences on each closure separately. No claim about the relative ranking of different signs is assumed.

Fix any designated tuple per vertex and call the other positions visible. Let $`0\lt\epsilon\lt1/4`$ and $`\epsilon\lt\lambda\lt1/2`$. Put $`n=\lfloor P^\epsilon\rfloor`$, $`L=2\lfloor P^\lambda/2\rfloor`$. Suppose that on each one of the two closures the following implication holds for pairs with equal visible labels.

```math
 R(Z')-R(Z)\ge L/3\quad\Longrightarrow\quad p(Z')\ge p(Z). \qquad (17)
```

At size at most $`P^8`$, under the same external full row rank lower bound, every $n$-column span instance then admits a common cut on the **entire cube**. There is no NOT-count hypothesis and no minor premise for (17).

Indeed, next to the $L$ homogeneous blocks put an ordinary nonconstant live $n$-column span guest on its own wires $z$. Here use the [solution tables and positive permissions](../l2-residual/span.md#route-once-with-spare-paths) in this guest only. The two spare components are now the edge and path from that construction instead of two edges. Use the [sparse tile proof](adaptive.md#place-dispersed-sites-with-no-minor-premise) with guest exponent strictly between $`\max(\lambda,2\epsilon)`$ and half, which allows $`O(Lw^2+n^2)`$ vertices plus edges. Give all varying unary endpoints prescribed, mutually nonadjacent sites by choosing one vertex in five times as many good tiles and keeping a greedy independent set. Subdivide the ordinary guest edges twice. Translate coherently so that in each guest all variable permissions are at the designated hidden ports. This permutes the two basis coordinates of each translated edge and preserves $R$.

Given possibly separate inputs $`x_1,\ldots,x_L`$ to the homogeneous blocks, write $`Z(x_1,\ldots,x_L;z)`$ for the result. All words are promised with the sign of the live guest. Each homogeneous block has the zero solution before translation, and the negative witness can ignore all of them. The [same product witnesses](../l2-residual/span.md#six-equal-weights) work at interior weights with fixed filling on unused vertices. Indeed all homogeneous tables can stay constant at the tested word, since they contain zero in both negative exchange assignments before translation. They need no padding. The sparse routing uses $`o(v)`$ vertices. The dimension calculation gives

```math
 R(Z(x_1,\ldots,x_L;z))
 =C+g(z)+\sum_{i=1}^L \mathrm{rank}\,M_{x_i},
 \qquad 0\le g(z)\le n. \qquad (18)
```

All local tables are nonempty. Differences from distinct guests lie on disjoint edge sets. A solution table need not contain zero, but one can subtract any baseline tuple in that table and still use independence of the projected columns. Take $`g(0)=0`$ by absorbing the constant rank. Each live permission adds at most one dimension.

For the lower-bound test tie the $L$ blocks to a single $x$. Write $`N(x)=Z(x,\ldots,x;0)`$ and $`Y(x)=Z(x,\ldots,x;1)`$, with constant extremes in the live guest. The threshold argument for (15), using $`N(x)\subseteq Y(x)`$, gives some full rank $x$ and deficient $y$ with $`p(N(x))\le p(Y(y))`$. For the actual map untie the blocks. Fix half to a basis of $M$ and half to all but one column of that basis. Let the live input $z$ vary. Every resulting rank exceeds that of $`Y(y)`$ by at least $`L/2-n`$, and is below that of $`N(x)`$ by at least $`L/2-n`$. These gaps exceed $`L/3`$ for large orders. All visible labels agree. Thus (17) at the respective signs gives

```math
 \max_{\rm no}p(Z)\le p(N(x))\le p(Y(y))\le\min_{\rm yes}p(Z).
```

Freeze this one map. Its comparison has size at most the original size.

**Consequence for every small separator.** In fact (17) must fail. Use as live instance a direct sum of $h$ copies of $M$ with the successive standard basis targets, one bit per column occurrence. The target is their concatenation. This fits since $`hw`$ is polylogarithmic in $P$ and extra zero columns are harmless. A monotone circuit for this entire live function with all copies fed by the same $w$ input wires would decide full row rank, contradicting the same lower bound. Thus for every proposed designation, every separator at the cap, even with unrestricted NOTs, has two words of **the same sign** with every visible label fixed, lying on the wrong side of (17). The words can be taken among the product-covered images above. This is a necessary variation in transcripts. It is not a negation lower bound.
