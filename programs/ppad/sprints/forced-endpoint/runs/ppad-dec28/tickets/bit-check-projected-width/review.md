# Independent review of projected width and simultaneous bit lookup

I checked the lower bounds in [the handback](https://github.com/amcnamara/research-complexity/blob/4e9f08f1586b19b95a745d1de8a4c23efeb4dd5b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-variable-projection/verify.md) for `bit-variable-projection` at `4e9f08f1586b19b95a745d1de8a4c23efeb4dd5b` under `local`. The proofs below use the external inputs listed here. I found a one-based indexing correction to the printed example. It preserves the width, promise and literal restrictions.

| Scope | Verdict with the external inputs |
| --- | --- |
| Every source-valid input, including mixed colours | Yes, $`M=\omega(m\log(m+1))`$. The proof needs only the restricted family in the next row. |
| Only two edges in a path from zero, with all remaining vertices isolated | Yes, the same bound holds. The target may have arbitrarily long paths and extra endpoint-free components. |
| All $n$-bit tables, $2n$ labelled $k$-bit addresses, $`n=2^k`$, arbitrary collisions | Yes, $`\omega(n\log n)`$ physical fan-in-two gates, with unrestricted fan-out. This follows directly, without a uniform printer or an endpoint compiler. |

These are confirmations of implications. The four preprint results remain external. I find no further mathematical premise for these three implications. I give no verdict on the upper constructions, priority, or the cost of deciding a colour alone.

For the width claims, the printer is fixed separately at each width. Every target bit, including both maps' headers, names and truth entries, is a constant or a possibly complemented old print bit, with arbitrary reuse. Both prints have at most two arguments per row, ordered one-based names and zero padding. Target zero is a valid source. At most three real argument positions in the two maps jointly may name each target coordinate. The fixed coordinate selection must give a bijection on nonzero degree-one vertices preserving direction and the first bit. The lookup claim concerns exact nonuniform Boolean circuits on all inputs.

### External inputs

I checked the following statements and their hypotheses in the OpenAI preprints of 24 November 2026, using the linked source revision. I have not independently verified their proofs.

1. [Uniform destinations](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/list.tex#L46-L62), *The matrix multiplication exponent is nine fourths*. Over a field without ports, a fixed trivalent topology implementing permutation wires on $r$ bits by varying local tables costs $`\Omega(r\sqrt{\log q})`$ if each input's destination is uniform on a set of size $`q\ge2`$. The sets may differ.
2. [Curvature](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/curvature.tex#L176-L179), *Euclidean geometry in the asymptotic spectrum of tensors*. The [binary wire prices](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L20-L116) of a spectral point, with zero distances identified, can be realized isometrically in a $`\mathrm{CAT}(0)`$ space.
3. [Strict spectral comparison](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex#L172-L176), same work. Strict order on nonzero tensors at every spectral point gives exact restrictions for **every** positive power with a fixed direct-sum multiplier. We use this over $`\mathbb F_2`$.
4. [Exact batches](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/model.tex#L62-L88), *Circuit lower bounds for Hamiltonian cycle and the permanent*, with its [opening hypothesis](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/model.tex#L1-L18) and [port convention](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/prices.tex#L129-L148). In a finite field of a port-admitting characteristic, trivalent bit networks for $j$ copies of the specified $b$-bit signed-count table $`U_b^*`$ require volume $`\gt jb^{1+\alpha}`$ for some fixed $`\alpha,\sigma\gt0`$, all sufficiently large $b$ and $`1\le j\le 2^{b^\sigma}`$. Cross-copy sharing is allowed.

Ports here mean a family of regular graphs of bounded degree and unbounded order giving a common squared-distance Poincaré bound throughout the relevant Hadamard spectral spaces. We do **not** assume whether the binary field has ports. In the absence of ports only input 1 is needed. With ports we use inputs 2–4. For the direction needed, a spectral space in characteristic two restricts to the same distances over the prime field by evaluating only prime-field tensors and maps. Hence a graph family working for all binary-field spaces works for that entire characteristic.

### Independence and falsification test

I previously reviewed related endpoint conventions, the three-to-one and addressing tests, and the five-halves and eleven-quarters gate bounds in this session. The recorded freeze lists the exposure. I tested whether a target could hide work along a long path, guess witnesses with no usable circuit, move cost into headers or names, or amortize collisions across lookup outputs. After pinning I separately checked equality of the geometric prices, dependence of placements on the complete list of choices, simultaneous rounding and the constants needed to iterate. My [print test](labels.py) and Lean checks of [name fields](Names.lean), [equality](Equality.lean) and [rounding](Pattern.lean) are independent of the parent scripts.

## Common consequence of any bounded-ratio subsequence

Negating any one of the claims gives a fixed upper constant along an unbounded sequence. I derive the same family of exact product tensors from each negation. Throughout, trivalent means at most three incident indices per tensor. Volume counts tensors and bit wires, including exterior legs.

### Width claims and the one-based correction

Take $`n=2^k`$ maximal with $`2n+3\le m`$. Then $`m\lt4n+3`$ and a bounded ratio gives $`M\le Cnk`$ for a fixed $C$ along that sequence. In [the sink test](https://github.com/amcnamara/research-complexity/blob/4e9f08f1586b19b95a745d1de8a4c23efeb4dd5b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-variable-projection/sink.md#L7-L23) the indicated **zero-based** array positions would give one-based names $`n+1,\ldots,2n`$. The final code changes a high bit. Instead use **one-based labels** $`n,\ldots,2n-1`$, with $`n\ge4`$. Put the colour first, flags $a,b$ next, and fit $n$ answer positions among the remaining coordinates outside the array. Its name for request $i$ is $`n+A_i`$, a constant prefix followed by exactly the $k$ independent digits of $`A_i`$. The width $`\lceil\log_2(m+1)\rceil`$ includes all labels. There is no addition circuit or variable carry.

For a table $X$ and vertex data $x$, suppress the zero colour and padding. The outputs in logical order are

```math
 S=(1,a,X,(x_{A_i})_i),\qquad P=(b,0,bX,0).
```

These use only nullary and unary rows, with the predecessor data table $`(0,X_j)`$ on input $b$ and zero unused fields. Thus the old print itself is a substitution of literals and constants on the whole independent cube of $X$ and the addresses. Each tail must equal $`P(S(u))=(a,0,aX,0)`$, including zero in every suppressed position. Both tails work, giving exactly

```math
 0\longrightarrow (1,0,X,0)\longrightarrow (1,1,X,(X_{A_i})_i).
```

In particular $`P(0)=P(S(0))=0`$ and $`S(0)\ne0`$. Every other word is isolated, including when all requests coincide or $X$ is zero. This family lies in **both** domains. The full-domain requirement covers mixed colours as well, but no mixed input is needed to exclude a small projection.

### Limiting support without freezing any values prematurely

The projection may use any original bit repeatedly and with either sign in any target position. A stronger version of the [support argument](https://github.com/amcnamara/research-complexity/blob/4e9f08f1586b19b95a745d1de8a4c23efeb4dd5b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-variable-projection/restriction.md#L11-L42) holds for the required padding. Take any $j$ of the at most $4M$ target argument positions. Let $`r_i`$ count distinct variables occurring in name $i$ and in no other name of this subfamily. Ignore occurrences in truth and arity fields for this count. Temporarily set all shared variables to zero. Each name has $`2^{r_i}`$ possible codes because a private bit changes at least one literal. The only null code is zero. Every other code must be a real name on that input by legality. All fields able to name a particular real coordinate can do it simultaneously by combining their disjoint private choices. This includes ignored arguments in either map. The joint bound gives

```math
 \sum_i 2^{r_i}\le j+3M\le 7M .
```

[Names.lean](Names.lean) proves this count from local dependence, recoverability of private bits and the pointwise cap. Arity bits can still vary. A nonzero name cannot become free of the cap by a header choice, since an unused field must be zero.

Delete a name with fewest private variables at each stage. At $i$ remaining names the loss $`l_i`$ of support obeys $`i2^{l_i}\le7M`$. For integer $`s\ge1`$ the union of any $j$ supports therefore has size at most

```math
 js+\sum_{v\gt s}\lfloor 7M/2^v\rfloor\le js+\lfloor7M/2^s\rfloor .
```

Select names greedily while they add at least $2s$ variables. Their union has size at least $2js$ for the number $j$ selected, hence at most $`2\lfloor7M/2^s\rfloor`$. Mark this union. The temporary zero settings play no role in fixing its values. Choose $s$ constant in terms of $C$ so at most $`nk/16`$ positions are marked. Every remaining name uses fewer than $2s$ unmarked variables.

At least $`t=n/2`$ requests have at most $`k/8`$ marked digits each. Set $`b_0=\lfloor k/2\rfloor`$, $`p=\lfloor k/4\rfloor`$. Pick $p$ unmarked low digits of each of these requests among its last $`b_0`$ digits. Fix its top $`b_0`$ digits to their mask and all other nonselected digits to zero. Fix unused requests. For **any** common Boolean function $H$ on $p$ bits, now fix the entire table $X$ to read the mask, extract those digits in order and apply $H$, filling invalid masks arbitrarily. In particular marked table bits and high address bits may be set to the required values. This order handles target names mixing the two kinds of variables. It leaves $t$ independent words $`u_i`$ of $p$ bits.

### Exactness, including a potential hidden witness

Guess one target word $v$. Check $`v\ne0`$, $`S'(P'(v))=v`$ and $`P'(S'(v))\ne v`$, using primes for target maps. These are exactly the sink tests. A loop has both incidences. Compare the fixed selection of the designated answer bits with free bits $`z_i`$. The bijection and orientation force one successful word on a true tuple and none on a false one. Extra isolated words or cycles cannot contribute. No short target route or deterministic extraction of the witness is assumed.

Each remaining argument reads a choice of at most $`2^{2s}`$ coordinates by a fixed multiplexer, allowing a zero for null. All arity and table operations cost a constant per row. The four evaluations, comparisons and checks cost $`O_C(nk)`$ gates. Use a tensor on the inputs and output of each gate, binary equality forks for all copies and a pin for acceptance. The number of uses is bounded by the slots of gates and output tests, even with free fan-out. Contract the guesses and internal bits. Each verified gate value is forced, so over $`\mathbb F_2`$ the result is exactly

```math
 \prod_{i=1}^t [z_i=H(u_i)] .
 \qquad (1)
```

All exterior inputs have one leg each. Unused exterior arguments can take unary all-one factors. A hidden witness therefore does not defeat the product test.

### Separate circuit claim

On a bounded-ratio sequence of powers $`n=2^k`$ there would be a circuit of $`O(nk)`$ physical gates. Hardwire $X$ so entry $j$ gives $H$ of the low $p$ bits of $j$. Use those bits of $t$ independent addresses for the words $`u_i`$, zero all other digits and requests and test the indicated outputs against $`z_i`$. Repeated addresses are legal. Discard the other outputs. Passing to gate tensors and copying at actual input slots again gives (1) in $`O(nk)`$ volume. No step charges a path instead of a gate or assumes disjoint computations of the outputs. In both reductions the topology may depend on $H$. It is fixed over the inputs to (1).

## What the product tests buy

**Without ports.** Use one $H$ testing that two words of length $q$ are cyclic shifts by a specified shift word, choosing $q$ the largest power of two with $`2q+\log_2 q\le p`$. Pin surplus bits to zero and each result to one. The $t$ shift pins vary independently without moving a single exterior leg or changing topology. This gives $`r=tq`$ permutation wires with uniform destinations on sets of size $q$ by choosing uniform shifts. Since $`q=\Theta(k)`$, input 1 contradicts the $`O(nk)`$ volume. This checks [the no-port alternative](https://github.com/amcnamara/research-complexity/blob/4e9f08f1586b19b95a745d1de8a4c23efeb4dd5b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-variable-projection/destinations.md) even on an unbounded subsequence.

**With ports.** The [arity calculation](https://github.com/amcnamara/research-complexity/blob/4e9f08f1586b19b95a745d1de8a4c23efeb4dd5b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-variable-projection/arity.md) needs uniformity in the leading coefficient. Fix any maximum arity $Q$. Take just **one** good size with $`k\ge16Q`$. For any nonzero binary-field table of arity $`1\le q\le Q`$, let $H$ multiply $`\lfloor p/q\rfloor`$ disjoint copies of that table. Pin outputs to one and surplus inputs to zero. We get at least $`nk/(32q)`$ copies as a product tensor. For $l$ occurrences use at most $`32lq/(nk)+1`$ such networks, pinning excess factors at a one-entry. Pins and external connections have linear incidence cost. Zero factors give the zero tensor directly, and scalars are trivial here.

Group factors by ordered table before tying their legs. Products are exact, so tying two legs in the same group is allowed. The sum of the $lq$ counts is at most twice the volume. Only finitely many table types occur at bounded arity. Every volume $v$ of maximum arity $Q$ can thus be replaced at trivalent volume at most

```math
 C_0 v+A_Q ,
 \qquad C_0\text{ independent of }Q .
 \qquad (2)
```

The additive term can absorb a batch per type at the chosen size. This uses no upper bound on the gap between good sizes. A separate compression with arbitrary **fixed** arity is essential, since (1) alone gives no proportional discount for pinning most copies.

## Checking the local spectral step

Use the nine parties and notation of [the two-edge calculation](https://github.com/amcnamara/research-complexity/blob/4e9f08f1586b19b95a745d1de8a4c23efeb4dd5b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-variable-projection/wedge.md). The demand $u$ uses three anchor intervals of weight $`1/6`$ and two moving edges of weight $`1/4`$. Under independent fair placement at the two anchors write $R$ for the resulting expected list of pair prices, $`S=u\cdot R`$, $`x_i`$ for interval lengths, $`Q_{ij}`$ for the mean cross price and $`b_{ij}`$ for the difference of the two row means. The relevant correction is

```math
 z=\frac{x_0^2-b_{01}b_{02}}{2x_0},\qquad
 L=\frac{x_1+x_2}{4}+\frac{|x_1-x_2|}{8}+z+\frac{\min(z,x_1)}8 .
```

At $`x_0=0`$ take $`z=0`$, continuously since $`0\le z\le x_0`$.

### A check using four distances

Normalize anchor pseudometrics by $`S=1`$. The within-pair and central cross terms connect all six anchors, so this set is compact. Take a mixture, denoting means by bars, with a scaled spectral distance list $d$ dominated by $`\bar R`$ and $`u\cdot d=1`$. Equality holds at every demand edge. Each moving site is the midpoint of its anchors by the two half-length bounds. The distances from $`A_i^\pm`$ to $`C_j`$ are bounded by $`\bar Q_{ij}\pm\bar b_{ij}/2`$. For a central edge in either order, squared midpoint convexity gives

```math
 \bar Q_{ij}^2+\bar x_i^2/4
 \le \tfrac12\sum_{\pm} d(A_i^\pm,C_j)^2
 \le \bar Q_{ij}^2+\bar b_{ij}^2/4 .
```

Since $`|b_{ij}|\le x_i`$, both distance bounds are attained and $`|\bar b_{ij}|=\bar x_i`$. A nonnegative difference with zero mean vanishes on the mixture. Hence each central gradient has one fixed sign wherever the central interval is positive. If the signs agree or the central mean is zero, $z$ vanishes throughout. The bound $`Q_{12}\ge\max(x_1,x_2)/2`$ gives $`\bar Q_{12}\ge\bar L`$.

For opposite signs, orient the two rows and columns of each averaged cross matrix to have nonnegative differences of means. Every column difference is bounded above by $`\bar x_0`$ and their average attains that bound. Similarly the column means differ by $`\bar x_j`$. The smallest entry is $`\bar Q_{0j}-(\bar x_0+\bar x_j)/2\ge0`$.

I checked the remaining distance comparison without an extension of the limiting configuration. In a $`\mathrm{CAT}(0)`$ space the sum of the squared diagonals of a quadrilateral is at most the sum of the four squared sides. Apply squared midpoint convexity from both ends of one diagonal to the midpoint of the other, then use the triangle inequality and $`(a+b)^2\le2(a^2+b^2)`$. For opposite sides of lengths $x,r$, subdivide into $m',n'$ equal pieces. Sum the quadrilateral inequalities for all pairs of pieces. The differences of the cross squares telescope, giving an upper bound $`(n'/m')x^2+(m'/n')r^2`$ on the two far squares minus the two near squares. Taking the infimum gives $2xr$, also for a zero length.

Here $`x=\bar x_0\gt0`$ and $`r=d(C_1,C_2)`$. The opposite signs put the far distances on opposite diagonals, with values $`\bar Q_{0j}+x/2`$ and near values $`\bar Q_{0j}-x/2`$. Thus

```math
 \bar Q_{12}\ge r\ge \bar Q_{01}+\bar Q_{02}
 \ge \bar x_0+(\bar x_1+\bar x_2)/2\ge\bar L .
```

[Equality.lean](Equality.lean) checks saturation, the least entry and this four-point implication over the reals. The geometric hypotheses and subdivision are hand arguments.

### Why strictness is uniform

For $`\eta=1/256`$ constrain nonnegative supplies $c$ by $`c\cdot R\le1+\beta(Q_{12}-L+\eta)`$ for every normalized price. For small positive $`\beta`$ the right side is at least a half. A strictly positive price list bounds the feasible set. Dualizing, the largest $`c\cdot d`$ is the least cost of a nonnegative combination of the price lists dominating $d$, at these right-side costs. The cone with downward slack on distances and upward slack on cost is closed by compactness and the half-unit cost floor. A separator has nonnegative distance coefficients and a nonzero cost coefficient by existence of a strictly positive list. This proves the duality.

It suffices to test the compact spectrum. Its wire lists have entries at most one and diameter at least $1/8$ by the eight-edge spanning tree and the price-one diagonal. If strictness failed for $`\beta\downarrow0`$, the total mass of a failing dual combination would be bounded above by twice the demand cost and bounded away from zero by the diameter. Divide by this mass. Then $`u\cdot d\le1`$ for the rescaled list and $`1+\beta(\bar Q_{12}-\bar L+\eta)\le u\cdot d`$. Take a convergent subsequence of lists, masses and price averages, including $L$. The finite-dimensional convex hull of the compact price data is compact. The limit is still a scaled spectral list by compactness, so input 2 gives the geometry just used. The limit would have equality of demand and $`\bar Q_{12}-\bar L+\eta\le0`$, a contradiction.

Fix a successful rational $`\beta`$. Interpolation from $u$ with coefficient $`\delta/\beta`$ preserves strictness for $`0\lt\delta\le\beta`$, giving supplies within $`H_0\delta`$ of $u$ for a common constant $`H_0`$. Approximate downwards rationally with error at most $`\delta`$ while retaining strictness at each chosen point, enlarge $`H_0`$, and take a finite subcover. All convex averages of the list satisfy

```math
 c\cdot R\le (1+\eta\delta)S+\delta(Q_{12}-L).
 \qquad (3)
```

For a large common denominator multiple $B$, the wire tensor of $Bu$ is strictly below the direct sum of these integral supplies at each spectral point. Input 3 gives the demand scaled by $`lB`$ as an ordinary sum of locally transformed supplies. Expanding the direct sums gives at most $`K_B f^l`$ choices for list size $f$. Their normalized supplies are averages satisfying (3). Thus the selector length $`s_0=\lceil\log_2 K_B+l\log_2 f\rceil`$ has arbitrarily small ratio to $`lB`$ by fixing $B$ large, **then** $l$ large. No scalar extension is required.

## Testing fixed capacity before the choices are known

Use [the reservations](https://github.com/amcnamara/research-complexity/blob/4e9f08f1586b19b95a745d1de8a4c23efeb4dd5b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-variable-projection/reservations.md) on a loop-free $D$-regular multigraph partitioned into triangles. Sample two neighbour **occurrences** $j,k$ at center $i$ independently with replacement. Write $E$ for that average. One ordered walk has weight $`1/D^2`$. Each site appears $`D^2`$ times in each role. Each edge occurrence appears $4D$ times among the two moving-edge positions. Thus walk demands total $`1/2`$ on each anchor interval and $`1/D`$ on each moving edge. Repeated neighbours still use distinct formal roles.

Put $`Y=Ex_j`$, $`M_i=E\min(x_i,x_j)`$, $`V_i=E|x_j-x_k|`$, $`h_i=Eb_{ij}`$, $`B_i=ES`$ and $`U_i=EQ_{jk}`$. Set $`\gamma=1/16`$. In one replica class take any list of mean supplies satisfying (3). For a price $P$ define

```math
\begin{aligned}
 F_i(P,t)&=E(c\cdot R)+\delta t h_i/2,\qquad -2\le t\le2,\\[0pt]
 W_i(P)&=(1+\eta\delta)B_i+\delta\big(U_i-(x_i+Y)/2\big).
\end{aligned}
```

Independence gives $`Ez=x_i/2-h_i^2/(2x_i)`$ for $`x_i\gt0`$. Condition on $j$ in $`\min(z,x_j)\ge(z/x_i)\min(x_i,x_j)`$ to get $`E\min(z,x_j)\ge(M_i-|h_i|)/2`$. The zero case is direct. Hence

```math
 EL+|h_i|\ge (x_i+Y)/2+V_i/8+M_i/16,
 \qquad
 \min_t F_i(P,t)\le W_i(P)-\gamma\delta(M_i+V_i).
```

I used the following order of choices for equations (5)–(7) of the parent.

1. In class one charge $`\gamma\delta E(a_{ij} x_i+(1-a_{ij})x_j)`$ against $`W_i`$. For each price the cheaper end attains $`M_i`$. The normalized pseudometric polytope and the joint box for $t$ and all the $`a_{ij}`$ are compact convex. The expression after moving the charge left is affine separately. Finite-dimensional minimax gives **one** choice valid for all prices at this center.
2. For each incidence $`i\to j`$ let $j'$ be its mate in its triangle. In class two use the already fixed $`s_{ij}=1-2a_{jj'}`$ on the opposite oriented edge. The charge is $`\gamma\delta E[s_{ij}(x_j-x_{j'})]/2`$. It is at most $`\gamma\delta V_i`$ by inserting an independent neighbour and using that mating permutes occurrences. Minimax now chooses a new $t$ for the second class's own supplies. It requires no coordination of the two term lists.
3. The map from $`i\to j`$ to $`j\to j'`$ is a permutation of oriented occurrences, even with parallel edges. At that edge the two charges, before averaging classes and omitting the common multiplier, sum to
```math
 a x+(1-a)y+(1-2a)(x-y)/2=(x+y)/2 .
```
The averaged capacity is therefore fixed **on each pair**, with price
```math
 (1+\eta\delta)\sum_i B_i+
 \delta\sum_i\big(U_i-(1+\gamma/2)x_i\big).
 \qquad (4)
```

The left sides represent nonnegative loads for small enough $`\delta`$ independently of $D$. Per oriented incidence each moving pair of anchor signs begins at $`1/(8D)`$, the bias changes it by at most $`\delta/(2D)`$, and the original supply on that pair of moving parties is within $`H_0\delta`$ of $`1/4`$ before placement. Other supply is nonnegative. The right sides have the positive interval coefficients $`(x_i+2Y)/6`$ available for their small deductions. Price dominance gives fractional routes in each center's complete neighbourhood graph. Otherwise separation of attainable path loads plus nonnegative slack by nonnegative tolls would contradict dominance at their shortest-path pseudometric. All choices can be fixed per input list, with rational witnesses by finite rational linear constraints.

Each abstract anchor has incident weight one in the sum of $`B_i`$, one in the sum of $`U_i`$ and one in the sum of $`x_i`$. This counts both ends of loops, since even a repeated neighbour contributes two formal ends. Thus (4) has incident weight $`1-\lambda`$ per anchor, $`\lambda=(\gamma/2-\eta)\delta`$.

**Moving the whole site.** Give site $i$ plus probability $`(1+\delta t_i)/2`$. On a moving edge the baseline probability of sign pair $a,b$ is $`(1+a\delta t_i)(1+b\delta t_j)/4`$ for signs in $`\{-1,1\}`$. Its linear parts summed at all ends give exactly the bias terms above. This is an identity **after** summing centers. The remaining probability error is at most $`\delta^2`$. On the perturbation $`c-u`$ the probability change costs $`O(H_0\delta^2)`$ per pair. To handle $`j=k`$, first bias the two formal occurrences independently, then use the same switch. This only drops nonlocal traffic between those two moving roles. Nothing else changes marginally.

A direct reserve $`J\delta^2`$ per formal anchor pair per walk before scaling covers all positive discrepancies. The proposed $`J=1000(1+\lceil H_0\rceil)`$ dominates the sum over $36$ possible supply pairs. Each anchor has five partners in each of three roles, so this adds $`15J\delta^2`$ in incident weight, including formal loops. Choose rational $`\delta`$ small enough for that to be below $`\lambda/4`$. Neither $J$ nor the resulting strictly positive saving depends on $D$. Pool routes for each actual pair within each class, since the attribution of first-order increments to individual centers can differ.

## One exact topology and its cost

Here is my audit of [packing and compression](https://github.com/amcnamara/research-complexity/blob/4e9f08f1586b19b95a745d1de8a4c23efeb4dd5b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-variable-projection/compression.md). Suppose the ordinary graph is loop-free of even degree $`d\ge4`$, with $v$ vertices and at most $h$ exceptional incidences per vertex, including exterior legs.

**Packing.** Set $`g=d+1`$. Take $F$ divisible by $8$ and $`2^g`$. Start from $g$ base copies, each edge stacked $`dF/4`$ times. The vertices of $`d/2`$ copies index the edges of one base copy. Properly colour those vertices with $g$ colours. In $g$ repetitions shifting the base index by the colour permutes the assignments for each index and puts adjacent vertices in different base copies. Across $F$ repetitions of all colour-bit patterns, every edge of the assigned graph gives each of four endpoint links $`F/4`$ times. Split these counts equally between the two assigned base edges. At either one, pairing links at their other end consumes $`F/4`$ copies of the base edge per incidence. Its $d$ incidences exhaust its stack. This yields triangles and puts $`C=dF/4+dF/2=3dF/4`$ original factors at each moving site, with $`D=dC`$.

Repeat to obtain $a$ base copies with $`d\mid a`$, hence $`N_0=av`$ moving sites from $`aC`$ original copies. A further $`2a/d`$ base copies have exactly $`N_0`$ edges. Use one edge per site as its anchors and stack these copies $`D/2`$ times, using another $`aC`$ originals. Each of the $`2N_0/d`$ resulting hosts carries exactly $d$ formal anchors. Route before identifying them. Co-location only permits additional local contractions.

**Labelled wires.** Set $`U=D^2lB`$, repeating this packing $`U/D`$ times. The $4D$ uses of each moving edge require $`4D(lB/4)=U/D`$ distinct bits. The three anchor roles need $`3D^2(lB/6)=U/2`$ bits per interval. The same ordered slices are used at the two ends. Distinct formal roles of one site can contract at the same factor without identifying the bits of different copies. For each of $R$ replicas per class expand the spectral identity at every walk. One complete term list specifies all local linear maps. The entire moving factor and its incident maps occupy the same chosen anchor in that replica.

**Simultaneous rounding.** First average each walk's supplies across its class, then choose the two sets of biases and routes above. Process a colouring of the square of the moving graph in at most $`D^2+1`$ rounds. At a vertex partition replicas by the term indices of all incident walks and all switches already chosen in them. There are at most $`3D^2`$ walk occurrences involving it. Thus the cell count depends on $D,B,l$ but neither $R$ nor $v$. In each cell take the first floor of its size times the prescribed probability as plus.

For one walk fix a term and a partial pattern on its **distinct** vertices. At the next vertex this event is a union of cells. If its old count error was $e$, the new absolute error is at most $`p'e+f'`$, with $p'$ the next sign probability and $f'$ the number of participating cells. [Pattern.lean](Pattern.lean) proves the bound for arbitrary such histories. A completed pattern therefore has bounded additive error from the term count times the product probability. This works on correlated term lists. Rounding each site to its correct marginal alone would fail, for example if every site chose the very same half of the replicas.

Each pair occurs in boundedly many local walks and paths. After scaling, the error per walk is bounded independently of $R$. Floor the available path allocations and use any needed subflows. Only boundedly many extra bits per pair are lost. Reserve another equal amount on all fifteen pairs of each walk, totaling at most $`\lambda/8`$ per site, to carry those errors directly. The fixed total reservations are rational. After $B,l$ are fixed, take $R$ sufficiently large and divisible for these bounds and integral pooled capacities. Only the totals need common denominators. Within a term, order users and paths deterministically, equate successive bits and pin idle slots to zero. Both ends use the same ordering. A routed bit has one internal extension. This prevents an unwanted multiplicity in characteristic two.

### How many selectors can one host need?

I used an auxiliary undirected graph on the hosts of the **unscaled** packing. Connect hosts of the same or adjacent moving sites and all possible host pairs of an exceptional wire. A host carries $d$ anchors, hence at most $`dC`$ possible moving factors in addition to $`D/2`$ stationary factors. A degree bound allowing also the exterior relocations is

```math
 \Delta=2d(D+1)+2h(dC+D/2)+2d .
```

Indeed each exceptional incidence has at most two possible opposite hosts. Copies in later scales and replicas reuse the same possible host pairs. Old exceptional wires retain up to four slots, of which exactly the chosen one is used. Keep exterior legs at their fixed anchors, adding a link for moves and zeroing unused links. These operations cost a bounded multiple of the exceptional count per copy and bounded incidence at the new fixed parameters.

The first choices need the walks at the center and the second choices need neighbouring centers too. Each colouring round adds at most two hops. To assign a link, enumerate centers containing it, then the endpoint pairs in their neighbourhoods, then all centers routing those pairs. The terms and placements for the actual pair demands are within the same additional bounded radius. An exceptional link also sees the opposite endpoint by construction. Thus $`L_0=2(D^2+1)+12`$ hops suffice. This bound concerns possible dependencies and is independent of the selected terms.

There are at most $`dD^2`$ selector origins per host per replica, one per walk at each plus anchor. Direct equality copies to all possible users therefore cost at most

```math
 4dD^2(1+\Delta)^{L_0} R s_0
```

incidences per host, counting send and receive in both classes. Unused codes contribute zero. An origin with no external user sums locally. The receiving tables can compute every finite indexing choice from these lists. No signal specifying a variable route or a replica number is needed separately. Large local table arity is allowed **before** (2). Choose $B$ then $l$ to make this degree at most $`(\lambda/8)d\,2RU`$, independently of $R$. Then choose $R$ for the rounding. The tables depend only on the fixed graph and the incident bits. Summing the selectors gives the product expansion exactly, with no choice of topology left to sum over.

### Iteration

The $`r_0=2aC(U/D)\,2R`$ original copies have $`r_0vd/2=2RN_0U`$ ordinary edges, corresponding to degree $`d\,2RU`$ per host. With direct reserves, rounding and controls included, the maximum is at most $`(1-3\lambda/4+\lambda/8+\lambda/8)d\,2RU`$. Absorb local loops. For sufficiently large $R$ round up to a common even degree at least four and at most $`(1-\lambda/4)d\,2RU`$. Duplicate the network, joining corresponding deficits by zero-pinned parallel edges. This doubles the copy count with no extra factor in the cost per copy.

Start by absorbing loops, doubling and padding a trivalent network of volume $s$ to degree four, treating just its $e$ exterior legs as exceptional. The initial ordinary cost is at most $2s$ edges per copy. Each step multiplies it by at most $`1-\lambda/4`$, independent of the new degree. The number of vertices is at most half the final ordinary edge count. For a fixed number of steps all arities, copy counts and exceptional incidence bounds are fixed independently of the starting order. Exceptional cost per copy remains $`O(e)`$ with a constant depending on that step count. Thus for any $`\epsilon\gt0`$ there are $`Q,K,D_\ast`$ so that some $`1\le d_\ast\le D_\ast`$ copies have volume at most $`d_\ast(\epsilon s+K(e+1))`$ and maximum arity $Q$. The additive allowance covers the empty or scalar case.

Use $`\epsilon=1/(2C_0)`$ and then (2). For $j$ copies of the external table $`U_b^*`$, $`e=jb`$ and the new volume satisfies

```math
 \frac{s'}{d_{\ast}jb}\le\frac{s}{2jb}+C_0K(1+1/(jb))+\frac{A_Q}{d_{\ast}jb}.
```

Fix all constants before $b$. The [padded signed verifier](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/build/model.tex#L42-L60) with equality forks gives polynomial initial trivalent volume for one copy, including over the binary field. After $`O(\log b)`$ iterations the volume per exterior bit is bounded and the batch size remains polynomial in $b$. This lies within input 4's range and contradicts its lower bound. No argument divides an arbitrary shared computation among a small subset of outputs.

## Evidence, prior comparisons and limits

The one-based example is the only correction I needed to the statement argument. This is an obstruction for a fully literal printer with a joint occurrence cap and readable endpoint labels. In the reserved format $`4M\lceil\log_2(M+1)\rceil+12M`$ it also implies printed length $`\omega(m\log^2(m+1))`$. The test family has constant first bit zero. Dropping label recovery would lose the product test. Similarly a computed address could encode a function of many old bits in a single digit. This check supplies no lower bound against a general colour separator.

* [labels.py](labels.py) decoded $`4{,}096`$ one-based prints at width $11$, compared all $`8{,}388{,}608`$ candidate tails, checked $108$ boundary prints and $`82{,}688`$ mask-table entries. It includes colliding requests. The [pinned packing checks](https://github.com/amcnamara/research-complexity/blob/4e9f08f1586b19b95a745d1de8a4c23efeb4dd5b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-variable-projection/packing.py) separately reproduced triangle multiplicities, the two-class arithmetic, correlated lists and the logical two-edge tests.
* Lean 4.19.0 replayed the pinned [deletion bound](https://github.com/amcnamara/research-complexity/blob/4e9f08f1586b19b95a745d1de8a4c23efeb4dd5b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-variable-projection/Freeze.lean), [mixture check](https://github.com/amcnamara/research-complexity/blob/4e9f08f1586b19b95a745d1de8a4c23efeb4dd5b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-variable-projection/Rigidity.lean) and [charge arithmetic](https://github.com/amcnamara/research-complexity/blob/4e9f08f1586b19b95a745d1de8a4c23efeb4dd5b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-variable-projection/Charge.lean) as well as the three files here. All reported axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. The full reduction, geometric and minimax arguments, physical implementation, bounds on dependencies and iteration are hand proofs.
* [Liao, Sotiraki and Zampetakis, v1, Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) concerns exact search at a fixed locality. It does not impose this literal projection and simultaneous input cap. [Holmgren and Rothblum, Lemma 8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol300-ccc2024/LIPIcs.CCC.2024.11/LIPIcs.CCC.2024.11.pdf#page=6) counts sorting comparators. Exchanging logarithmic-width labels by that method carries an additional bit cost. Neither supplies an unrestricted linear-size lookup circuit. I could not retrieve the [Lee PDF](https://zenodo.org/records/25293698/files/Main.pdf) and do not use it.
* I checked the program and cumulative indexes, semantic and DOI results, public primary texts and the offline academic graph for simultaneous lookup, tensor compression, ports and locality. S2AG CS v2 dated 10 November 2026 has citing years from 2020 and abstracts from 2018, with arXiv release 316 updated through 25 December and Crossref-to-arXiv from July. Local history and DOI vectors had staleness warnings. Bidirectional lookups for the CCC paper and [Rubinstein's preprint](https://arxiv.org/abs/1606.04550) returned respectively four and $104$ incoming S2AG records and $22$ and zero outgoing. The Lee and low-depth identifiers lacked resolved S2AG records. The three November manuscripts were checked directly in [the source release](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints). These checks leave priority open.

### Replay from the repository root

Use the pinned Lean toolchain and the indicated built mathlib. The parent files are streamed from the reviewed revision.

```sh
set -eo pipefail
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-projected-width
parent=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-variable-projection
pin=4e9f08f1586b19b95a745d1de8a4c23efeb4dd5b
pkgs=$HOME/Workspace/math/.lake/packages
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
check_lean_file() {
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$@"
}
unset PYTHONOPTIMIZE
for part in Freeze Rigidity Charge; do
  git show "$pin:$parent/$part.lean" | check_lean_file --stdin
done
git show "$pin:$parent/packing.py" | python3 -B -Werror -
for part in Names Equality Pattern; do
  check_lean_file "$here/$part.lean"
done
python3 -B -Werror "$here/labels.py"
```
