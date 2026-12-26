# Independent check of the simultaneous regular family

**Confirmed.** For each integer $`n\ge512`$, write $`q=\lfloor n/8\rfloor`$. The construction at `d4337517778b933262517898188bfa71777b55a6` gives one explicit unsatisfiable CNF with $`N=\Theta(n^3)`$ variables and $`4N/3`$ distinct clauses. Every clause uses three distinct variables and every variable occurs exactly four times.

| System on this CNF | Width or degree | Cost excluding the input |
|---|---|---|
| Resolution | Width at most six | $`O(n^2)`$ inferences |
| Unary Sherali–Adams | Degree at most 15 | $`O(n^2)`$ units including slack and side terms |
| Binary integer Nullstellensatz | Degree at most 15 | $`O(n^3)`$ terms and $`O(n^4)`$ bits including names and side terms |
| Unary integer Nullstellensatz | Unrestricted | Minimum $`2^{\Theta(n)}`$ units |

For a finite real identity equal to one everywhere, each term must specify a violated clause and may add arbitrary literals of either polarity on any formula variables. Discard conflicts, collapse repeated literals and merge identical cubes, keeping one eligible source. With $S$ nonzero cubes and absolute coefficient sum $L$, I get the requested alternative

```math
 S\ge(4/3)^{q/(16\cdot1682)}
 \quad\text{or}\quad
 L\ge 2^{\lfloor n/2\rfloor-q}. \qquad (1)
```

There are no proof extensions, approximation or degree limit in (1). For integer proofs the merged mass dominates support and cannot exceed the paid unit cost. The exponent in each branch is linear in $n$ for large $n$.

**Scope and exposure.** I pinned all nine default files of `ge-unary-three`, including [the split](https://github.com/amcnamara/research-complexity/blob/d4337517778b933262517898188bfa71777b55a6/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-three/split.md), [the occurrence transformation](https://github.com/amcnamara/research-complexity/blob/d4337517778b933262517898188bfa71777b55a6/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-three/four.md) and [the simultaneous claim](https://github.com/amcnamara/research-complexity/blob/d4337517778b933262517898188bfa71777b55a6/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-three/simultaneous.md). The inherited sources I used are the [cut calculation](https://github.com/amcnamara/research-complexity/blob/b3788bc41e1a5b2d212d3f32ed863d4c45555867/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/reports/2026-12-26-062058-ports.md), the [matching core](https://github.com/amcnamara/research-complexity/blob/604a353e62029a5818e4719f4b43290ac5fbd43d/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-diagonal/core.md) and the [three raw components](https://github.com/amcnamara/research-complexity/blob/0678f4e969e162e882d25e0ae2932376702c2740/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-simultaneous/product.md). I reviewed only the stated simultaneous regular family.

I froze the test and prior exposure before this disclosure. I knew the count constructions, including the [previous width-eight review](https://github.com/amcnamara/research-complexity/blob/89ab9a7ee8178a91e761f0398da423635e6df894/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-ten/review.md) and [communication review](https://github.com/amcnamara/research-complexity/blob/0907c77504439d80291de3e4d25020154f0e0651/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-eleven/review.md). I reuse signed interpolation, an injection comparison and an open-path test. Here the adverse case is a single mixed term testing many auxiliary bits with correlated values. I check it by a second completion that needs no random direction, and count restrictions by permutations. I separately check exact incidence counts, formal twin costs and a Resolution trace without weakening.

## One input and its counts

Use three components on disjoint variables. For a matching link put one cut at every port. A cut runs from its activity to zero with one step per opposite port. Its internal bits are private. Number slots starting at one. Forbid every ascent. At each pair of ports forbid every full local pattern on the two steps in which exactly one descends. Substitute constants, dropping impossible patterns. The clauses are the negations of these forbidden cubes.

* **Chain.** Write $`C_0=n+1`$ for that many permanent ones and $`C_i`$ for the sum of $`2n`$ new activity bits at each $`1\le i\le n`$. Link the previous layer and $n$ permanent ones to two copies of the next layer. Copies have separate cuts and the same activity. Link the last layer to $n$ permanent ones.
* **Optional link.** Link $`n+1`$ permanent rows to $n$ columns with individual activity bits $`z_v`$.
* **Pyramid.** Give every interval of $`[1,n]`$ a variable. Require singleton truth, truth of an interval given both immediate subintervals, and falsity of the apex.

An internal cut bit meets two steps. An activity meets at most three, including the two copies. A step has at most one ascent pattern and six mismatch patterns. Hence occurrence is at most 21. A pyramid variable meets at most three clauses. Every raw clause has between one and four distinct variables. In particular at the stated sizes every step has an internal variable and the opposite cuts in a pair have separate variables. Every internal position participates in a mismatch pattern and so does every nonconstant activity. The chain has order $`n^3`$ internal positions, the other components order $`n^2`$ each.

### Lifting and splitting

Replace each raw variable by the parity of two fresh coordinates. A raw violation of arity $r$ has $`2^r`$ lifted words of length $`w=2r`$. Use consecutive pairs. For $`w=2`$ take both values of one fresh pad to give two triples. Otherwise put the first pair and last pair in whole blocks, with singleton positions between them. There are $`a=w-2`$ blocks. Give this word its own switches $`s_1,\ldots,s_{a-1}`$, with $`s_0=1,s_a=0`$. Forbid

```math
s_{j-1}=1,\qquad s_j=0,\qquad
\text{all positions of block }j\text{ agree with the word}. \qquad (2)
```

Each forbidden cube has three variables, including at the ends. Each parity coordinate in a long word occurs once, and twice for a padded word. Its total number of uses satisfies $`1\le d\le21\max(16,4)=336`$.

### Copies and filling

For each parity coordinate use its representative $`r_0`$, then one leaf $`p_j`$ and new relay $`r_j`$ per use. Put the leaf in that triple. Require the implications around

```math
r_{j-1}\longrightarrow p_j\longrightarrow r_j\longrightarrow r_{j-1}.
```

For each edge from $u$ to $v$ give five private variables $`t,a,b,c,d'`$. Use $`\neg u\lor v\lor\neg t`$ and the six clauses of [Berman, Karpinski and Scott, §2.1](https://theory.cs.uni-bonn.de/ftp/reports/cs-reports/2003/85249-CS.pdf#page=3)

```math
\begin{array}{lll}
(t\lor a\lor\neg b)&(a\lor b\lor\neg c)&(b\lor c\lor\neg d')\\[0pt]
(b\lor c\lor d')&(t\lor\neg a\lor\neg d')&(t\lor\neg a\lor d').
\end{array}
```

With $`t=0`$ the last pair forces $`a=0`$, then $`b=c=0`$ and a contradiction on $`d'`$. With all five true the seven clauses hold whenever the edge implication holds.

The two end relays each have degree two even for $`d=1`$. Interior relays have four uses, leaves three, switches and pads two. The five private variables have counts $`4,4,4,3,4`$. For each missing incidence at $x$ add a new set of five variables, called $`a,b,c,d,e`$ locally. Use $`x\lor a\lor b`$ and the six positive triples remaining after omitting one of $`a,b`$ and one of $`c,d,e`$. The new counts are all four and filling the five with ones always works. Original triples have unique leaves. Enforcers and fillers have private names and their internal clauses are distinct. These facts also rule out repetitions between the three types.

Let $H$ count the parity coordinates, $Z$ all switches and pads, $D$ all leaves and $T$ the split triples. Thus $`3T=D+2Z`$. Before filling there are $`H+Z+17D`$ variables and $`T+21D`$ clauses. The missing incidences total $`4H+2Z+4D`$ from relay ends, switches and pads, leaves and the one shortage per enforcer. Consequently

```math
N=21H+11Z+37D,\qquad
T+21D+7(4H+2Z+4D)=4N/3. \qquad (3)
```

These formulas give $`\Theta(n^3)`$ variables, with $`O(n^2)`$ in each of the two smaller components. Indexed nested loops over ports, local patterns, words, uses and fresh names print the CNF in polynomial time. Its indexed input costs $`O(n^3\log n)`$ bits separately.

## Three short proofs and the unary upper bound

### Raw arithmetic

Descents minus ascents sum to the activity of a cut. At every pair of ports take the left descent indicator minus the right one, expanded in the mismatch patterns with signs. Correct for ascents with sign minus on the left, plus on the right. This gives the difference of the two activity sums by bare violations on every assignment, even with inconsistent cuts. The chain therefore gives

```math
\sum_{i=1}^n 2^{i-1}(C_{i-1}+n-2C_i)+2^n(C_n-n)=1. \qquad (4)
```

The optional link gives

```math
n+1-\sum_v z_v=1+\sum_v(1-z_v). \qquad (5)
```

Use the signed violation sum in (5) with its displayed nonnegative slack. The counts are $`O(n^3)`$ terms with magnitudes at most $`2^n`$ in (4) and $`O(n^2)`$ signed units in (5).

### Transport through inconsistent assignments

Lift each violation by summing its parity words on the representatives. For slack lift each $`1-z_v`$ to the two corresponding parity words on representatives and leave it there. To transport a violation we must pay for disagreement of copies as well as arbitrary switch values.

For a directed edge, $`u(1-v)`$ is a sum of at most 17 units extending actual violations. Use $`u=1,v=0,t=1`$ as one. For $`u=1,v=t=0`$ enumerate the 16 settings of the other four private variables. Each forces a violated enforcer clause. Degree is at most seven. On a triangle in cyclic order $`u,v,h`$,

```math
u-v=u(1-v)-v(1-h)(1-u)-h(1-u)v.
```

The last two unsigned products partition $`v(1-u)`$. Thus one oriented difference uses at most 51 signed units of degree at most eight, and reversing the difference changes just the signs. To reach leaf $`p_j`$ from $`r_0`$ telescope across the reversed closing edges through $`r_{j-1}`$ and the last opening edge. This costs at most $`51j`$ units, with $`j\le336`$.

For required literals $`b_i`$ on representatives and $`c_i`$ on their corresponding leaves, subtract the two products by replacing positions one at a time. The correction at position $i$ is

```math
 \left(\prod_{h\lt i} c_h\right)(b_i-c_i)
 \left(\prod_{h\gt i} b_h\right).
```

Complemented positions reverse the difference sign. Other positions involve distinct coordinates disjoint from the correcting triangle. The resulting degree is at most $`w-1+8\le15`$. For a padded pair first expand over the pad's two values since the leaves in the two triples can differ. Keep that pad fixed in each correction. This costs degree at most ten.

After replacing the coordinates of a long word, partition the full leaf word by the **first** switch zero, including the fixed last zero. For a fall at $j$ require all earlier switches one and the current one zero. This extends (2) at degree at most $`2w-3\le13`$ regardless of later rises. Doing the copy correction before this partition is essential for the degree count. Each raw occurrence now costs a constant number of terms at its original magnitude. In particular (4) lifts to an exact refutation on the regularized input, proving unsatisfiability. Equation (5) lifts with $`2n`$ additional nonnegative slack units. Negative violation units can also move to the slack side if required.

### Formal side equations

The resulting cubes use distinct variables. In each word replace the formal twin $`\bar x`$ by $`1-x`$ and save multiples of $`x+\bar x-1`$. For a suffix with formal product $F$ and substituted product $G$, the step is

```math
\bar x F-(1-x)G=(x+\bar x-1)F+(1-x)(F-G).
```

An unbarred position only multiplies the saved terms. A barred one adds one term and at most doubles the old list. The original unit and all side units together cost at most $`2^d`$ at word length $d$, each of degree at most $d$. This applies to the slack words too. The remaining substituted polynomial identity is formal by multilinear uniqueness, since each word is squarefree in the underlying coordinates. Subtract the saved differences on the appropriate side. No further Boolean reductions are needed.

This preserves the two arithmetic term bounds up to an absolute constant, including all equation multiples. For (4) the source indices and literal names take $`O(\log n)`$ bits per term and coefficients $`O(n)`$ bits including sign, even after adding polynomially many. The binary proof takes $`O(n^4)`$ bits. Expanding it by units gives $`O(n^3 2^n)`$ unary size. The binary list, unary Sherali–Adams list and Resolution trace can all be produced in polynomial time by the local constructions. A competing formal proof of any degree can be evaluated directly, making the side equations zero without a cost increase.

### Resolution using only binary resolution steps

Within the pyramid component derive $`b\lor c`$ from the third and fourth enforcer clauses. Resolve with the second to get $`a\lor b`$, then with the first to obtain $`t\lor a`$. The remaining pair implies $`t\lor\neg a`$. Derive the unit $t$ and then the unpadded edge in six steps total. The three edges in a triangle cost 18 steps. Keep both implications between the representative and the latest relay. From those derive both directions for the next leaf and relay in at most four more resolutions, two on the first triangle. Replace each copied position by its representative in one resolution.

For a padded pair resolve on the pad. For a split word successively resolve on the switches. An exposed prefix together with a remaining switch fits within the original six positions. This recovers the clauses forbidding each lifted pyramid violation.

Here is an elimination without weakening. For a predecessor pair $`a,b`$, the already derived clauses $`a\lor b`$ and $`\neg a\lor\neg b`$ prohibit even parity. Suppose the two other clauses are $`a\lor\neg b\lor W`$ and $`\neg a\lor b\lor W`$. Two resolutions on $b$ give $`a\lor W`$ and $`\neg a\lor W`$, and one on $a$ gives $W$. For each forbidden even word of a consequent, eliminate its first predecessor pair once for each odd word of the other pair, then eliminate the latter. All four starting combinations are precisely recovered rule clauses. This takes nine steps per word, starting from the singleton requirements and proceeding by interval length. At the apex the negative unit supplies the two remaining words, so three final steps give the empty clause.

With the counts $H,D$ of (3) restricted to the pyramid, $`U=n+1`$ raw unit rules and $`J=n(n-1)/2`$ internal rules, this trace takes

```math
23D-2H+2U+42J+3
```

steps. Indeed $`D=8U+48J`$, and each internal rule has eight long words requiring three switch eliminations each and two consequent words requiring nine steps each. Only the pyramid clauses enter this proof. The other arithmetic upper bounds likewise use their own components of the very same CNF.

## A signed test on the raw conjunction

This step is before parity and the gadget clauses. I bound positive products first and expand negative literals just once. The argument also accounts for queries at both ends of one matching edge.

### Signed matching weights

Put $`c_i=n+2^{-i}`$ for $`0\le i\le n`$. Independently in each nonconstant layer average a function uniformly on all bit strings of Hamming weight $t$, then interpolate those averages at $`c_i`$ on the nodes $`0,\ldots,2n`$. This is a signed average of mass one on genuine assignments. With $`(x)_{\underline h}=\prod_{j=0}^{h-1}(x-j)`$, its value on a product of $h$ distinct flags is

```math
 \frac{(c_i)_{\underline h}}{(2n)_{\underline h}}.
```

This follows by counting at the integer ranks and polynomial interpolation. Inserting the layer sum multiplies the value by $`c_i`$ provided $`h\lt2n`$, by interpolating the polynomial of degree at most $`h+1`$.

In each chain link let $F$ denote the formal left total obtained from these counts. Given the flags let $a,b$ count the available ports on its sides. Mix uniform partial matchings of sizes $`0\le t\le\min(a,b,q+1)`$ by signed weights with factorial moments

```math
\mathbb E (t)_{\underline s}=
\frac{(a)_{\underline s}(b)_{\underline s}}{(F)_{\underline s}},
\qquad 0\le s\le\min(a,b,q+1).
```

The equations have triangular matrix with diagonal $`s!`$ including normalization at zero. Conditioned on size $t$, the probability of containing $s$ specified disjoint available edges is $`(t)_{\underline s}/((a)_{\underline s}(b)_{\underline s})`$. Thus their signed inclusion weight is $`1/(F)_{\underline s}`$. Incompatible or unavailable selections have weight zero. For the optional link take all ports available and $`F=n`$. Assign its column bit $`z_v`$ the actual indicator of use of that column.

Use the product of the link laws given the flags. On each matching place a matched port's descent at its partner, an unmatched active port's at slot one, and keep inactive cuts zero. Every internal cut bit after step $j$ is the sum of the incident edge indicators in slots strictly after $j$. For port activity $`X_p`$, edge indicator $`e_{pv}`$ and descent $`D_{pv}`$ we have

```math
R_p=X_p-\sum_v e_{pv},\qquad
D_{pv}=e_{pv}+1[v\text{ first at }p]R_p. \qquad (6)
```

The optional right residual is identically zero. The optional left residual and both chain residuals still require checking under multiplication.

### Control under arbitrary probes

For a positive product $M$ of at most $q$ required edges and chain flags, a collision persists under further tests and costs zero. Otherwise its moment $`\mu(M)`$ is the product of inverse falling factorials times the flag moment with all required endpoints included. Repeated flags are charged once across links and copies. Through $`q+1`$ factors there are at most $`2q+2\le n`$ required flags. Successive ratios are in the unit interval, so adding a flag cannot increase the nonnegative value.

In a chain link, suppose $M$ uses $s$ edges there and leaves $p$ uncovered. For opposite formal total $K$,

```math
\mu\left(M\sum_v e_{pv}\right)
=\frac{K-s}{F-s}\mu(M X_p). \qquad (7)
```

Each unused opposite port adds its activity and the denominator $`F-s`$. Sum its flag over the entire opposite list first, using the layer rule with at most $`2q+1`$ forced bits. Then subtract one for each occupied opposite port, whose activity is already forced. The two copies count twice in the list, including when just one is occupied. At a covered port the edge sum agrees with its activity under $M$.

On the right $`K=F`$. On the left use $`c_{i-1}+n=2c_i`$. The two totals agree except at the terminal link, where $`F-K=2^{-n}`$. The denominator is at least $`n-q\ge1`$. Consequently any subset of incident edges extends $M$ at total moment at most $`\mu(M)`$, and $`\mu(MR_p)`$ vanishes except at the left terminal ports where it lies in $`[0,2^{-n}\mu(M)]`$. Replacing each positive internal cut test by its sum one at a time therefore gives total moment at most one and the same residual bound with factor $`2^{-n}`$. A repeated edge or a test at the opposite endpoint is covered by the covered-port case.

For the optional link every positive cut or activity query expands into a subset sum. A compatible product of $`s\le q`$ distinct selected edges has signed value at most twice its probability under a genuine uniform injection of all $n$ columns into the $`n+1`$ rows. The ratio is

```math
\frac{(n+1)_{\underline s}}{(n)_{\underline s}}
=\frac{n+1}{n+1-s}\le2 .
```

Collisions vanish for both laws. Under the injection the full positive product is Boolean, so comparison at the leaves costs a factor of two once for the entire product. For each uncovered row the $`n-s`$ available extensions have relative weight $`1/(n-s)`$, giving zero integrated residual. Covered rows are automatic. This calculation allows negative slack expectation, for example $`\mu(1-z_v)=-1/n`$.

### Pyramid and mixed violations

Give a positive pyramid monomial value one if a singleton-to-apex path avoids its marked intervals, zero otherwise. Extend linearly in the squarefree basis. An interval is closed to such paths precisely when marked or when both its immediate predecessors are closed. Marking a consequent with both predecessors marked changes no closure status.

If adding a singleton mark newly closes an interval, at least its length in marks now lie inside it. Induct from the singleton. A larger newly closed interval contains a newly closed immediate predecessor. The induction bound there omits the other endpoint. Grow a path from that endpoint to the interval keeping the endpoint throughout. Closure forces a further mark on this path, outside the predecessor. Hence below $n$ marks no singleton addition can newly close the apex. The two terms of any failed implication or singleton test times a positive product therefore agree in value and cancel in budget. A positive product containing the apex has value zero.

Form the product functional $Q$ on the three blocks and extend linearly. It has $`Q(1)=1`$. A raw violation refinement $W$ of width at most $q$ has zero value for an ascent by the cut support. For a mismatch at $p,v$ it satisfies $`W=\pm W(D_{pv}-D_{vp})`$ pointwise, since the source fixes both descents. By (6) the shared edge cancels. Even if both slots are first, only the left terminal defect can have nonzero integrated value after multiplication. Expand the negative literals of $W$ into at most $`2^q`$ signed positive products. Each has chain residual cost at most $`2^{-n}`$, optional cost at most two and pyramid cost at most one. For an optional mismatch the result is zero. For a pyramid source expand just the further literals and use the cancellation above. Repeated source literals are removed first. Thus

```math
 |Q(W)|\le 2^{q+1-n}\le2^{-\lfloor n/2\rfloor}. \qquad (8)
```

The bound permits arbitrary mixing of components and incurs no extra charge per repeated port. It suffices for the raw premise in the pin.

## Pulling back an unrestricted proof

**Projection first.** Identify every relay and leaf with its representative and fix all enforcer and filling variables to one. Keep switches and original pads. Every new auxiliary clause is now satisfied, all copied triples become the intended split clauses, and the image of each refinement is zero or a single cube extending its projected source. Opposite requirements on a common copy vanish. Equal requirements coalesce. Merging after this substitution can only decrease $S$ and $L$. In particular the potentially very large number of forced or duplicate coordinates in a term gives no independent trials.

**A different completion.** For each raw variable choose independently two fair seed bits, a coordinate in its parity pair and a value to pin there. The other coordinate is the raw variable XOR the pinned value. Set the pad of a lifted unit to that pair's pinned value as a constant. For each longer word define the falling block as follows.

1. If the pin at the first pair differs from the word, choose the first block.
2. Otherwise if the pin at the last pair differs, choose the last block.
3. Otherwise take the first block with a position differing from the word, defaulting to the last block.

For chosen block $j$ set $`s_i=1[i\lt j]`$. Only block $j$ can violate (2). A selected mismatch satisfies its clause, so any surviving violation implies the whole lifted word and therefore the raw violation. Both padded clauses have the same source implication. This is one map from the whole raw cube, common to all terms. Each output depends on at most four raw bits for each seed.

**Which literals can be forced false.** Use the following sets of raw variables to index the seed bits for a sufficient event killing a prescribed literal.

| Literal tested | Raw variables for the event | Two seed bits to vary |
|---|---|---|
| Parity coordinate | Its own variable | Chosen coordinate and value |
| Pad | Its own variable | Chosen coordinate and value |
| Internal switch | First and last pairs of its word | The two pinned values |

For a coordinate, one of the four choices pins it oppositely. For a pad, two of the four values of the seed pair work. To kill a requirement of switch one, force a first pinned mismatch. To kill a requirement of switch zero, force a first pinned agreement and last pinned mismatch. The end pairs use distinct raw variables. With both coordinate choices held fixed, at least one of the four combinations of pinned values suffices. Importantly these local events are sufficient for the bit to be opposite on **every** raw assignment. Actual survival can depend on the other positions too.

Each raw variable lies in at most $`B=2+21\cdot16\cdot5=1682`$ event sets counting occurrences among distinct projected bits. There are two parity coordinates and per raw occurrence at most 16 lifted words with at most five switches or one pad apiece. From $t$ distinct literal tests greedily choose disjoint event sets, deleting at most $`2B`$ tests per choice. In particular if $`t\gt q/4`$ we can retain at least

```math
 k=\left\lfloor q/(16B)\right\rfloor+1
```

tests, since their count is at least $`t/(2B)\gt q/(8B)`$.

Take all seeds equally. For each selected bit test only the local event just specified. For each retained test, the four permutations flipping neither, either or both of its designated seed bits preserve all previous local events. Of each four images at most three avoid the new killing event. Counting with multiplicity gives $`4|A'|\le3|A|`$ from the previous avoiding set $A$ to the new one $`A'`$. Thus the seeds where this wide term survives have fraction at most $`(3/4)^k`$. I checked the pin's randomized direction argument separately. Its forward and backward events have probability at least one quarter at the two ends, and disjoint full source sets of size at most four use independent seeds and word coins. That argument gives the needed packing bound $`t/(4B)`$ as well.

If the support branch of (1) fails then $`S\cdot3^k\lt4^k`$. Summing the counts of bad seeds gives a common seed killing every projected term of width greater than $`q/4`$. No seed is selected separately for a term or an input.

**Expansion cost.** Each remaining term is a Boolean function of at most $q$ raw variables. Expand on the union of the underlying raw scopes by listing the complete assignments making it one. Each resulting cube forces the raw violation. If it omitted an essential literal of that clause, one could set the omitted variable to satisfy the clause on an extension, contradicting the source implication on the full cube. So every row is an admissible refinement for (8). Killed terms use the empty list. The loss is at most $`2^q`$ copies of the original coefficient per surviving term. Linearity on the common substitution gives

```math
 1=|Q(1)|\le L\,2^q\,2^{-\lfloor n/2\rfloor}.
```

This proves the mass branch of (1), with no assumption on the signs or integrality of the replacement proof.

**Adverse example.** One cannot count all literal tests as independent. Take a padded singleton violation with word and pad all zero. Add five switch-one tests from one interior mismatch of the chain, with lifted word $`10000000`$ giving raw steps $`10,00`$. These are genuine tests after projection. The source survives with probability $`1/2`$. For all five switches to be one the first pin must agree. A last mismatch then suffices, or all four pins must agree so the earlier positions can all be completed to match. The probability is $`1/4+1/16=5/16`$. The source and word use disjoint variables, giving $`5/32\gt(3/4)^8`$. This failure of the stronger independence assumption leaves the selected-set count intact.

## Verification ledger

**Independent finite checks.**

* [inventory.py](inventory.py) compares all 64 pairs of step types. If the two steps have $a,b$ unfixed bits, there is one descending pattern each and $`2^a+2^b-2`$ mismatches. Each two-free-bit step contributes an ascent. The script groups port pairs by boundary type and permanent status, then checks (3). The full $`n=512`$ counts are 56,391,345,186,354 variables and 75,188,460,248,472 clauses. At $`n=513`$ they are 56,722,534,181,982 and 75,630,045,575,976. These are calculated counts for permanent ports ordered first. I did not instantiate these large inputs.
* [resolution.py](resolution.py) constructs the regular pyramid component and checks every pivot and parent, with no weakening. Sides two, three, four and eight give 1,695, 4,161, 7,769 and 33,621 steps, all at maximum width six. The trace reuses relay implications and eliminates the two predecessor pairs in sequence.
* [cuts.py](cuts.py) computes the signed atoms of miniature links directly by subtracting the weights of strict supersets of each matching. At $`n=3`$, using degree-two positive probes for this test, it checks 10,116 terminal and 2,532 optional signed descent differences, including both-first positions. It checks the negative slack value and the weighted terminal gap. These are local tests outside the claimed asymptotic range.
* [pinning.py](pinning.py) enumerates all target polarities, seed choices and raw rows for arities one through four. It checks the source implication and both forced values. Every minimum constant frequency is one quarter. The overlap example survives 160 of 1,024 draws.

**Formal coverage.** [Seeds.lean](Seeds.lean) proves the four-permutation estimate, iteration, simultaneous elimination and the real support-or-mass implication given the exceptional seed counts, a normalized functional and the table hypotheses. Use $`m=\lfloor n/2\rfloor`$ in `tradeoff`. [Twins.lean](Twins.lean) constructs the list of signed monomial multiples over a commutative ring with independent ordinary and twin inputs. It proves the polynomial identity, degree bound and unit count. The pinned `Split.lean` and `Four.lean` check the original packing, switches, enforcer and copy algebra. The 16 printed declarations across all four files use at most `propext`, `Classical.choice` and `Quot.sound`.

**Parent replay.** The three pinned Python files pass. This includes 8,744 local split assignments and 680 restrictions, all 262,144 assignments of a triangle with enforcers, a 44,512-term regular identity, the optional example with 17,988 positive units and 17,342 slack units, and three pyramid traces with weakening. The parent counts weakenings. My trace above uses no weakening.

The full theorem is proved by hand. The instantiations of the local events and admissible cubes, signed matching estimates, interval obstruction, translations to valid formula sources, regularity and global cost accounting go beyond the Lean declarations. I found no unresolved premise for this claim.

### Replay from the checkout root

Use Python 3, Node and the sibling Lean 4.19.0 checkout at the Mathlib revision checked below. The parent controls run directly from the pinned bytes.

```sh
set -eo pipefail
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-twelve
for name in inventory resolution cuts pinning
do
  python3 -B "$d/$name.py"
done
node graph/github_math.cjs "$d/review.md"
python3 -B - <<'PY'
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory
from sys import executable

src = 'd4337517778b933262517898188bfa71777b55a6:programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-three/'
with TemporaryDirectory() as tmp:
    for name in ('split.py', 'four.py', 'simultaneous.py'):
        (Path(tmp)/name).write_bytes(check_output(['git', 'show', src+name]))
        run([executable, '-B', name], cwd=tmp, check=True)
PY
root="$PWD"
src=d4337517778b933262517898188bfa71777b55a6:programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-unary-three
(
  work="$root/$d"
  export PATH="$HOME/.elan/bin:$PATH"
  cd "$root/../math"
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean --version
  for name in Split Four
  do
    git -C "$root" show "$src/$name.lean" | lean -t 0 -DwarningAsError=true -j 3 --stdin
  done
  for name in Seeds Twins
  do
    lean -t 0 -DwarningAsError=true -j 3 --root="$work" "$work/$name.lean"
  done
)
```

## Comparisons and decision

[Göös et al., v3, §2.5 question 3](https://arxiv.org/pdf/2205.02168v3#page=10) give the simulation benchmark. [Braulov, Filmus and Smal, v1, Theorems 3.4 and 4.1](https://arxiv.org/pdf/2612.37676v1#page=12) relate Signed and Weighted Hitting to unary and binary systems and credit the qualitative separation to Cavalar, Göös, Riazanov, Sofronova and Sokolov by personal communication. The proof above uses no result from that communication.

The implication cycle in [Berman, Karpinski and Scott, Theorem 3](https://people.maths.ox.ac.uk/scott/Papers/restricted3sat.pdf#page=5) and their [six-clause enforcer](https://theory.cs.uni-bonn.de/ftp/reports/cs-reports/2003/85249-CS.pdf#page=3) address occurrence control. Here the arithmetic proofs additionally require correction on inconsistent copies. [Atserias, Lauria and Nordström, v1, §3](https://arxiv.org/pdf/1409.2731v1#page=10) use restrictions with auxiliary variables to control pigeon-width. The issue here is preserving a signed identity on all assignments with an explicit price per surviving refinement. [De Rezende, Meir, Nordström and Robere, Theorem 1.2](https://jakobnordstrom.se/docs/publications/NullstellensatzSizeDegreeTrade-offs_CompCplx.pdf#page=8) give a three-clause size lower bound under a degree cutoff. Here the unrestricted lower bound charges integer multiplicity even in the presence of a small binary proof. The interval test is related to [the reversible pebbling correspondence, v1, Lemma 4.2](https://arxiv.org/pdf/2001.02144v1#page=13).

I compared the local program and historical records, semantic results, primary sources and references and citing records. Historical vectors were stale. In the S2AG CS slice dated 2026-11-10 the benchmark's preprint and [journal DOI](https://doi.org/10.1145/3663758) resolved to overlapping records with 42 citations and 67 references. The [Tovey record](https://doi.org/10.1016/0166-218X%2884%2990081-7) had 134 citing records but no references there. The December hitting preprint lacked S2AG citation coverage. Crossref links from July 2026 and arXiv metadata through 2026-12-25 leave recent work and edition overlap unresolved. Priority remains open.

**Decision for `simulation`.** Accept the simultaneous regular-family statement at the pinned revision. The previous width-eight comparison survives on exact triples with four uses per variable, including all new variables in the replacement proof model. Reassess if the allowed proof extensions, slack, cost unit or source clauses change. A separate next decision is how far the degree of the binary proof can drop while preserving these same restrictions. This review gives no verdict on optimal degree or later constructions.
