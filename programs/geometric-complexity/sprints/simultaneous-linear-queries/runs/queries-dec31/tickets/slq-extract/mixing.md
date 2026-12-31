# How much can a short sum of translated lists save?

**Author obstruction to a proposed extraction step.** Start with *any* sufficiently cheap exact scheme on the full grid satisfying (24), including its arbitrary nonlinear choice of one list per query. There is a constant-factor recoding in which even free use of many translated lists leaves the order of the [monomial table cost](cost.md) to be paid in new dimensions. This holds simultaneously on every large affine cube and allows a new dictionary for the additional readings. The recoding has polynomial storage in general. At the best rate used here it fits the actual cubic cap.

The quantifier over lists is important. We give menus of successful lists and grant their entire union. A decoder may use other lists or replace the dictionary altogether. We price the rank it adds **modulo** those menus. We do not prove that its total cost must exceed the cost of the original scheme.

## Statement

Use the [notation of the cost calculation](cost.md). Fix a degree $`d\ge1`$. Put $`\ell=\log_2 u`$, $`e=n/\ell^{d+1}`$ and take an integer $h$ with

```math
             1\le h\le\sqrt u,\qquad
             \delta=4hs/n\le 1/4.                                   \qquad (24)
```

Here $s$ is a worst-case common list bound of the supplied scheme of storage $`L\le u^3`$, hence $`s\ge u`$. Put $`q=\lceil h\ell^{4d+6}\rceil`$ and $`c=h^3 q`$. For all sufficiently large $u$ there is a fixed dictionary of size at most $`c(L+u)+1`$ with $h$ slots at each grid point. A slot means one **entire** successful common list, of length at most $`4s+u+1`$. A full decoder can simply take slot one at every point. All entries of the new dictionary can be nonzero in every coordinate.

We permit up to $h$ calls in total. A call requests a slot at a query $`a_i(x)`$, where $x$ ranges over a uniform Boolean cube of dimension $m$. Take $`\ell^2\le m\le 4u\ell`$. Each map to the grid may be any affine injection of the Boolean words. This includes arbitrary translations that stay in the grid, and different embeddings for different calls. More generally, we can include any predetermined collection of at most $`\exp(\mathrm{poly}(u))`$ tuples of maps with every individual query fiber of probability at most $`2^{-\ell^2}`$. The slot numbers can be fixed or included in that collection. For example any fixed polynomial size bound on Boolean circuits suffices, subject to the fiber condition. The collection is specified before choosing the slot assignments. The tuple used can be chosen **afterward**. Repeated requests for the same slot at the same point count once at that input. Granting every slot in a requested menu allows arbitrary choices within it at every input, including sublists, as long as the total number granted is at most $h$.

Let $`Z_x`$ be the span of the entire union of the requested lists. Allow a common invertible linear change of basis on $V$ applied to that span. Let $S$ be an arbitrary additional space of dimension $f$ fixed across the cube. Write

```math
       r(Y\mid Z)=\dim(Y+Z)-\dim Z,\qquad
       b_x=r(Y_x\mid S).
```

For every family of degree at most $d$ sections into $V$ with pointwise span $`Y_x`$, and any new spaces $`R_x`$ satisfying $`Y_x\subseteq S+Z_x+R_x`$, we have

```math
   \mathbb E_x r(R_x\mid S+Z_x)
    \ \ge\ \mathbb E_x r(Y_x\mid S+Z_x)
    \ \ge\ \tfrac14\mathbb E_x b_x-\delta f-O(e).                  \qquad (25)
```

The new spaces need obey no sparsity, precision, address or regularity condition. The same estimate applies to the cost of buying new readings since one reading adds at most one dimension.

There is also a version with a **different** invertible linear change on each call. Use distinct query and slot pairs at each input. Take $`Z_x`$ to be the sum of the separately transformed spans. In (25) subtract a further $`O(\delta^2 n)`$ on the right. All basis changes here may be arbitrary fixed real matrices, even extremely ill-conditioned. The proof also allows changes varying polynomially with $x$ of any fixed degree, provided they remain invertible on the cube.

For sections of individual width at most $w$ and global dimension $H$, apply [(22)](cost.md) in the quotient by $S$. This gives

```math
              \mathbb E_x b_x\ \ge\ (H-f)/(2^d w).                  \qquad (26)
```

In particular with $`f=0`$, $`w=O(\ell^d)`$ and $`H=\Omega(n)`$, a common basis leaves $`\Omega(n/\ell^d)`$ **additional** dimensions necessary. This applies to bounded cell cost over any polynomial-size dictionary by [(17)](../slq-information/sections.md), even a new one chosen after the cube. Conversely that many additional readings always suffice for this dimensional premise by [the monomial tables](cost.md) on the identity cube. All estimates are for exact spans.

## Recoding without assuming anything about the old addresses

Choose $c$ independent variants. A variant has independent uniform signed permutation matrices $P,Q$ of size $u$, and an independent vector $b$ uniform on $`\{0,\ldots,K^4-1\}^u`$. Store all old matrices in the form $`P^{-1}D_i Q`$ and $u$ generators of $`E_{P^{-1}b}`$. Call a shift good if every coordinate lies between $`2K`$ and $`K^4-1-2K`$. The probability that any shift is bad is at most $`4cuK/K^4=o(1)`$.

For a good shift, $`y=Pa+b`$ has its coordinates between $K$ and $`K^4-1-K`$. Expand in four radix-$K$ vectors on the original grid. Apply the supplied list policy to each digit vector. Let $`U_y`$ be the sum of these old spans, of dimension at most $`4s`$. It contains $`E_y`$ by the radix identity. Take the transformed union and the $u$ additional generators. Its span is exactly

```math
              P^{-1} U_y Q + E_a.                                  \qquad (27)
```

Indeed, it contains $`E_{a+P^{-1}b}`$, so the extra space $`E_{P^{-1}b}`$ and $`E_a`$ are interchangeable in this sum. This uses only invertibility of $Q$ and simultaneous linear recovery for all output directions. Make every entry dense if desired by adding the same matrix to every stored matrix and reading that matrix too. Choose all its coordinates to avoid zero and finitely many forbidden values. In the estimates below this adds at most one dimension per call. Repeated positions, between digits or across outputs, are charged only once.

The useful conditioning is on $y$, **before** imposing goodness. For fixed $a$ and every interior value $y$ in the range just displayed, $`b=y-Pa`$ has exactly the same probability for every $P$. Thus $P,Q$ are still independent uniform signed permutations conditional on $y$, and $`U_y`$ is fixed. This also holds jointly for different variants with given queries, even repeated queries. We will bound a bad event intersected with goodness by allowing all shifts yielding interior values in the variants used by that event. Conditioning on goodness itself in this argument could bias the permutations.

## Two uniform estimates for rotations

Identify $V$ with Euclidean space of dimension $n$ by its matrix units. Write $`\Pi_U`$ for orthogonal projection to a space $U$. Temporarily omit $`E_a`$ and the dense offset from (27). The following choices of all variants and good shifts exist simultaneously.

* Fix any tuple of $`1\le r\le h`$ query points, with repetitions allowed. Make $q$ batches assigning one variant to each point, all $qr$ variant labels distinct. In batch $j$ let $`B_j`$ be the sum of the $r$ spaces $`P^{-1}U_y Q`$ and $`t_j=\dim B_j`$. Then

```math
       M=\frac1q\sum_{j=1}^q(\Pi_{B_j}-(t_j/n)I),\qquad
       \|M\|_F^2\le n/\ell^{2d+2}.                                 \qquad (28)
```

* For any single query use **all** $c$ variants as separate batches. With $c$ in place of $q$ in the average, the right side in (28) can be reduced to $`n/(h^2\ell^{2d+2})`$.

Here $`\|\cdot\|_F`$ denotes Frobenius norm. For the proof fix a tuple and labels and condition on interior $y$ values. Within each batch write the group actions $`D\mapsto P^{-1}D Q`$ as the first action times relative actions. Given the relative actions, the first remains uniform and independent across batches. This is the elementary bijection from independent uniform group elements to a starting element and its relative elements. Thus each $`B_j`$ is a single independent rotation, by a uniform signed permutation on each axis, of a now fixed space. This step retains **the dimension of the sum**, including any dependencies within a batch.

Averaging a projector under this rotation gives $`(t_j/n)I`$. Off-diagonal entries vanish because distinct matrix units differ in a row or a column whose sign is independent. The diagonal entries agree by transitivity and the trace is fixed. For $N$ batches independence and centering give $`\mathbb E\|M\|_F^2\le n/N`$, since a centered projection of rank $t$ has squared Frobenius norm $`t-t^2/n`$.

For clarity, the bounded differences inequality used twice here is [McDiarmid's inequality as stated in Warnke, Theorem 1](https://arxiv.org/pdf/1212.5796#page=2). For independent inputs whose individual replacements change a real function by at most $`a_i`$, either one-sided tail at distance $z$ from its mean is at most $`\exp(-2z^2/\sum_i a_i^2)`$. In the present finite setting one can expose inputs successively. Each conditional expectation increment is centered given the past and lies in an interval of length at most $`a_i`$ by coupling the remaining inputs identically. Its conditional log moment generating function at zero has value and derivative zero, and its second derivative is a tilted variance at most $`a_i^2/4`$ by comparison with the interval midpoint. Integration, iteration and exponential Markov give the stated bound by optimizing the parameter.

Generate each permutation by independent swaps of position $i$ with a uniform position from one through $i$, for decreasing $i$. Each step fixes a uniformly selected remaining element. Together with signs this needs at most $`4u`$ independent choices per batch. Replacing one choice changes the final action by a conjugated product of at most two transpositions or one sign change on one axis. Thus the relative transformation $G$ on $V$ satisfies $`\mathop{\mathrm{rank}}\nolimits(G-I)\le 4u`$. The projector changes by rank at most $`8u`$, since

```math
       G\Pi G^{-1}-\Pi=(G-I)\Pi G^{-1}+\Pi(G^{-1}-I).
```

This rank estimate is formalized in [Mix.lean](Mix.lean). Both averages $M$ and $`M'`$ have operator norm at most one because each centered projection does. Since $`M'-M`$ has norm at most $`2/N`$ and rank at most $`8u`$, the change in squared Frobenius norm is at most $`32u/N`$ by taking the trace against $`M'+M`$ in an eigenbasis of the difference.

For threshold $`n/D`$ and $`N\ge2D`$, bounded differences gives failure probability at most $`\exp(-\Omega(Nu/D^2))`$. For (28) take $`N=q`$, $`D=\ell^{2d+2}`$. The exponent is at least order $`hu\ell^2`$. The log number of tests is at most

```math
            \log h+hu\log K+qh\log c=o(hu\ell^2),
```

since $`h\le\sqrt u`$ and $d$ is fixed. For the singleton estimate take $`N=c`$, $`D=h^2\ell^{2d+2}`$. The exponent is at least order $`u\ell^2`$, against $`u\log K`$ for the log count of tests. Both tail estimates are uniform in the conditioning. Taking the union bound on failures intersected with goodness, then adding the probability of any bad shift, proves existence.

## From a projector average to actual lists

Fix the variants. For every pair of a grid point and a slot number independently assign a uniform variant, once and for all. For now take expectation over those assignments. At a fixed input merge repeated pairs for the common-basis case, leaving $`r\le h`$ calls. For any space $F$ the intersection of $F$ with $`B_j`$ has dimension at most $`\mathrm{tr}(\Pi_F\Pi_{B_j})`$, as seen in an orthonormal basis of $F$ starting with that intersection. Thus (28) gives

```math
       \frac1q\sum_j\dim(F\cap B_j)
       \le \delta\dim F+\sqrt{\dim F}\,\|M\|_F
       \le \delta\dim F+e.                                         \qquad (29)
```

The labels of the $r$ calls are distinct with probability at least $`1-h^2/(2c)\ge 1/2`$. Conditional on this event their law is that of a uniformly chosen batch from a uniformly sampled array of $qr$ distinct labels, available since $`qr\le c`$. Hence (29) applies in expectation. Empty tuples trivially satisfy the same bound. Adding the target spaces and offsets increases the intersection by at most $`h(u+1)=o(e)`$. In fact for any $`F,B,C`$,

```math
         \dim(F\cap(B+C))-\dim(F\cap B)\le r(C\mid B)
```

by the dimension formula, as checked in [Mix.lean](Mix.lean). For a common basis $A$ at this input take $`F=A^{-1}(Y_x+S)`$, of dimension $`b_x+f`$. For any set of calls the drop from $`b_x`$ when conditioning additionally on $`Z_x`$ is

```math
       \dim((Y_x+S)\cap Z_x)-\dim(S\cap Z_x).
```

This is bounded above by the intersection just estimated. On collisions the residual rank is always nonnegative. Averaging and using (24) gives expected residual at least $`b_x/4-\delta f-O(e)`$.

**Separate bases.** Now expose the calls in order. For distinct query and slot pairs the next label is uniform independent of everything exposed at this input. Pull $`Y_x+S`$ plus the previous transformed spaces back by the inverse of the next basis. Its dimension is at most $`b_x+f+h(4s+u+1)`$. Conditional on the past, the singleton estimate bounds the expected drop at that step by

```math
          (4s/n)(b_x+f+h(4s+u+1))+e/h+u+1.
```

The bound holds even if the earlier spaces have unexpectedly small angles. Summing at most $h$ steps gives the extra error $`O(\delta^2 n)`$, since $`s\ge u`$. No restriction on the condition numbers of any real matrix was used.

## One policy for every cube and every family

Fix the query maps, slots, $S$, changes of basis and sections. Let $`p_a`$ be the fraction of cube words using a particular query and slot pair $a$ at least once. Then $`\sum_a p_a\le h`$ and $`\max_a p_a\le h2^{-\ell^2}`$. Replacing that pair's assigned variant changes the mean residual divided by $n$ by at most $`p_a`$. By bounded differences the probability that this mean residual in dimensions drops below its expectation by $e$ is at most

```math
           \exp\left(-\frac{2\cdot 2^{\ell^2}}{h^2\ell^{2d+2}}\right).
```

The negative log dominates every polynomial in $u$. An affine map on cube words is specified by its values on zero and the $m$ unit words, so these tuples and all allowed dimensions have at most $`\exp(\mathrm{poly}(u))`$ choices. We can add the stated predetermined tuples at the same scale.

There are uncountably many remaining choices. It suffices to count **rank patterns**, including what would happen at every local assignment of at most $h$ labels. The space of vector polynomials has dimension at most $`n\sum_{j=0}^d\binom mj`$. From any family choose a basis for its linear span as functions, preserving all the pointwise spans. Parameterize this many functions by real coefficients, padding with zeros, and include the entries of $n$ generators of $S$ and the coefficients of the basis changes. This uses only polynomially many parameters $v$. At every $x$ and local assignment use all minors of the matrices of columns giving $S$, $`Y_x+S`$, $`S+Z_x`$ and $`Y_x+S+Z_x`$. For assigned labels the stored matrices are constants. The total number $p$ of tests is at most $`\exp(\mathrm{poly}(u))`$, including $`2^m`$ inputs, at most $`c^h`$ assignments per input and all minors of polynomial-size matrices. The degrees in the real parameters are at most $n$. Which tests vanish determines the entire function of the random assignments, including its expectation.

By the [Rónyai–Babai–Ganapathy product argument, proof of Theorem 1.1](https://people.cs.uchicago.edu/~laci/papers/zero.pdf#page=5) there are at most $`(np+1)^v`$ such patterns even using a crude individual-degree count. Take the product over the nonvanishing tests in each realized pattern. Evaluation on one witness per pattern, in order of nondecreasing support size, is triangular with nonzero diagonal. A product survives only on a superset of its support. These independent polynomials have individual degrees at most $np$. This proves the stated count. Taking the union bound over representative admissible choices now gives a single assignment satisfying (25) and its separate-basis version. Finally fix all choices. Randomness is used only to prove existence. No evaluation of the data or randomized success condition enters the construction.

## Resource tests and limits

* **Any original cubic scheme.** There are $`c=O(h^4\ell^{4d+6})\le u^3`$ variants for large $u$, hence at most $`O(u^6)`$ stored forms. The recoded full-grid cost is at most $`4s+u+1=O(s)`$, with no reduction in the ambient dimension. If $`s=o(u^{3/2})`$, take $`h=\lfloor\sqrt u/\ell^d\rfloor`$. The entire granted union costs at most $`h(4s+u+1)=o(n/\ell^d)`$. For $`d=1`$ and $`s=o(n/\ell)`$ one can take constant $h$. Both satisfy (24) eventually, and even the separate-basis error is $`o(n/\ell^d)`$. Thus a theorem guaranteeing useful sections at this scale for **all polynomial-storage schemes** would indeed rule out the original hypothetical schemes. The recoding outside the cap does not justify applying a theorem assuming cubic storage to its output. In the hypothetical small-cost regime the obstruction itself already follows from (22) if the extra rank is also small. The next example distinguishes (25) from that simple observation.
* **Actual cubic test.** Start with [CONSTRUCT's rectangular fixed-count table](../slq-construct/rectangular.md) at `3c37c6027079c26f98b873eb820c34210e9ec46d`. Use half the maximal bundle length, rounded down. In that notation the maximal length $g$ tends to infinity, the number of blocks increases by at most a constant factor, and the number of possible labels per position drops from at most $u$ to at most $`\sqrt u`$. We have $`s\le Cn\log_2\ell/\ell`$ and $`L\le s\sqrt u`$ for a constant $C$. Choose $`h=\lfloor\ell/(32 C\log_2\ell)\rfloor`$ with $C$ enlarged if needed. This gives (24) and $`c=\mathrm{poly}(\ell)`$, so $`c(L+u)+1\le u^3`$. At the same asymptotic single-list cost the recoding prices even this growing collection of free calls. For common basis and $`S=0`$, no $`o(n/\ell^d)`$ mean rank augmentation supplies the required sections. A mere cap on the rank of all calls would allow order $n$, which is much too large for that conclusion. The underlying table uses [Lee, v2, Lemmas 5.1–5.2 and Section 5.3](https://arxiv.org/pdf/2612.07975v2#page=7). The count restriction, term deletion and coefficient mass have [formal support](../slq-construct/FixedCounts.lean). The whole rectangular table and its asymptotics are used as author hand proofs.
* **Anchors and separate bases.** In that example let $h$ be smaller if needed and take $a$ additional fixed full lists for free inside $S$, so $`f\le a(4s+u+1)`$. For affine sections the common-basis conclusion survives if $`ha=o(\ell/(\log_2\ell)^2)`$. For separate bases it suffices that $`h(a+h)=o(\ell/(\log_2\ell)^2)`$. These follow by substituting in (25) and (26), since $`f=o(n)`$ in either case. Arbitrary rank of the common anchor space is allowed in (25), with the indicated loss.
* **Policy boundary.** The selected menus can be extremely nonlinear. All probes in them, all their linear combinations, arbitrary cancellations and all the prescribed translations were granted. Reprogramming the whole policy can access other spaces. In particular each variant in the dictionary also works everywhere by itself. No assertion forces an optimal choice to use the menus. Arbitrary functions translating $x$ chosen in response to the assigned variants are outside the uniform count unless in the specified family. No proof of an unrestricted lower milestone follows.

## Formal scope

[Mix.lean](Mix.lean) proves the rank estimate for conjugation over a field, the extension bound on intersection, and the price in conditional rank of including all sections. Each `#print axioms` returns `propext`, `Classical.choice` and `Quot.sound`. From the checkout root, with the pinned Lean toolchain and local Mathlib build, run

```sh
D=programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-extract
( cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/Mix.lean"
)
```

The exact coding, concentration, uniformity argument, asymptotic costs and applications are hand proofs. The earlier [Charge.lean](../slq-information/Charge.lean) checks the section charge under a uniform pointwise rank cap. Equations (22) and (26) here use mean rank by the hand argument.

Run `python3 -B "$D/checks.py"` for exact small tests. On five bits the monomial tables have widths $`6,16,26`$ for degrees one through three. Over all $64$ signed row and column rotations in size two the mean projector of a specified plane is exactly $`I/2`$. A nonlinear choice between two old bases, all $`16^2`$ queries and all rotations give $`16384`$ exact coefficient identities for the simultaneous decoder with dense offsets, with union lengths seven and eleven. Finally one interior $y$ has eight signed row preimages and only two with good shift, checking the conditioning hazard. These tests exercise identities and include sizes outside (24). They do not test the asymptotic probability estimate or claim the small recoded dictionary meets the cubic cap.
