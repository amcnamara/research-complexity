# Linear directed cost by compressing the two inputs separately

**Claim for review.** There is a uniform family of total relations on the full product of two binary cubes of total length $L$ with

```math
 \mathrm{PPAD}^{cc}=\Theta(L),\qquad
 \mathrm{PPA}^{cc}=\mathrm{SoML}^{cc}=\Theta(\log L),\qquad
 \sup_{K\ \text{field}}\chi_K\le L^{O(1)}.
\qquad (4)
```

Here $`\chi_K`$ counts rank-one terms summing to the all-ones matrix over $K$, each with one answer valid throughout its support. The same list with binary integer weights works for all $K$. Costs use worst-case deterministic local communication plus log vertex count with fixed answers as in [Göös, Kamath, Robere and Sokolov, Remark 9 and Definitions 13–17](https://doi.org/10.4230/LIPIcs.ITCS.2019.38). The exact input, the relation and its answers are common to all four comparisons.

With disjoint input groups dedicated to the successive count layers, the directed cost is $`\Theta(\sqrt L)`$ instead. In both versions local evaluation by each player can read many of that player's own bits. [A second construction](masks.md) gives the same exponents with only logarithmically many local bit probes per gate, at the cost of a nonuniform choice. All these constructions keep the logical incidences. [The obstruction](neighborhood.md) explains why simply deleting incidences is problematic.

## Control and shared witness

Use `2aa4f071a95e742e8a90e30a2b561fbb9d88e469`, especially [the complete logical definition (1)–(4)](../ge-lift-allfields/balances.md), [the moment calculation (7)–(10)](../ge-lift-allfields/moments.md) and [the three graph protocols](../ge-lift-allfields/protocols.md). Set

```math
 r\ge5,\qquad N=2^r,\qquad m=Nr,\qquad k=40r,\qquad D=N/4,\qquad \delta=2^{1-m}.
```

There are $B$ logical bits and $F$ possible answers. Fix their enumeration by blocks, layers, sites and positions. Take the first failed test in this order only if a particular solution is needed. The relation accepts **any** failed test. A test uses at most three logical bits and has one name for all its failures.

* For each graph $`0\le i\lt m`$, match $N$ permanent left sites plus layer $i$ against two copies of layer $i+1$ on the right. Include all edges. The respective layer sizes at zero, the interior and the end are $N+1$, $2N$ and $N$. Boundary layers are permanently active. Each interior site has one activity bit used at every appearance. Each site has its own ordered edge list and private internal prefix bits. Set the initial prefix to zero and the final one to its activity. Each update has integer error $`g_j=s_j-s_{j-1}-e_j`$ on the incident edge $`e_j`$. Every nonzero error is a failure.
* Separately use the same tests on $N+1$ rows against $N$ columns with terminal one on the rows and a free terminal bit per column. Finally include the interval pyramid on $N$ points with true singleton units, each larger interval implied by its two immediate subintervals, and a negative unit at the apex.

With $`x_i`$ active sites in layer $i$, and $`\sigma=1`$ on left gates and $-1$ on right gates, the first block gives the identity

```math
 \sum_{i=0}^{m-1}2^i\sum_{\text{gates in }i}\sigma g_j
   =\sum_{i=0}^{m-1}2^i(N+x_i-2x_{i+1})=1 .
\qquad (5)
```

Indeed the prefixes telescope, each edge cancels and $`x_0-N=1`$, $`x_m-N=0`$. Thus every word has an answer. Let $E$ and $V$ count edges and sites in the first two blocks, with copies counted separately, and $P=N(N+1)/2$. Then

```math
 E\le12mN^2+N(N+1),\qquad
 B=3E-V+2N(m-1)+N+P\le N^5,\qquad F=2E+P+1 .
```

Both $B$ and $F$ are $`\Theta(mN^2)`$. The control uses $k$ fresh binary Index addresses and two-entry tables at each of $B$ positions. This costs $`L_0=3kB=\Theta(N^3r^2)`$ physical bits, with $`\mathrm{PPAD}^{cc}=\Theta(m)=\Theta((L_0\log L_0)^{1/3})`$.

**Logical input to the proof.** We use the control's real functional $Q$ on degree at most $D$ on the formal Boolean cube of dimension $B$. For $`\chi_T(z)=(-1)^{\sum_{j\in T}z_j}`$, $`t=|T|`$ and the indicator $a$ of any whole failure label, it gives

```math
 Q(1)=1,\qquad |Q(\chi_T)|\le N^{2t}\quad(t\le D),\qquad
 |Q(a\chi_T)|\le8N^{2(t+3)}\delta\quad(t+3\le D).
\qquad (6)
```

In particular this uses the **shared** flag convention. The formal counts are $`c_i=N+2^{-i}`$ before the final layer and $c_m=N$. A product of $h$ distinct activity bits in one interior layer has moment $`(c_i)_{\underline h}/(2N)_{\underline h}`$. Collision-free edge monomials collect all their endpoint flags once and divide by $`(N+c_i)_{\underline j}`$ for $j$ edges in graph $i$. At an uncovered site the two copies of a flag enter the opposite sum twice, and the $j$ already used ports each subtract once. With formal opposite count $C$, the remaining relative discrepancy is $`(N+c_i-C)/(N+c_i-j)`$, zero except on the left of the last graph. Prefixes substitute partial edge sums modulo collisions. The other factors use injection moments and reversible interval pebbling. The proof of (6), including the last multiplication by the failure indicator, is inherited at the cited revision. We do not assume existence of a joint probability distribution for these moments.

## New binary inputs

Partition the logical positions into $g$ public groups. For each group use three independent lists of $N$ coefficients in the field of order $`2^k`$, in a fixed polynomial basis. Alice has one list, Bob the other two. Each coefficient consists of exactly $k$ bits and every string is allowed. Lists in different groups occupy disjoint physical positions. No randomness or advice is available to the players.

Inside a group assign distinct field elements to the logical positions in enumeration order, possible since $`B\le N^5\lt2^k`$. For each of the three lists evaluate its polynomial of degree below $N$ at the position's element. Read the three resulting $k$-bit strings as an address word $x$ and two table words $y_0,y_1$. The logical bit is

```math
 z_j=\bigoplus_{b=1}^k y_{x_b,b}.
\qquad (7)
```

Use these bits in all tests above. This is a submatrix of the control obtained by local maps on the two sides. Restricting to a submatrix alone would give no hardness guarantee. The property we use is that **any set of at most $N$ logical positions has precisely the original joint distribution of all three words** under independent uniform physical inputs.

Indeed, in any one group the evaluation map at $t$ distinct points has rank $t$ for $`t\le N`$. Interpolation in degree below $t$ gives a preimage of every tuple, and each fiber has $`2^{k(N-t)}`$ elements. Across groups and between the three lists the maps are independent. In particular the decoded logical bits on these positions are jointly fair. Every legal local pattern remains attainable. Globally the logical word is highly constrained.

Equivalently, complete the list of tested points in each group to $N$ distinct points. Full evaluation is then a bijection between the coefficient lists and a product of the remaining values and the tested ones. [Projection.lean](Projection.lean) proves this splitting given the distinct points and verifies that a normalized bound for products of arbitrary bounded factors on the tested words holds on full inputs by summing over the remaining values. It also checks the final weighted sum over characters from a pointwise expansion.

One can find a defining binary irreducible of degree $k$ by enumerating monic polynomials and trial dividing up to degree $`\lfloor k/2\rfloor`$. Existence of finite fields suffices. Even this crude search is polynomial in $N$ because $`2^k=N^{40}`$. The first such polynomial and the enumeration of points fix the family uniformly. This field serves only for local indexing. It imposes no restriction on the partition field $K$.

The resulting length is $L=3gNk=120gm$. One group suffices. Alternatively take $g=m+2$, one group for the edges and internal prefixes of each graph and the variable flags at its **left** layer, one for the second block and one for the pyramid. A graph then accesses at most its own group and the next for the right flags. It needs only $`O(N\log N)`$ physical coordinates, with one group charged to each graph. The same flag is always evaluated by the same rule. Intermediate choices merge groups.

## Why all labelled rank-one terms remain expensive

Uniform physical inputs $X,Y$ are used only to prove the lower bound. Define $`H(X,Y)=h(z(X,Y))`$, where on the **formal** logical cube

```math
 h(z)=\sum_{|S|\le D}Q(\chi_S)\chi_S(z).
```

We need just two facts about the input map. First, the mean of each nonempty character of size at most $D$ is zero, hence $`\mathbb E H=1`$. Second, for every real rank-one term $M$ on the physical product and every $`t=|T|\le D+3`$,

```math
 \left|\mathbb E_{X,Y} M(X,Y)\chi_T(z(X,Y))\right|
 \le \|M\|_{\max} N^{-20t}.
\qquad (8)
```

Here $`\|M\|_{\max}`$ is the largest absolute entry. To see (8), normalize a nonzero $`M=u(X)v(Y)`$ by the two sup norms, whose product is $`\|M\|_{\max}`$. Average $u$ over each fiber of the projected addresses on $T$, and $v$ over each fiber of the projected table words on $T$. These averages are bounded by one. The fibers are separate Cartesian factors, so **the product of the two averages** gives the conditional average of the normalized term. All other logical positions may depend on these words. No conditioning on them is needed.

By interpolation, since $`D+3\le N`$, the remaining expectation is the uniform binary Index sign calculation on $kt$ addresses. Square the inner average over addresses and average over the tables. Two different address words give zero cross term by flipping one selected table entry that the other word does not read. Equal addresses have probability $`2^{-kt}`$. Cauchy–Schwarz therefore bounds the original normalized correlation by $`2^{-kt/2}=N^{-20t}`$, as in [the control's (12)](../ge-lift-allfields/rectangles.md). This argument allows arbitrary local factors, including dependence on the whole coefficient list.

Now suppose $M$ carries label $a$. Pointwise $`HM=(ha)(z)M`$, even if different local failures of the same test occur on its support. Expand $`ha=\sum_T b_T\chi_T`$ **before** composing with the physical map. Orthogonality on the formal cube gives $`b_T=Q(a\chi_T)`$ for $`t+3\le D`$. In the remaining range, expanding $a$ on its at most three coordinates translates at most eight coefficients of $h$, each from a support of size at most $t+3$. Thus

```math
 |b_T|\le8N^{2(t+3)}
 \begin{cases}
 \delta & t\le D-3,\\[0pt]
 1 & D-2\le t\le D+3,\\[0pt]
 0 & t\gt D+3 .
 \end{cases}
```

This calculation does not use Fourier orthogonality of the full decoded word. Pull the finite sum back term by term, apply (8) and count at most $`N^{5t}`$ supports at size $t$. With $`\rho=N^{-13}`$ we get

```math
 \left|\mathbb E HM\right|
 \le8N^6\frac{\delta+\rho^{D-2}}{1-\rho}\|M\|_{\max}
 \le48N^6\,2^{-m}\|M\|_{\max},
\qquad (9)
```

because $`13(D-2)\ge N`$ and $`N^{-N}=2^{-m}`$. Thus the moment proof needs local uniformity of the **gadget words** only through $D+3$. Fair logical bits alone would permit an encoding computed entirely on one player's side, defeating (8).

For any real labelled sum $`\sum_i M_i=J`$ equal to the all-ones matrix, summing (9) and using $`\mathbb E H=1`$ proves

```math
 \sum_i\|M_i\|_{\max}\ge\frac{2^m}{48N^6}.
\qquad (10)
```

In particular this holds for the number of signed unit rectangles counted with repetitions. The [cost ledger](costs.md) converts (10) into the stated lower bound and accounts for all protocols and all lengths.
