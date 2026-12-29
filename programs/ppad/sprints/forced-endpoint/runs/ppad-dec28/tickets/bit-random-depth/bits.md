# Random tapes on the two-use clock family

This result concerns the [specific clock family](../bit-binary-uses/maps.md) at `cf15e77f64cc51babab082a306d1ecd6664875d9`. Its exact bit depth is maximal. The same examples have **linear** randomized bit depth at success $2/3$ with $`\log_2\log_2 n+O(1)`$ shared random bits. The tradeoff below also handles very small error and a bound on the support of the tape. The upper bounds here require membership in this family.

## Model and statement

Use $`k\ge1`$, $`n=256\cdot 2^{4k}`$ and $m=16n-1$. All arities and ordered tables, the layout and the promise are public. A probe chooses one of $S,P$, a word of $m$ arbitrary bits and an output index. It returns that one bit. There is no printed access in this model. A randomized tree may condition its choices on its one input-independent seed and all earlier replies. Count the maximum number of probes over inputs **and** tapes. All preparation independent of the particular instance and all computation are free. The random seed is the only source of coins.

Allow error at most $`0\le\varepsilon\le1/3`$ separately on every instance. For positive error write $`A=\log_2(1/\varepsilon)`$. With at most $R$ possible seeds the optimal adaptive map-bit cost for **either** the colour or the full unique answer is

```math
\Theta\!\left(\min\left\{nk,\ n+\frac{nk}{1+\varepsilon R}+A\right\}\right).
```

This holds even allowing arbitrary seed weights for the lower bound. Uniform seeds suffice for the upper bound. For a budget of $r$ fair bits take $`R=2^r`$, including $r=0$. With unlimited coins delete the fraction. At zero error the answer is $`\Theta(nk)`$ for every seed budget. On the same instances direct access to printed **bits** costs $`\Theta(n)`$ for all these parameters. Whole observations are [treated separately](whole.md).

## The shared instance

Here are the features needed from the construction. For $`L=2k+1`$ the clock uses $`C=L(L+1)(L+2)/3`$ positions. Including the $n$ triples, private zeros and padding gives $m$ as above, with $`2C-3L-2+9n`$ named arguments. The maximum number of occurrences of any input coordinate across the two maps is two. There is no exemption for an ignored dependency. The explicit binary format uses $`N=2m(6+2\lceil\log_2(m+1)\rceil)`$ bits.

The only varying records are the two data XORs and the successor guard XOR per triple. Each is of exactly one of the following types.

* A pool pair has two distinct names in the zero pool $`[8n,16n)`$. Pool names do not repeat.
* A signal pair has two distinct names **below** $8n$. In each live data row both XORs have this type. They read an earlier signal or clock bit and a distinct inactive data spare. The $`H=k(k+1)/2`$ live rows form a triangle. Layer $d$ has $k+1-d$ entries, starting at $d=1$. An entry at index $j$ reads the preceding entries at $j,j+1$, one per map. The first layer reads clock copies. All spares are distinct and stay inactive.

In the long graph all guard XORs use pool pairs. One of them in the short graph reads the tip of the triangle and a fresh inactive spare. The [edge equations](../bit-binary-uses/maps.md#a-guard-that-deletes-the-suffix) give a single source path with all other vertices isolated for **every** such choice. Its length is $2k+1$ in the long case and $k+1$ in the short case. Its unique nonzero endpoint is red and blue respectively. These are synthetic instances. No query need satisfy even one of the equations it is testing.

## Lower bounds

**One distribution for linear cost.** Fix any long layout, reserving two distinct fresh inactive data spares. With probability $1/2$ use this layout. Otherwise pick one of the $n$ guard indices uniformly and change just that guard's tap to the tip XOR a reserved spare different from the guard index. Nothing else changes. This distribution is specified without any tree or random tape.

Fix a deterministic tree using at most $q$ tests. On the long branch mark each guard predicate record it probes. For printed queries, mark a record if any bit of it was probed. Each unmarked change preserves the entire history by induction, even on inconsistent vertices. If the long branch is correct the tree fails on every such change. If it is incorrect its error mass is at least $1/2$. In either case its distributional error is at least

```math
\frac12\max\{0,1-q/n\}.
```

Averaging over any input-independent tape gives $`q\ge(1-2\varepsilon)n`$. This bound also applies to expected cost on the long input by using the expected number of marked records there. A full answer reveals the bit. Reading one fixed digit per guard, the digit of weight $8n$ in the first name, gives the exact colour. For the full answer, read that digit also in each successor data record to find the live set. Read all names of the $H$ live rows and use the public clock and known endpoint time. The other data and all guard coordinates vanish there. This costs $`2n+O(H\log m)=O(n)`$ printed bits. The [earlier printed proof](../bit-binary-uses/depth.md#scaling-and-other-observations) also gives exact depth $n$ for the deterministic colour.

**Small support.** The [deterministic lower bound](../bit-binary-uses/depth.md) is strictly greater than $nk/8$ on this same family. Take the $`s=\lfloor 2\varepsilon R\rfloor+1`$ heaviest seeds, or all of them if there are fewer. Their combined mass exceeds $`2\varepsilon`$. Running these trees successively and taking the weighted majority on that set is exact on every promised description. For full search one can take the majority of their first bits. Thus $`sq\gt nk/8`$. This simulation uses the **same** set of seeds for all inputs.

**Small error.** There are at most $`m^{6n}`$ different descriptions, since only $3n$ name pairs vary. A fixed distribution uniform on the distinct descriptions gives every deterministic tree of depth at most $nk/8$ error at least $`m^{-6n}`$. In particular even exponentially small errors have a quantitative test independent of the tape.

For the interpolation let $D$ be the deterministic bit depth and $M$ the number of descriptions. When $A\ge4$, take $`u=\lceil 4(\log_2 M+1)/A\rceil`$ independent copies of the proposed randomized tree. The probability their majority fails at a particular input, counting ties as failures, is at most

```math
2^u\varepsilon^{u/2}\le 2^{-uA/4}.
```

The union bound over $M$ inputs gives one fixed list of tapes correct everywhere, so $uq\ge D$. Since $`\log_2 M=O(nk)`$ and $`D\gt nk/8`$, we have $`q=\Omega(\min\{A,nk\})`$. Smaller $A$ is covered by the linear lower bound. This is an amplification argument for a tree already assumed correct with bounded error. It does not pick a new bad input for each tape. Together the three lower bounds give the stated order. With zero error, finiteness of the input family gives a correct fixed tape even for an arbitrary probability space.

## Upper bound including full search

The [previous two masks](../bit-binary-uses/decision.md#decision-for-lift) address just the bit at constant error. The following test also recovers the full answer and improves the error dependence. Inspect each of the $3n$ variable records in a fixed order. In one trial for a record use an independent uniform mask below $8n$ with the rest zero, then another independent mask on the pool with the rest zero. Query the record on both words. For either type only its own region can give a one. That happens with probability $1/2$ because the two names are distinct. Repeat until the type is certified by a one.

Every successful trial is conclusive. Once all types are known, the guard types give the colour and endpoint time. Recover the functions of the $2H$ live data records exactly with $O(H\log m)$ more probes. For example take a fixed list realizing all assignments on each set of at most four coordinates. The elementary union bound in the [earlier upper bound](../bit-binary-uses/depth.md#scaling-and-other-observations) gives such a list of length $O(\log m)$. It distinguishes any two functions on at most two inputs. The true live rows and the clock, with other data zero, suffice to evaluate all coordinates along this particular path up to the endpoint. The extra cost is $`O(k^3)=O(n)`$. This last decoding uses no further randomness.

With fresh trials this has expected linear cost with zero error. To enforce **worst-case** depth, stop after $T$ trials total and allow an arbitrary result on exhaustion. For fixed input let $Z$ count successes in $T$ trials, continuing with dummy fair trials past completion. The conditional success probability at every step is $1/2$, so $`\mathbb E[2^{-Z}]=(3/4)^T`$. For $T\ge36n$ the failure probability is at most

```math
\Pr[Z\lt3n]\le 2^{3n}(3/4)^T\le 2^{-T/4}.
```

Here $`(3/4)^3\lt1/2`$. Thus $O(n+A)$ probes suffice with unlimited coins. One literal setup supplies at most $mT$ independent bits by splitting each random word between the two tests. Only output probes are charged in this model.

## One finite random setup shared across all records

Prepare $R$ independent entire trial tapes, once for the public parameters. For an input to fail on more than an $\varepsilon$ fraction of these tapes it must fail on some $`j=\lfloor\varepsilon R\rfloor+1`$ of them. At fixed input each such event has probability at most $`2^{-jT/4}`$. A union bound over all inputs and subsets is less than one if

```math
T\ge36n,\qquad
jT/4\gt 6n\log_2 m+j\log_2(eR/j).
```

Indeed $`\binom Rj\le(eR/j)^j`$. Since $`R/j\le1/\varepsilon`$ and $`j\ge (1+\varepsilon R)/2`$, we can use $`T=O(n+A+nk/(1+\varepsilon R))`$. This proves existence of a **single** suitable public list. No adaptation to the input occurs in the list selection. On each execution one uniform seed selects an entire tape. The list can be stored in at most $RmT$ bits, or selected by exhaustive finite search with free computation. Its construction and storage are not charged as probes or promised to be efficient. With a power of two for $R$ the only runtime randomness is the $`\log_2 R`$ seed bits. At any point one can instead take the exact $O(nk)$ public list bound. These estimates prove the claimed minimum.

For fixed positive error, linear cost is possible exactly when $`R=\Omega(k)`$ in the asymptotic sense. Equivalently the smallest number of fair bits for that order is $`\log_2\log_2 n+O(1)`$. Charging those bits additively leaves the linear cost unchanged. A separate charge for the entire table of masks would be a different model.
