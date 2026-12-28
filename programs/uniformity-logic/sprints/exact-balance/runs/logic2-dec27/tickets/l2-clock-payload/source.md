# A polynomial-time code for the shorter source

CLOCK · [Counting argument](upper.md) · [Static ranking and checks](records.py) · [Restoration in Lean](Guard.lean)

For a valid literal table of bit length $k$, one may encode a replacement in

```math
 \lambda k+O(\log(k+2))
 \qquad (12)
```

bits, with $`\lambda`$ from [the loading rate](capacity.md). Both conversions use deterministic polynomial bit time in $k+1$. The decoded object is itself a valid literal table of length at most $k$. It preserves, for every word and every deadline, existence of a legal accepting path, including success at time zero. The code bits are data for the loader. They are **not** a substitution for the unary grammar of the loaded table.

## Reduction with only local tests

Use the static deletion and terminal normalization in [the predicate count](upper.md#counting-deadline-predicates). In detail, replace writes on transitions into the accepting halt by zero, leave all moves intact and take the set of distinct rows. Each pass deletes a nonterminal row if among the current rows there is none with source equal to its target and reads agreeing with its writes on all stay coordinates. Stop at a fixed point. There are at most $k$ strict passes. Each is a polynomial number of field comparisons. Neither reachability nor acceptance on any input is tested.

For a legal successful sequence normalize its last writes. At each pass the last row is exempt. Each preceding row has the next one as a compatible successor. Thus the sequence is retained step for step. Conversely, each retained row comes from an original instruction, with a possible change only on the last writes. A last move out of cell zero would fail under either spelling. An initially accepting state is unchanged. There is no new path from shortening a dead end because no dead end is a new accepting halt. In the [fraction problem](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md#quantifiers) one counts each word once. Distinct indices with identical effects need **not** be preserved for that use. This code would not in general preserve the multiplicity of indexed histories.

Suppose $m$ rows remain. Make an ordered dictionary of their **distinct** pairs of source state and read vector, sorted lexicographically and numbered from one. Project each row to its source and redacted triples as in [equation (7)](upper.md#what-information-can-stay-hidden). Add one label in the range zero through $m$.

* For a row entering the accepting halt use zero.
* Otherwise use the first compatible dictionary entry. The fixed point guarantees existence.

All source and read fields survive projection. The dictionary can thus be recovered before any labels are interpreted. A positive label restores both target and erased writes from its pair. Label zero restores the accepting halt and leaves all writes blank. Distinct rows give distinct labelled records by this inverse, even if their projections are identical. There is no circular ordering assumption. Permuting the input rows leaves the encoded set unchanged.

## Why the label bits fit

For a record with source index $i$ and $d$ tapes, charge

```math
 w=i+3+\sum_{t=1}^d(3+u_t+v'_t+a_t)
```

with $`v'_t`$ the redacted write. For $W$ the sum, $`q+d+r+4+W\le k`$ with $q$ states and alphabet size $r$. A target contributes at least its omitted terminator and each retained row contributes one unary header bit. Let $`N_w`$ count **unlabelled** projected records of this weight, ignoring upper bounds on sources and symbols. For fixed $d,m,W$ let $C$ count all sets of $m$ distinct labelled records of total weight $W$. Invalid labels or tables in this larger space do no harm.

For $`m\ge1`$, use equation (7), then count ordered lists, including repetitions in the upper estimate. Each distinct set has $m!$ orders. Thus

```math
 \begin{aligned}
 C x^W
 &\le \frac{(m+1)^m}{m!}\left(\sum_w N_w x^w\right)^m\\[0pt]
 &\le e(eA)^m\le e,\qquad A=x^3/(1-x).
 \end{aligned}
 \qquad (13)
```

For $m=0$ take $W=0$ and $C=1$. Use $`\lceil\log_2 C\rceil`$ bits for a zero-based rank, zero bits for a singleton. This costs at most $`\lambda W+O(1)`$ bits. For each of the five integers $q,d,r,m,W$ use an ordinary binary numeral $z$ with frame $`1^{|z|}0z`$, representing zero by the one-letter zero. These are the only extra fields. This proves (12), with absolute constants. Unused ranks may be rejected.

## Effective ranking

There is no enumeration of the exponentially large alphabets of whole rows or of arbitrary row sets. The following operations implement the bound.

1. A single redacted triple of cost $`3+j`$ has $`2j+1`$ possibilities, from the coefficient of $`z^{3+j}`$ in $B(z)$. Use a table $`P(t,l)`$ counting $t$ triples and one nonnegative source index consuming a combined cost $l$, before the three fixed bits. Set $`P(0,l)=1`$ for nonnegative $l$ and zero for negative arguments. Convolve successively with the triple counts. Then $`N_w=P(d,w-3)`$. To rank or unrank the body, iterate over triples by cost and then by a fixed within-cost order. Each choice leaves a suffix count supplied by $P$. The final unspent amount fixes the source. Append the label as a digit to base $m+1$.
2. At each weight there are $`M_w=(m+1)N_w`$ records. The minimum weight is $`w_0=3+3d`$. For $`m\ge1`$ the maximum weight needed is $`w_1=W-(m-1)w_0`$. Compute suffix counts of sets, with $`D_{w_1+1}(0,0)=1`$ and all other terminal counts zero.

```math
 D_w(n,t)=\sum_{j=0}^{\min(n,M_w,\lfloor t/w\rfloor)}
 \binom{M_w}{j} D_{w+1}(n-j,t-wj),\qquad C=D_{w_0}(m,W).
```

3. In increasing weight order use the summands to select the size of the subset taken there. Within a summand take the subset rank as the more significant digit, with the suffix rank next. For elements $`0\le a_1\lt\cdots\lt a_j\lt M_w`$ use $`\sum_{i=1}^j\binom{a_i}{i}`$. This counts subsets by last element and then their shorter prefixes. Invert by taking the largest possible last element by binary search, subtracting its term and recurring with that element as exclusive bound. In particular one does not scan $M_w$ possibilities.

All loop bounds other than the binary search ranges are polynomial in $k+1$. Every projected row at fixed weight can be written in $O(k)$ literal bits before its label. All individual counts and binomial arguments have polynomial bit length, even using $`O(k^2+k\log(k+2))`$ as a bound on the bits of a list count. The lower binomial arguments are at most $m$. Products, divisions, search and table scans are deterministic polynomial-time operations on ordinary tapes. The same cost suffices for sorting, discarding duplicate rows and recovering the literal table in a fixed order.

For the application one may include $k$ in the short metadata to validate the ranges and bound all decoding loops by polynomials in that supplied length. Valid codes are always supplied there. Only the shorter source is recoded. The expanded sample-test table itself is charged in literal bits with all triples, whether or not some of its rows will be used.

## Checks

Run `python3 -B records.py` here. It verifies rational bounds for the two roots and (8), 2,047 subset ranks, all 4,326 two-record sets in a small weight range, and 96 static tables with one through three tapes. A further example includes distinct writes on stays with the same projection, a two-pass deletion, terminal left moves and duplicate rows. It checks the exact reconstruction of the **reduced** rows, invariance to listing order and the reduced cost bound. Metadata are supplied as an integer tuple in the replay. The frame cost and the equivalence on arbitrary words are hand arguments. No acceptance search is implemented.

[Delete.lean](Delete.lean) checks preservation through every round for a supplied history of compatible rows, the reverse inclusion of the retained set and equality of the available dictionaries under read-key preservation. Lean 4.19.0 reports no axioms for these three declarations. From the repository root run

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-payload
(cd lean && "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true "../$here/Delete.lean")
```
