# CHECK of a gap bit at one deadline

**Confirmed in both directions** for the two statements as assigned. The proof permits a loss in the exponent. It assumes one deterministic procedure per assertion, with a common time constant and a common accuracy onset over every eligible table and deadline at a given length.

| Implication | Verdict | Parameters |
| --- | --- | --- |
| (i) fraction to (ii) bit | Confirmed | Any rational $`0\lt\eta\le\epsilon`$ |
| (ii) bit to (i) fraction | Confirmed | Any positive rational $`\epsilon`$ with $`2\epsilon\lt1`$, $`3\epsilon\lt\eta`$ and $`2C\epsilon\lt\eta`$, for the absolute listing constant $C$ below |

This is a structural equivalence. Existence of either procedure is open. The [decision obligation](../../../../../../OBLIGATIONS.md) remains open too. No graph hypothesis enters these implications. I give no separate verdict on the batch application, a graph compiler or other tickets.

**Review scope.** The eight pinned paths of `l2-decide-bit` at `12054964f629d2a5a9b703d48bc838e4cea8b589` were read with `git show` and matched all recorded digests. I froze my test and prior exposure at 02:43:27 UTC on 28 December 2026 and pinned at 02:43:54 UTC. This reused session had substantial exposure to CLOCK, prefix and census arguments, including [the fraction assertion](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/rates.md#start-with-uniform-mixed-totals) and [its earlier review](https://github.com/amcnamara/research-complexity/blob/e101a50bc3747b7523f231976cd149f8dc987b3f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-rate/review.md), graph work, literature and index leads. I recalled no prior review of this equivalence and could not exclude incidental exposure.

I challenged the [bit proof](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md) with arbitrary reversed responses inside the gap, repeated and clustered words, and changes of deadline at integer rounding boundaries. The [two-tail test](tails.md) independently shows why the weaker grid implications used for readout allow more response patterns than the actual populations. I checked the [table proof](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md) separately, especially the difference between listing length, time on one branch and the time of the deterministic procedure.

## Exact observation

Use the [published unary grammar](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) with $`u(i)=1^i0`$, $`P(z)=u(|z|)z`$ and valid $`P(e)P(w)1^a`$. Invalid encodings reject. The four header counts and every field of each simultaneous row are unary. Tapes are one-sided, an attempted exit at zero is illegal and state zero is initial. The last state is the accepting halt. A successful word has a legal path through at most $`H=2^a`$ joint transitions, allowing initial success and the last tick. Repeated accepting paths still give one word.

For table bit length $k$, word length $r$, $`R=r+1`$, $`U=2^r`$, set $`A=A_e(r,a)`$ and $`p=A/U`$. In (i) the input gives separated unary $r,a$ before $e$. The dyadic output must be within $`R^{-\epsilon}`$ for all sufficiently large $r$, simultaneously for $`k\le\epsilon\log_2 R`$ and $`H\le R^{1+\epsilon}`$. In (ii) only unary $r$ and the table are given. At $`k\le\eta\log_2 R`$ the one deadline is

```math
D_\eta(r)=2^{\lfloor(1+\eta)\log_2 R\rfloor}.
```

At this deadline the bit is zero for $`p\le1/3`$ and one for $`p\ge2/3`$. Either answer is valid in between, even infinitely often. Both clocks are $`2^{O(R)}`$ with all work, preparation and output charged and no advice.

## (i) implies (ii)

For $`\eta=u/v`$ with positive integers $u,v$, take the binary length of $`R^{v+u}`$, subtract one, then divide by $v$ rounding down. This is the required exponent because taking an integer part before division by a positive integer does not change the final floor. It works also at exact powers. Both promises of (i) hold by $`\eta\le\epsilon`$. Compare the estimate with one half. Eventually $`R^{-\epsilon}\lt1/6`$ so the decision is forced even at the included boundaries. This choice needs only the rational $`\eta`$ in the program.

The extra unary field has logarithmic length. Cap the table scan at $R$ with an arbitrary answer on overflow. Reading and comparing an entire dyadic of up to the allowed output length costs at most polynomial time in that length. If an exponent is separate, compare binary lengths and significant digits before making any shift. This preserves the exponential clock.

## (ii) implies (i)

Take a rational $`\epsilon`$ satisfying the three strict inequalities above. The constant $C$ depends only on the syntax and the fixed interpreter. Set

```math
q=4\cdot 2^{\lceil\epsilon\log_2 R\rceil},\qquad M=2q^2,\qquad L=4R.
```

Thus $`4R^\epsilon\le q\lt8R^\epsilon`$. For each $`1\le i\lt q`$, use the transformed table on length $L$ with threshold $`2iq`$. The varying machine receives a seed as its word. The deterministic procedure sends **only the length and that table** to the bit procedure.

### Seed populations and grid

Use a mask of $r$ bits and successive windows of length $r$ on another $`r+M-1`$ bits, as in [the earlier fixed-grid comparison](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#recovering-accuracy-from-the-gap-bit). Since $`2\epsilon\lt1`$, the required $`2r+M-1`$ bits fit in $L$ eventually. Ignore the remaining bits. Take exclusive-or of the mask with each window. Count indices whose words are positive.

For any $`i'\lt j\lt M`$, fix the $j$ bits before window $j$, the bits after it and all padding. The free pair consists of the mask and window $j$. [Pairs.lean](Pairs.lean) proves a bijection from these two words to the two observed words. At coordinate $t$ the earlier window uses the fixed prefix or a coordinate of the later window strictly before $t$. Thus two seeds producing the same observed pair agree first on the mask bit and then on the later bit by induction. The map is a self-map of a finite set and injectivity implies surjectivity. Each ordered output pair, including a repeated word, occurs on exactly $`2^{L-2r}`$ seeds after restoring the free outside bits.

Let $Z$ count successful indices on a uniform seed. Each indicator has mean $p$ and each distinct pair has product mean $`p^2`$. Hence

```math
\mathbb E[Z/M]=p,\qquad
\mathbb E[(Z/M-p)^2]=p(1-p)/M\le 1/(8q^2).
```

Consequently at most one eighth of seeds have absolute deviation at least $`1/q`$. If $`p\le(i-1)/q`$ the passing fraction is at most one eighth. If $`p\ge(i+1)/q`$ it is at least seven eighths. These force replies zero and one, respectively. The reduction uses a finite count, with no random choices by the deterministic procedure.

Take the largest positive index $d$, defaulting to zero. If positive, its reply gives $`p\gt(d-1)/q`$. If $`d+1\lt q`$, the following zero gives $`p\lt(d+2)/q`$. At missing endpoints use $`0\le p\le1`$. Thus the dyadic $`d/q`$ has error at most $`2/q\le R^{-\epsilon}`$. The argument permits arbitrary answers left free by those two implications. Independently, the [two-tail bound](tails.md) shows that under the actual common distribution at most one threshold can be in the bit gap.

### Literal syntax and the price of a table

The payload contains $e$ and binary $a,q,i$ in four separate frames, with a digit for zero. Its bit length $m$ is at most a constant times $`k+\log_2(a+2)+\log_2(q+1)+1`$. In particular $i$ has at most the length of $q$. The interpreter obtains $r$ by measuring the external length and taking $`L/4-1`$. Encoding $r$ in the payload could spoil the bound for small $`\eta`$.

I checked the [address construction](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/fields.md#a-linear-table-in-clocks-unary-syntax) directly. For the least $`b\ge1`$ with $`b2^b\ge2m+1`$ there is room for a frame around the whole payload. At address $z$ the dedicated blank head for address $y$ has position equal to the number of disagreeing bits of $y,z$. Only the head at $z$ is at zero. The left moves requested for a proposed bit are legal precisely when that bit is correct at $z$. A following row restores the moved heads. Reversing each position increment is legal as the increment being undone is still present. Counter overflow terminates loading. The original input head can stay unchanged by listing cases for blank and both letters.

The fixed scanned alphabets and fixed number of ordinary tapes allow a bounded number of ordinary tuples per control state. Dedicated tapes always read blank, so their growing number does not cause a product of possible reads. There are $`O(b)`$ rows and states including initialization, proposals and restorations, and the fixed interpreter. Each row pays $`O(b+2^b)`$ bits with **both** state indices and every stationary triple. The unary header counts together cost $`O(b+2^b)`$. The loader starts at state zero and only the interpreter can enter the last, outgoing-free halt. For $`b\ge2`$ use $`(b-1)2^{b-1}\lt2m+1`$ to obtain $`b2^b\le4(2m+1)`$, also true for $`b=1`$. Since $`b^2\le b2^b`$ this establishes, with one absolute $C$,

```math
K\le C\big(k+\log_2(a+2)+\log_2(q+1)+1\big)
\le 2C\epsilon\log_2 R+O(\log_2\log_2(R+2)+1).
```

The cost is polynomial in the payload length for listing from the binary parameters. Reading and converting the original unary fields are charged separately. Neither exponent is encoded in the table. Thus $`2C\epsilon\lt\eta`$ gives $`K\le\eta\log_2(L+1)`$ for every query eventually.

### Source legality and the target clock

For one seed the chosen indices are distinct by the sequential visit. Exactly $`2iq`$ inclusions can be certified precisely when at least that many positions succeed. Each inclusion uses a single common row sequence. Its state transitions, initial and final states and length are checked once. Project that **same list** onto each tape. Since each row specifies every read, write and move, induction on the positions shows that the separate data and head positions are the projections of the joint configuration. Passing all tape tests is equivalent to joint legality, including the left boundary. The quantifiers cannot be interchanged. Separate choices of one suitable row for each tape need not yield any jointly legal row.

The halt test precedes the count test. A source that starts accepting needs no row. A last success at $H$ includes the last row in all projections. A first success at $`H+1`$ is excluded regardless of extra target time. No accepting state of the target is reached until all included indices pass. Repeated histories of the same seed never multiply its weight.

For the branch bound put

```math
J=k+a+\lceil\log_2(R+1)\rceil+\lceil\log_2(q+1)\rceil+10.
```

The unary header bounds the number of source tapes by $k$. Counters, field positions, the binary number $H$ with $`a+1`$ digits and a current row or block fit on short work tapes of length polynomial in $J$. The list of up to $H$ rows is separate. Appending at the end, then replaying from the beginning once per tape, costs $`O((H+1)J^{c_1})`$ per tape for a fixed power. During a replay the simulated head stays at its block while the triple is read. Its step visits at most an adjacent block. Blocks numbered zero through $H$ suffice for head motion, and $`R+H`$ blocks also contain the entire input word. Initialization, clearing and rewinding cost $`O((R+H)J^{c_2})`$ per tape, including on a failed check. Each index needs only a bounded number of scans of the seed and copies, each of length $`O(R)`$ with polynomial short-field overhead per position. No full tape or history scan is used per transition.

These prices include a factor for at most $k$ tape projections in the fixed power of $J$. The initial loading is polynomial in $m$ and fits too. Uniformly over all branches and eligible inputs the bound is

```math
O((M+1)(R+H)J^{c_0})
= O(R^{1+3\epsilon}(\log_2(R+1))^{c_0})
= o(R^{1+\eta}).
```

The actual target tick satisfies $`D_\eta(L)\gt (L+1)^{1+\eta}/2`$. Hence even just below a rounding jump, the whole test has finished by that tick for all sufficiently large $R$. This is a bound on the described table's branches. It assumes no deterministic history search.

### Uniform total cost

For $`\epsilon=u/v`$ the external procedure can cap scans of $a,k$ at $R$, compare $`2^{kv}`$ with $`R^u`$ and $`2^{av}`$ with $`R^{v+u}`$, and compute the grid using the least power of two whose $v$-th power is at least $`R^u`$. Syntax failure, overflow and seed shortage allow a bounded early answer. These precautions have polynomial cost in $R$ and are inactive on the eventual required range. They do not test an unknown onset.

All large eligible inputs produce covered calls simultaneously by the two strict slack inequalities and the common onset for (ii). A separate eventual guarantee per fixed table would not give that conclusion. The $`q-1`$ listings, unary inputs and dyadic readout have polynomial total cost in $R$. All calls together cost $`q\,2^{O(L+1)}=2^{O(R)}`$ with a common exponent. This is where the linear seed length matters. The fixed $C$ and rational density permit the required choice of a positive exponent. The same exponent controls all three parts of (i).

## Evidence, prior comparison and limits

[charges.py](charges.py) checks integer inequalities, blank-head positions and supplied event times. It confirmed 1,930 deadline crossings including 172 exact powers for the source and transformed lengths, 7,172 bit proposals with restoration checks, 378 payload charges and 21 exact length caps. In the 63 seed comparisons using illustrative exponents, the window seed fit and the fully independent seed would have exceeded the query length. The script checks the available power margin **before** logarithmic factors and unknown constants. It makes no claim about a finite compiler threshold.

I replayed [the parent's controls](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/controls.py). They reproduced all 28 pairs at each of lengths two and three, all 16 two-letter predicates at length 16, 10,454 abstract grid cases, 192 power-boundary cases and 15 large-tape payload prices. The [independent population tests](tails.md) use 517 synthetic predicates across lengths and 6,144 threshold pairs.

Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checked the following declarations with trust zero and warnings as errors.

| File | Coverage | Axioms |
| --- | --- | --- |
| [Projection.lean](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/Projection.lean) | `project` and `bounded` use a prescribed shared list. `separateFails` checks a quantifier counterexample. | `project` uses `propext`, `bounded` adds `Quot.sound`, `separateFails` uses none. |
| [Samples.lean](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/Samples.lean) | `windows` proves uniqueness, `bracket` bounds readout given its two inequalities. | `propext` and `Quot.sound` |
| [Variance.lean](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/Variance.lean) | `variance` sums the pair moments and `eighth` bounds the far set. | `propext`, `Classical.choice` and `Quot.sound` |
| [Pairs.lean](Pairs.lean) and [Tails.lean](Tails.lean) | Independent `pairBijection`, `fromMoment`, `twoTails` and `noReversal`. | `propext`, `Classical.choice` and `Quot.sound` |

The literal listing, branch bookkeeping, translation of word counts to moments and uniform asymptotic bounds are hand arguments. The checks implement no acceptance search or bit procedure.

[Chor and Goldreich, 1989](https://www.sciencedirect.com/science/article/pii/0885064X89900150) discuss sampling from two random points. I verified the record and abstract only. [Gurevich and Shelah, Section 3, Theorem 2](https://www.khoury.northeastern.edu/home/viola/classes/papers/GurevichShelah89nearly.pdf#page=6) compare nondeterministic nearly linear time on random access and multitape machines using a computation trace. The present proof exploits a common sequence of complete rows and the unary tape-count bound. It also charges the entire varying description and the exact source cutoff. Neither paper is a premise here. The [earlier project comparison](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#recovering-accuracy-from-the-gap-bit) fixes its sampling parameters for each guarantee. The new use requires growing grids, one onset and both uniform resource bounds.

I searched the project and paper indexes on census gaps, deadlines and pairwise sampling, and checked citation and reference records for [the sampling DOI](https://doi.org/10.1016/0885-064X%2889%2990015-0) and [the simulation DOI](https://doi.org/10.1007/3-540-51237-3_10). The offline snapshots included S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv 316 through 25 December and July 2026 Crossref links. Local history vectors were stale. No outgoing references appeared for these identifiers and I did not identify separate verified preprint records. Priority remains open.

**Decision.** Retain the equivalence with simultaneous onset. It leaves the existence of the bit procedure itself unresolved. An individual word can still be hidden by the allowed error. For any later proposal to weaken the onset, a distinct test is whether its exceptional inputs can contain every transformed table for a sequence of growing grids.

### Replay

```sh
set -eo pipefail
rev=12054964f629d2a5a9b703d48bc838e4cea8b589
src=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-bit
git show "$rev:$src/controls.py" | python3 -B -
python3 -B "$here/profiles.py"
python3 -B "$here/charges.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for name in Projection Samples Variance; do
    git show "$rev:$src/$name.lean" | "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin
  done
  for name in Pairs Tails; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin < "../$here/$name.lean"
  done
)
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```
