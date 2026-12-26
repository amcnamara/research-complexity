# Independent check of the uniform one-group relation

**Confirmed for the stated communication model.** For every sufficiently large $b$ the same polynomial-time uniform relation on $`\{0,1\}^b\times\{0,1\}^b`$ has the following exact costs. Every name identifies a single test, with all its failures grouped together.

| Quantity | Result |
|---|---|
| Directed PPAD cost | $`\Theta(b)`$ |
| PPA cost and SoML cost | Each $`\Theta(\log b)`$ |
| Signed integer rectangle list | Polynomially many terms and polynomial bit length, pointwise sum one |
| Labelled rank-one partition count | Polynomial over every field, even one chosen after $b$ |
| Infimum $R$ of total real maximum-entry mass | $`2^{\Theta(b)}`$ |
| Minimum signed unit rectangle count $U$ with repetitions | $`2^{\Theta(b)}`$ |

All sums of terms represent the all-ones matrix. Each nonzero term must have a single output valid on its entire support. For $R$ a term is any real rank-one matrix and its price is its largest absolute entry. For $U$ each copy of a rectangle indicator with sign $`\pm1`$ costs one.

I checked the one-group case of [compression.md](https://github.com/amcnamara/research-complexity/blob/65a6042a454007e52b70f0a897d02b78c4a2b5ce/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-sparse/compression.md) and [costs.md](https://github.com/amcnamara/research-complexity/blob/65a6042a454007e52b70f0a897d02b78c4a2b5ce/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-sparse/costs.md) at `65a6042a454007e52b70f0a897d02b78c4a2b5ce`. The default pin covers nine files including the result record. The review excludes separate groups, other maps, physical probe bounds, sparse neighborhoods and repetitions.

**Inherited steps.** I reconstructed the [relation](https://github.com/amcnamara/research-complexity/blob/2aa4f071a95e742e8a90e30a2b561fbb9d88e469/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-allfields/balances.md), [moments](https://github.com/amcnamara/research-complexity/blob/2aa4f071a95e742e8a90e30a2b561fbb9d88e469/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-allfields/moments.md), [rectangle argument](https://github.com/amcnamara/research-complexity/blob/2aa4f071a95e742e8a90e30a2b561fbb9d88e469/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-allfields/rectangles.md) and [port wiring](https://github.com/amcnamara/research-complexity/blob/2aa4f071a95e742e8a90e30a2b561fbb9d88e469/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-allfields/protocols.md) at `2aa4f071a95e742e8a90e30a2b561fbb9d88e469`, and the [routing and collector construction](https://github.com/amcnamara/research-complexity/blob/018a6d196205662a8ba51484f867a991abc176e5/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-acyclic/lines.md) at `018a6d196205662a8ba51484f867a991abc176e5`. I found no additional research premise to import. The derivations below include the steps that the checked Lean declarations take as hypotheses.

**Independence.** I froze the test and exposure before opening this assignment's sources. I had substantial prior exposure, including `ge-check-four` on prefix communication and the [ninth](https://github.com/amcnamara/research-complexity/blob/78921004e64a579518434981b28e39893dca9490/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-nine/review.md) and [tenth](https://github.com/amcnamara/research-complexity/blob/89ab9a7ee8178a91e761f0398da423635e6df894/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-ten/review.md) reviews on counts. I reuse the ideas of signed interpolation, comparison to a real injection and an open path through the pyramid. Here I test real factors through arbitrary subrectangles, derive the root contribution from raw proposals, and construct an input escaping any short list of labels. The shared physical map makes conditioning on all unused logical bits unsafe.

## Relation and length

Put

```math
r\ge5,\qquad N=2^r,\qquad m=Nr,\qquad k=40r,\qquad D=N/4,\qquad \delta=2^{1-m}.
```

In each of the first two blocks give every site a public order on its incident edge bits $`e_1,\ldots,e_d`$, a zero initial prefix, private internal prefix bits and the indicated final bit. One label per incidence is legal precisely when the integer

```math
g_j=s_j-s_{j-1}-e_j
```

is nonzero. This includes $-2$. Tests never specify a particular bad pattern as part of the name.

* **I.** Layer zero has $`N+1`$ permanent sites and layer $m$ has $N$ permanent sites. Each internal layer has $`2N`$ sites with one activity bit per site shared at all occurrences. In graph $`0\le i\lt m`$ join $N$ permanent left sites and layer $i$ to two copies of layer $`i+1`$ by all possible edges. Use activity as the terminal at each site. Edge and internal prefix bits are fresh even for copies.
* **II.** Join $`N+1`$ rows to $N$ columns completely, with terminal one on rows and a free terminal bit per column.
* **III.** Give every interval of $`[1,N]`$ a bit. Test each singleton for truth. For a longer interval test that truth of both immediate subintervals implies its truth. Additionally test the full interval for falsity. Each failed test has one name.

Let $`x_i`$ be the number active in layer $i$. Use $`\sigma=1`$ on left gates and $`\sigma=-1`$ on right gates. Prefix cancellation at each site and edge cancellation between its two ends give

```math
\sum_{i=0}^{m-1}2^i\sum_{\text{gates of }i}\sigma g_j
=\sum_{i=0}^{m-1}2^i(N+x_i-2x_{i+1})
=x_0-N-2^m(x_m-N)=1. \qquad (1)
```

Thus any word has an answer, even with inconsistent prefixes. With $E$ edges and $V$ sites in I and II, copies counted separately, and $`P=N(N+1)/2`$ intervals, there are $`2E-V`$ internal prefixes. The bit and name counts are

```math
\begin{aligned}
E&\le12mN^2+N(N+1),\\[0pt]
B&=3E-V+2N(m-1)+N+P\le40mN^2\le N^5,\\[0pt]
F&=2E+P+1.
\end{aligned}
```

Enumerate all positions publicly by block and site, with one position per shared bit. Assign distinct evaluation points in the field of order $`2^k=N^{40}`$. For uniformity take the first monic binary irreducible of degree $k$ in coefficient order, testing by trial division through degree $`\lfloor k/2\rfloor`$. This takes polynomial time in $N$. For existence, the roots of $`X^{2^k}-X`$ in a splitting field are distinct and form a field under addition, multiplication and inverses of nonzero elements. Elements of smaller degree belong to subfields of degree a proper divisor of $k$, hence to the roots of $`X^{2^d}-X`$ for some $`1\le d\le k/2`$. Together those sets have size less than $`2^k`$. A remaining element supplies the desired minimal polynomial.

Alice owns one list of $N$ coefficients in that basis. Bob owns two. At each point evaluate the three polynomials of degree below $N$ to obtain words $`x,y_0,y_1`$ of $k$ bits. The bit there is

```math
z=\bigoplus_{j=1}^k y_{x_j,j}. \qquad (2)
```

All strings are allowed. On any $`t\le N`$ positions, each list projects onto every tuple with $`2^{k(N-t)}`$ preimages, by completing the points to $N$ and interpolating. Under uniform physical inputs the three projections are independently uniform, and the decoded bits there are fair and independent. A read sends addresses and replies for $`2k`$ public bits. Each label needs at most $`6k`$. Computation on a player's own string is unrestricted. The proofs use the uniform law for analysis only.

The unpadded lengths are $`40m`$ and $`80m`$. Take the greatest $r$ with $`80m\le b`$ and ignore all padding. Consecutive thresholds have ratio $`2(r+1)/r\le12/5`$, so $`m=\Theta(b)`$ throughout. Use one constant legal name below the first threshold. Evaluation, enumeration and checking a name are polynomial-time uniform. The lower bounds survive by fixing both pads, which restricts labelled terms without increasing any norm or count.

## The integer list

For each gate in (1) split Alice's side by the address words for its at most three distinct nonconstant bits. For each choice split Bob's side by the decoded values using those addresses. Retain the nonzero-error rectangles with the gate label and weight $`2^i\sigma g_j`$. Each is valid throughout. We can print the address tests, value tests, names and weights in polynomial time. The number is at most $`8F2^{3k}`$, with $`2^{3k}=N^{120}`$, and the largest absolute weight is at most $`2^m`$, using at most $`m+2`$ signed binary bits.

For every input the contribution from each gate is its exact term in (1). Map these same integers to any field and drop zero terms. Each remaining rectangle gives one labelled rank-one term. Even when a weight disappears in characteristic two, the output rule remains the integer failure test. Expanding by multiplicity over the integers also gives

```math
R\le U\le 8F2^{3k}2^m. \qquad (3)
```

## Independent reconstruction of the logical test

I use a signed average on actual partial matchings. Its assignments satisfy every internal prefix update. This lets me evaluate the **entire** failure predicate on its support, including after multiplying by a test that uses bits of the gate itself.

### Shared activities and edge moments

Write $`(x)_{\underline s}=\prod_{j=0}^{s-1}(x-j)`$. Set $`c_i=N+2^{-i}`$ for $`i\lt m`$, $`c_m=N`$ and $`H_i=N+c_i`$. For each internal layer average uniformly over masks of rank $t$, then apply Lagrange interpolation at $`c_i`$ on the ranks $`0,\ldots,2N`$. This is a signed combination of genuine masks of total weight one. For $h$ distinct flags their product averages to $`(c_i)_{\underline h}/(2N)_{\underline h}`$ by counting at integer ranks. When $`h\lt2N`$, multiplication by the layer sum multiplies this average by $`c_i`$, since the interpolated polynomial then has degree at most $`h+1`$. Use the product over layers.

Given the flags, a graph has $a$ active rows and $d$ active columns. Mix uniform matchings of sizes $`0\le t\le \ell=\min(a,d,D+1)`$ on these sites with signed weights. For graph $i$ put $`H=H_i`$. For II take all sites available and $`H=N`$. Prescribe

```math
\mathbb E (t)_{\underline s}=
\frac{(a)_{\underline s}(d)_{\underline s}}{(H)_{\underline s}},
\qquad 0\le s\le \ell .
```

These linear constraints have a triangular matrix with diagonal $`s!`$, including normalization at zero. Conditional on size $t$, a prescribed matching of $s$ edges on active sites occurs with probability $`(t)_{\underline s}/((a)_{\underline s}(d)_{\underline s})`$. So its signed weight is $`1/(H)_{\underline s}`$. A conflict or inactive endpoint gives zero. If the size cutoff comes from too few available sites, no larger active matching is possible.

Use the product of these mixtures given the flags, then perform the flag average. For a positive monomial $M$ of flags and edges through degree $`D+1`$, reduce repetitions. The resulting value $`\mu(M)`$ is zero on a conflict. Otherwise it is the product of the matching denominators inverted and the flag average with all required endpoints included. A flag forced by two copies and by the adjacent graph is charged **once**. There are at most $`2D+2\le N`$ required flags. All these moments are nonnegative, and adding a flag within this range cannot increase them.

For a marked site $v$ in I write $`f_v`$ for its activity. If $M$ covers $v$, the incident-edge sum and $`f_v`$ agree on the support of $M$. If $M$ has a conflict both moments vanish. Otherwise, for $v$ uncovered, let $s$ count the edges of $M$ in this graph and $C$ be the formal opposite size. For $`\deg M\le D`$,

```math
\mu\left(M\sum_{e\ni v}e\right)
=\frac{C-s}{H-s}\,\mu(M f_v). \qquad (4)
```

Indeed an unused opposite site contributes its flag times the forced flags and costs an additional denominator $`H-s`$. Sum first over the whole opposite side, using the layer rule with at most $`2D+1`$ forced flags. Then subtract one for each used site since its flag is already forced. A second copy still available contributes even if its flag was forced elsewhere. This counts the right layer twice and removes used **ports** individually.

On the right $`C=H`$. On the left $`C=2c_{i+1}`$, equal to $H$ except in the last graph where $`H-C=\delta`$. Since $`H-s\ge1`$, the residual lies between zero and $`\delta\mu(M)`$. Summing over any subset of incident edges costs at most $`\mu(M)`$. In II the same calculation at an uncovered row gives exactly $`N-s`$ extensions with denominator $`N-s`$. There is no required coverage of a column.

### Prefixes and the optional columns

On each actual matching set the internal prefixes to partial incident sums. In II set the free column terminal to the full such sum. Every bit so defined is Boolean. The only possible failed gates on this signed support are last updates at unmatched required active sites, with error one. Consequently the whole failure indicator equals the terminal residual there, or zero for other updates. This also verifies the inherited use of an extra edge at the degree boundary. Outside this signed support a gate may have other errors, which the later Walsh multiplication retains.

A product of uncomplemented raw bits in I expands by replacing each internal prefix with a choice of one incident edge in its segment. At each step the sum of child moments is at most the parent moment by (4), including a repeated edge, a covered site or a conflict. Single flag or edge extensions also obey this bound. Thus all leaves together have weight at most one. One failed update inserted at the leaves costs at most $`\delta`$ in total.

In II compare the whole expansion once with a uniform injection of the $N$ columns into the $`N+1`$ rows. For a compatible leaf with $`s\le D`$ distinct edges the ratio of its signed moment to the true probability is

```math
\frac{(N+1)_{\underline s}}{(N)_{\underline s}}
=\frac{N+1}{N+1-s}\le2 .
```

Each conflict has both values zero. Under that actual injection the sum of the expanded product has expectation at most one because it evaluates to a product of bits. So its signed moment is at most two, including overlapping prefixes and free ends. Every failed row update has moment zero with these multipliers by the extension count. This avoids paying a factor at each column query.

### Interval block

For a positive monomial mark its intervals. Give it value one if some path from a singleton to the apex avoids the marks, otherwise zero. Extend linearly in the squarefree basis. An interval is closed to such paths precisely if marked or, for a nonsingleton, both immediate subintervals are closed. Toggling a mark with both predecessors present cannot change this closure or any closure above it.

If adding one singleton newly closes an interval, the resulting set has at least as many marks inside that interval as its length. Induct on length, starting with the singleton. A newly closed larger interval is itself unmarked and has a newly closed immediate subinterval. Apply induction there. From the excluded endpoint grow a path to the larger interval retaining that endpoint. This path must meet a further mark, outside the chosen subinterval. Hence below $N$ marks a singleton toggle cannot change closure at the apex.

A failed implication times any positive monomial is a difference of the two toggle values with the immediate predecessors present. A failed singleton gives the analogous singleton difference. A failed negative unit marks the apex. All three vanish in budget. The same invariant prevents reaching an apex mark by the inherited reversible moves below $N$ marks.

### Combining the tests

Multiply the three values on positive monomials and extend linearly on the formal Boolean cube, calling the result $Q$. Constants have value one. For any positive monomial $M$ of degree at most $D$ we have $`0\le Q(M)\le2`$, and for any whole failure $a$ we have $`|Q(aM)|\le2\delta`$ when $`\deg M+3\le D`$. No independence of **physical** blocks has been used. For $`\chi_T(z)=\prod_{j\in T}(1-2z_j)`$ and $`t=|T|`$, expansion has absolute coefficient sum $`3^t`$. We obtain

```math
Q(1)=1,\qquad |Q(\chi_T)|\le2\cdot3^t\quad(t\le D),\qquad
|Q(a\chi_T)|\le2\delta\,3^t\quad(t+3\le D). \qquad (5)
```

This suffices for the inherited estimates, using normalization separately at the empty set.

## Arbitrary subrectangles inside a label

Use uniform physical inputs $X,Y$. Set $`h=\sum_{|S|\le D}Q(\chi_S)\chi_S`$ on the formal cube and $`W(X,Y)=h(z(X,Y))`$. Projection implies $`\mathbb E W=1`$. Take arbitrary subsets $A$ of Alice's inputs and $C$ of Bob's. For $`t\le D+3\le N`$, write $`L_T(X,Y)=\chi_T(z(X,Y))`$. Two rows with distinct address tuples on $T$ have zero average product over Bob. Flip an entry selected by just one row and hold all other projected entries fixed. This permutation lifts to the entire input by keeping the completing evaluations fixed. Rows with equal tuples have product one.

Apply Cauchy–Schwarz over Bob and use this row calculation with a fresh independent $`X'`$.

```math
\begin{aligned}
\left|\mathbb E\,1_A(X)1_C(Y)L_T(X,Y)\right|^2
&\le \mathbb E_Y\left(\mathbb E_X 1_A(X)L_T(X,Y)\right)^2\\[0pt]
&\le\Pr[\text{addresses on }T\text{ agree for }X,X']=2^{-kt}.
\end{aligned}
\qquad (6)
```

The resulting bound is $`N^{-20t}`$. Either subset may depend on every coefficient. The proof never conditions on other decoded bits.

Suppose the whole rectangle is valid for one label $a$. In its pairing with $W$ we may replace $h$ by $`ha`$. On the **formal cube** expand $a$ in characters of its at most three positions $J$, with coefficients $`\widehat a(U)`$ of magnitude at most one by averaging. Write $`q(S)=Q(\chi_S)`$ through degree $D$ and zero above. The coefficients of $`ha`$ are

```math
b_T=\sum_{U\subseteq J}\widehat a(U)q(T\mathbin{\triangle}U).
```

This is a pointwise identity by multiplication of signs. For $`t+3\le D`$ the whole sum equals $`Q(a\chi_T)`$. For $`D-2\le t\le D+3`$ it has magnitude at most $`8\cdot2\cdot3^{t+3}=432\cdot3^t`$ by (5), and above that range it vanishes. This derivation allows the rectangle to mix every bad pattern of the label.

Only now compose with (2). Apply (6) term by term, using at most $`N^{5t}`$ supports at size $t$. Put $`\rho=3N^{-15}\le N^{-14}`$. Since $`14(D-2)\ge N`$ and $`N^{-N}=2^{-m}`$,

```math
\left|\mathbb E\,1_A1_C W\right|
\le\frac{2\delta+432\rho^{D-2}}{1-\rho}
\le872\cdot2^{-m}. \qquad (7)
```

For any nonzero labelled real rank-one term $`M=f g^{\mathsf T}`$, its support is the product of the two nonzero sets. Normalize the factors by their absolute maxima. Their product of maxima is $`\|M\|_{\max}`$. For each normalized factor, sort the distinct positive magnitudes separately on the positive and negative sides. Express each side by indicators of the sets attaining at least each magnitude, weighted by successive differences, with the appropriate sign. The sum of absolute weights per factor is at most two. Every product of indicators stays inside the label. Thus (7) loses a factor of at most four. [Slice.lean](Slice.lean) also derives that factor by splitting the sums according to sign.

In any decomposition of the all-ones matrix the pairings sum to one. The argument also applies to an absolutely summable series by entrywise convergence. Since $`4\cdot872\le2^{12}`$, we have

```math
2^{m-12}\le R\le U\le8F2^{3k}2^m. \qquad (8)
```

In particular both logarithms are $`m+O(\log b)`$. The restriction to a single label per support was used at (7). No restriction to protocol transcripts, to a fixed pattern of failure or to coordinate subsets was made.

## Exact graph costs and exceptional vertices

Use [GKRS, Definitions 12–17](https://drops.dagstuhl.de/storage/00lipics/lipics-vol124-itcs2019/LIPIcs.ITCS.2019.38/LIPIcs.ITCS.2019.38.pdf#page=19), with Definition 12 supplying the syntax referenced by Definition 13. All labels, names, orders and pairings are fixed before the input. The cost is $`\log_2|V_G|+c`$ for graph vertex set $`V_G`$ and maximum worst-case communication $c$ of one public deterministic local report. Correctness is required everywhere, with zero error.

### Lower bounds

For PPAD, proposals $`s_v,p_v`$ create an edge from $v$ to $u$ precisely when $`s_v=u`$ and $`p_u=v`$. Run the reports at $`v,s_v,p_v`$ to determine

```math
d_v=1[v=v_*]+1[s_{p_v}=v]-1[p_{s_v}=v].
```

Mutual edges cancel in the sum, including self-loops. At a nonroot the possible nonzero cases are a source with an edge out or a sink with an edge in. At the root the charges for the four degree pairs are

| Incoming | Outgoing | Charge | Obligation |
|---|---|---|---|
| 0 | 1 | 0 | Proper source |
| 0 | 0 | 1 | Sink |
| 1 | 0 | 2 | Sink and nonsource |
| 1 | 1 | 1 | Nonsource |

The root on a directed cycle shows why the informal sink count in [Remark 9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol124-itcs2019/LIPIcs.ITCS.2019.38/LIPIcs.ITCS.2019.38.pdf#page=12) needs care. A graph consisting of that cycle has no sinks or sources. The root correction used in the pin works without a proper-source promise. A nonroot isolate is required to be valid and contributes zero.

Each public bit restricts just the sender's side conditional on the transcript, so these three adaptive reports partition into at most $`2^{3c}`$ rectangles per vertex. Each nonzero-charge cell has the same valid name throughout. Split magnitude two into two units. By (8),

```math
2^{m-12}\le U\le2|V_G|2^{3c},
\qquad \log_2|V_G|+c\ge(m-13)/3. \qquad (9)
```

For PPA the root having degree one and every other vertex degree two would violate degree sum parity. This uses ordinary undirected graph degree, with two incidences for a loop if allowed. The constructed parity graph is loopless. For SoML a finite graph of mutual proposals with strictly decreasing integer levels has a sink. Thus fixed labels must cover every input, including cases where the root is the required answer.

Here is a direct test of such covers. Choose at most $`\lfloor N/3\rfloor`$ names. Set all edge bits zero and all activities and free terminals one. Every site has at least $N$ gates. Put its sole prefix change from zero to one at an unchosen gate. Pick an unchosen singleton in III and make exactly its containing intervals false. The only pyramid failure is that singleton, since each larger interval containing it has a false immediate subinterval and the apex is false. All chosen tests pass. They use at most $N$ logical bits together. Realize those values simultaneously by taking Alice's polynomial zero and interpolating Bob's first table word with the desired parity at every queried point. Thus every cover needs more than $`N/3`$ names. This gives both logarithmic lower bounds since $`\log N=\Theta(\log b)`$.

### Upper bounds

The following checks use the pinned graphs. Each call reads the same bits of (2) regardless of earlier calls. A position proved never to report can have an arbitrary fixed name.

**Gate wiring.** Give a gate six vertices with its name, three ports for the previous prefix, edge and next prefix and three spares. A port with bit one has one external wire. Connect consecutive prefix occurrences, and the two ends of each selected edge. At a row the last port is incoming and the first two are outgoing. At a column reverse directions. The incoming count minus the outgoing count is $`\sigma g_j`$. Append spares to the shorter list until equal, using at most two, and pair starts to ends by directed paths. Insert all unused vertices into the first path. If there are no live ports use a six-cycle. The only missing incoming or outgoing edges are at appended spares with a failed label. No isolate occurs. Use self for a missing proposal. Public indexing and the three bits suffice at both ends of every wire.

**PPAD.** Give graph $i$ in I exactly $`2^i`$ copies. Each intermediate activity has $`2^i`$ incoming row terminals and $`2\cdot2^{i-1}`$ outgoing column terminals. Pair them, wiring them exactly when active. The constant terminals have incoming excess $`N(2^m-1)+(N+1)-2N\cdot2^{m-1}=1`$. Pair the constants and supply the remaining incoming port from the distinguished root. It has one successor and no predecessor. For every label add a directed triangle with that name and delete one fixed edge precisely on validity. It then supplies both a valid sink and a valid source. This realizes every legal answer with at most $`6F2^{m-1}+1+3F`$ vertices and $`6k`$ bits per report. As a separate upper check, exchanging both inputs lets one open exactly the legal triangles and enter the first open path from a new root. Either proof gives linear cost including vertex names.

**PPA.** Use graph zero only, with undirected prefix and selected-edge wires. Pair the two terminal copies of each live right flag. Of the $`2N+1`$ constant left terminals supply one from the root and pair the rest. Inside each gate pair live ports, appending one spare if odd, and insert remaining vertices as for the directed paths. Again use a cycle for zero live ports. All neighbors in these pairs are distinct, with external wires between gates or incident to the root. The root has degree one. A nonroot degree different from two occurs only at an appended spare, where the error is odd. Add the same triangle test undirected for each label, so even an error of $-2$ can be reported. All required labels are valid, using at most $`9F+1`$ vertices and $`6k`$ bits per report.

**SoML.** Apply the directed rule to II. Supply row zero from a new source. Each column has a bridge supplying its own remaining row and receiving from its free terminal when active. An unsupplied bridge still has an outgoing edge. The $`2N(N+1)`$ gates and $N$ bridges give $`w=12N(N+1)+N`$ ordinary vertices. Number the source $w$. One successor step is a partial injection from $`\{0,\ldots,w\}`$ to $`\{0,\ldots,w-1\}`$. No edge enters the source. Every undefined value occurs at a valid fixed gate label. One forward or inverse entry costs at most $`6k`$. Cycles here do not affect a single step.

Make a descent with one block for each interval and one collector per interval. A false interval has level its length. Go to the first false immediate subinterval if possible, otherwise stop with its own failed implication or singleton. A true interval has level $`N+P+1`$ and goes to its collector. Number collectors from zero with level $`N+P-i`$ at index $i$. Each goes to the next. The last goes to the apex if false and stops at the negative-unit failure if true. All moves strictly decrease level. An interval can receive from at most two immediate superintervals, or at the apex just the last collector. A collector can receive from its own interval and its predecessor collector. Give the possible origins at each target distinct public ports zero and one.

Set $`J=w+F+1`$. In each block use rows $`j=J,\ldots,0`$ of width $`w+j`$, positions starting at zero.

1. Above row zero send the first $`w+1`$ positions through the injection to the row below. Give them its fixed names. An absence is a valid stop. Shift higher positions down one place, with image at least $w$ and hence disjoint.
2. At row zero stop with the block's name when descent stops. Otherwise send position $i$ to $`pw+i`$ at the target top row, for the assigned port $p$. Division by $w$ recovers the sole possible origin and its position. Confirm that origin's actual move.
3. In block zero position $`2w`$ of the top row is the distinguished root. It has no incoming route and shifts out. Reserve positions $`2w+1+t`$ there for $`0\le t\lt F`$. Add two vertices per label at rows $`J+2,J+1`$ directly above that position. The higher always leads to the lower. The lower enters the reserved position only for an invalid label, and otherwise is a valid sink with a predecessor.

At descent level $`\ell`$ use height $`\ell(J+3)+j`$. Every edge decreases height even at a row reset. The forward and inverse prescriptions are mutual. Self for absence cannot create a strictly decreasing loop. Every sink, including an isolated or unreachable one, comes from an undefined injection, a stopped block or a valid extra pair. The root is proper.

There are $`2P((J+1)w+J(J+1)/2)+2F`$ vertices, polynomial in $b$. Compute the block report for the level and bottom routing. In a middle row at most two further injection entries give both neighbors. At the top replace the inverse entry by at most one origin report or validity test. At the extra vertices the level and one test suffice. Thus $`18k`$ public bits suffice per report. The PPA and SoML upper costs are logarithmic. Each local protocol computes a report from the given inputs alone. It never follows a long path.

## Checks and remaining premises

* [reports.py](reports.py) checks all 66,282 pairs of successor and predecessor maps on one through four vertices. The raw sink count fails in 16,636 cases. All corrected charges pass. All 24 oriented or undirected local port cases pass. For widths one and two, all partial injections, all two-point pyramid assignments and both values of an extra validity bit give 256 cascades. Independent forward and inverse checks cover 132,160 vertices, 27,330 sinks and 8,266 isolates.
* [subsets.py](subsets.py) uses affine words at four points over the field of four elements. All 2,816 Gram comparisons through two points pass. Yet the four-bit parity is constant. With the example signed test the formal mean after multiplication by the label is $`-3/8`$ and the physical mean is $`-13/8`$. The pointwise expansion still agrees everywhere. For each of 65,535 nonempty row subsets the test maximizes the absolute sum over **all** compatible column subsets by taking positive or negative column sums. The maximum unnormalized absolute sum is 1,280. It also verifies signed slicing on 68 shapes of rectangles mixing all three error values. The four-point calculation is a negative control outside the guaranteed projection range.
* [weights.py](weights.py) enumerates 16,128 matching atoms in two small links with a shared layer and checks 552 exact residuals. Two copies plus an adjacent edge force just one flag. A second test deliberately reuses four evaluation points for the integer identity. The same 8,464 rectangles sum to one on all 4,096 pairs over the integers and modulo two, three, five and seven. Exactly 3,984 terms vanish modulo two. This recycling tests only the upper identity.
* The inherited checks at the three specified revisions give 16,850 small moment checks, 2,560 nonempty character Gram comparisons and 96 one-group graph trials on 191 bits and 144 labels. The first trial checks the full SoML graph, including 27 isolates. These finite sizes test the implementations separately from the asymptotic parameter choice.

[Charge.lean](Charge.lean) proves the charge bound, required-answer condition, total and per-input transcript substitution. [Walsh.lean](Walsh.lean) checks pointwise multiplication given the character law, the two degree cutoffs and the boundary estimate given the moment bound. [Slice.lean](Slice.lean) checks the factor-four step for arbitrary permitted supports. The inherited `Projection.lean`, `Layers.lean`, `Signs.lean` and `Cascade.lean` cover interpolation and projected correlations, numerical flag and balance identities, sign cancellation and the abstract row construction under their respective hypotheses. All 35 printed declarations use only the standard axioms `propext`, `Classical.choice` and `Quot.sound` or a subset.

The combined theorem is proved by hand. In particular the signed law and prefix comparison, interval induction, interpretation of the characters, support counting, geometric estimates, graph instantiation, transcript rectangles, uniformity and bit accounting above require mathematical checks beyond those formal declarations. No further assumed combinatorial bound remains in the stated scope.

### Replay

From the checkout root use Python 3, Node and the sibling Lean 4.19.0 checkout with the Mathlib revision checked below. The inherited sources are read directly from the three commits.

```sh
set -eo pipefail
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-eleven
python3 -B "$d/reports.py"
python3 -B "$d/subsets.py"
python3 -B "$d/weights.py"
node graph/github_math.cjs "$d/review.md"
python3 -B - <<'PY'
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory
import sys

base = 'programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-lift-'
with TemporaryDirectory() as scratch:
    for role, pin, names in [
        ('sparse', '65a6042a454007e52b70f0a897d02b78c4a2b5ce', ['projection']),
        ('allfields', '2aa4f071a95e742e8a90e30a2b561fbb9d88e469', ['counts', 'wires']),
        ('acyclic', '018a6d196205662a8ba51484f867a991abc176e5', ['instance', 'finite']),
    ]:
        folder = Path(scratch) / ('ge-lift-' + role)
        folder.mkdir()
        for name in names:
            path = name + '.py'
            (folder / path).write_bytes(check_output(['git', 'show', pin + ':' + base + role + '/' + path]))
    run([sys.executable, '-B', 'ge-lift-allfields/counts.py'], cwd=scratch, check=True)
    run([sys.executable, '-B', '-c', '''import sys
sys.path.insert(0,"ge-lift-sparse")
from projection import fibers, run
print("Gram entries", fibers())
print("one-group example", run("evaluation"))'''], cwd=scratch, check=True)
PY
root="$PWD"
base=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets
(
  work="$root/$d"
  export PATH="$HOME/.elan/bin:$PATH"
  cd "$root/../math"
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  lean --version
  for entry in \
    65a6042a454007e52b70f0a897d02b78c4a2b5ce:$base/ge-lift-sparse/Projection.lean \
    2aa4f071a95e742e8a90e30a2b561fbb9d88e469:$base/ge-lift-allfields/Layers.lean \
    2aa4f071a95e742e8a90e30a2b561fbb9d88e469:$base/ge-lift-allfields/Signs.lean \
    018a6d196205662a8ba51484f867a991abc176e5:$base/ge-lift-acyclic/Cascade.lean
  do
    git -C "$root" show "$entry" | lean -t 0 -DwarningAsError=true -j 3 --stdin
  done
  for name in Slice Charge Walsh
  do
    lean -t 0 -DwarningAsError=true -j 3 --root="$work" "$work/$name.lean"
  done
)
```

## Comparison and decision

[GKRS, Remark 9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol124-itcs2019/LIPIcs.ITCS.2019.38/LIPIcs.ITCS.2019.38.pdf#page=12) gives the direction from directed protocols to partitions. Here the scalar bit lengths remain polynomial even though their unit expansion and every labelled real decomposition cost exponential mass. [Li, Pires and Robere, ITCS 2024, Theorem 39](https://drops.dagstuhl.de/storage/00lipics/lipics-vol287-itcs2024/LIPIcs.ITCS.2024.74/LIPIcs.ITCS.2024.74.pdf#page=18) separate the SOPL and PPA intersection from PPAD in the decision-tree model. That result leaves open the cost on this binary product. [Göös et al., v2, Lemmas 2–3](https://arxiv.org/pdf/2202.07761v2#page=7) give the path construction behind the shrinking rows. [De Rezende et al., v1, Lemma 4.2](https://arxiv.org/pdf/2001.02144v1#page=13) give the reversible pebbling correspondence. [Sherstov, v1, Theorem 4.3](https://arxiv.org/pdf/0906.4291v1#page=17) analyzes singular values of pattern matrices. Here (6) needs only short projections, and the expansion preceding (7) is valid even with globally dependent words.

I compared the program and historical index, semantic results, primary statements and citation records. The S2AG computer science slice dated 2026-11-10 includes 42 citing records for GKRS, ten for Li–Pires–Robere and 14 for the pattern-matrix preprint in the searches. The OpenAlex snapshot gave 53 citing records for GKRS. It overlaps other sources. Crossref links from July 2026 and arXiv metadata through 2026-12-25 leave edition matches and later citations unresolved. Priority remains open.

**Decision for `lift`.** Accept the uniform one-group claim at the pinned revision. The dense control used separate input positions and obtained a directed exponent of one third up to logarithms. The shared evaluations keep the projections used by the mass argument while bringing each input length to order $m$. This rules out a sublinear directed bound from the stated simultaneous upper guarantees alone. Reassess if the label support rule, observation model, source bytes or error requirement changes. A separate question is whether the same length and guarantees can be obtained with an explicit uniform logarithmic bound on the number of physical input bits locally inspected. This review gives no verdict on that question.
