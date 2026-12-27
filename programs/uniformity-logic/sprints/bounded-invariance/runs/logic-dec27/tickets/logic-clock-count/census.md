# When a clock preserves counts

CLOCK · candidate under [clock](../../../../../../OBLIGATIONS.md) · 27 December 2026 UTC

**Decision.** Yes in both directions. At each fixed root use unrestricted blank histories. At the unit squared logarithm use blank one-sided histories visiting at most $`cL(t)^2`$ cells per tape at the actual accepting time $t$, with $`L(t)=\lceil\log_2(t+2)\rceil`$. Include origins and terminal moves. Keep the indices of distinct joint choices even when their effects agree. In reverse supply every previously unseen bit, including any suffix the given machine never requests.

| Direction | Count at one image size | Literal polynomial option |
|---|---|---|
| [Histories to words](forward.md) | All raw accepted words at $`G(t)`$ correspond bijectively to eligible histories at $t$. The automaton respects the cap on **all** inputs. | The power sum already is a polynomial for each fixed root. [Deterministic final rows](fill.md) give a single polynomial for the squared logarithm too. |
| [Checked words to histories](return.md) | All accepting histories at $`T(m)`$ correspond bijectively to accepted words satisfying the cap at length $m$. At the squared logarithm even target multiplier one suffices. | [A binary counter with exact total cost](literal.md) gives a single polynomial for either return. |

Both directions have strictly increasing maps, zero counts off the image, and polynomial-time maps of witnesses **with polynomial-time inverses**, per fixed description. The literal options address an exact polynomial formula separately from polynomially bounded, polynomial-time unary evaluation. The latter suffices for all the transfers below. All of these statements are structural. No counting algorithm of the target running time is assumed or obtained unconditionally.

## Exact, inclusive and unambiguous

Write $`f(i)`$ for the source count, $`g(j)`$ for the target count and $F$ for the size map, in either direction. Strict increase, $`g(F(i))=f(i)`$ and zero counts elsewhere give

```math
\sum_{j\lt F(n)}g(j)=\sum_{i\lt n}f(i),\qquad
\sum_{j\le F(n)}g(j)=\sum_{i\le n}f(i).
```

The witness map on a disjoint union keeps the actual size via $F$. The inverse extracts it from a validated witness. These facts preserve both decision polarities by testing positivity or zero. They also give exact counts from inclusive counts by subtracting consecutive totals, using zero for the empty prefix. In the other direction sum the exact answers through the unary bound. This last conversion takes polynomially many queries, all to one fixed description. Counts are **binary**. At length $m$ there are at most $`2^m`$ words and at time $t$ at most $`b^{t+1}`$ histories for some fixed branching bound $`b\ge2`$ including stop choices. The sums have polynomial bit length. Boolean inclusive answers alone lose information. For example lengths one alone and lengths one and two give the same prefix existence sequence.

There are three different uniqueness properties.

1. A deterministic verifier has at most one run on **each word**. This says nothing about how many different words of that length it accepts.
2. At most one accepting history per time is equivalent under the corresponding map to at most one accepted word per length, including sizes outside the image. At the squared logarithm apply this to eligible histories or checked words as appropriate.
3. At most one accepting witness **through every bound** is equivalent to at most one globally. This stronger property also transfers in both directions. A machine with a single possible stay at each step and an optional stop has one accepting history at each time, and $`n+1`$ through $n$.

[Slices.lean](Slices.lean) proves both sum identities, finite differencing and both equivalences of count bounds assuming just the three size-map properties. From `lean/` use `~/.elan/bin/lean -t0 -DwarningAsError=true` on its repository path prefixed by `../`. Lean 4.19.0 printed subsets of `propext`, `Classical.choice` and `Quot.sound`.

## Paths count a different object

For a fixed directed path of size $`V=2(m+1)`$, read the disjoint ordered comparisons along its traversal. Require an enabling one followed by a counted word, as in [the two-head path evaluator](../../../../../../TWO-HEADS.md) at `799d9e9d8cf77f11fb5fb9f94508e085781276d3`. The flag contributes no extra choice to a positive pattern. Among all labellings the choices of unordered pairs of names are independent of their prescribed orientations. There are $`V!/2^{m+1}`$ labellings for each pattern, by the [path count](../logic-check-path/review.md) at `f723814c0a84eacce9954c19c6f286c8179c73e3`. Thus for $`W(m)`$ counted words the numbers of positive labellings and ordered disagreeing pairs of labellings of this same path are respectively

```math
P_m=\frac{V!}{2^{m+1}}W(m),\qquad
2P_m(V!-P_m).
```

Exactly $`W(m)`$ positive comparison patterns occur. One may canonically realize each by using consecutive pairs of names in traversal order, swapping within each to match its bit. Swapping the first pair then produces a disabled partner. This chooses representatives, whereas counting all positive labellings multiplies by the displayed factor. For inclusive **labelling** totals the factor changes with size. Difference first, normalize by the size-specific factor, then sum if raw inclusive counts are wanted. This discussion concerns one path at each supported size and its labellings. Counting ordered structures or all possible order pairs needs its own convention.

## Consequence for unary counting

For a fixed verifier call the exact number of accepted words at length $m$ its census. Use two comparison classes of functions $`f:\mathbb N\to\mathbb N`$.

* For a fixed root the comparison is $`\#\mathrm P_1`$, counting accepting branches of a fixed polynomial-time machine on unary input, with the zero input included. See [Valiant, p. 411](https://www.math.cmu.edu/~af1p/Teaching/MCC17/Papers/enumerate.pdf#page=2).
* For the square cap take counts on canonical binary $`m+1`$ by a fixed nondeterministic multitape machine running on every branch in time polynomial in $`m+2`$ and visiting $`O(L(m)^2)`$ cells per tape, including the input. Measure deterministic polynomial time for computing the function on unary $m$. Equivalently the counting machine can use a separate read-only unary input with its head position charged in binary in the simulation. Counting that input to form the binary numeral is deterministic. In the reverse conversion one can simulate the unary head with a binary index and the length. Neither conversion contributes branches.

**Claim for either row.** There is one fixed promised binary two-head verifier whose exact census belongs to the indicated class and is complete for it by polynomial-time unary maps giving equality of counts. Consequently the following are equivalent.

1. Every function of the indicated class is computable deterministically in polynomial time on unary input.
2. One computable inspector returns binary counts in polynomial time per fixed description for the checked automata of that row. Equivalently use the promised automata or the blank histories of the corresponding row.
3. Even just the single complete verifier has a polynomial-time census algorithm.

One can replace exact counts by inclusive counts in the algorithmic statements. Completeness here is for exact counts. No effective bound on an inspector's exponent is needed.

**Membership and reduction to a description.** For a given checked automaton use the deterministic interval simulation with fresh choices and suffix completion from [the return](return.md). For the root case forming the binary length from unary costs polynomial time. Promised descriptions give the same counts. For a given blank machine one can also directly simulate exactly the requested number of steps, making each indexed choice once and checking eligibility as it runs, with the final size parameter known. Reject a forbidden visit before storing a larger tape, and choose legal indexed stops only at the requested time. These are machines in the respective comparison classes.

Conversely, take any machine computing such a function by its accepting paths. Choose a time majorant and, where required, a space majorant witnessing its class membership. Apply the blank timer to that procedure instead of to the interval simulation. For the root case deterministically write its unary input from the seed within the chosen budget. For the square case the binary input already fits. Preserve each indexed step and latch every accepting halt, then use only deterministic waiting. Thus acceptance at one time per input has exactly the required multiplicity. The [forward map](forward.md) now gives a fixed promised verifier. These reductions use supplied or existential majorants for the **counted machines**. For the particular simulations we compile, majorants are effective. None has to be extracted from an arbitrary algorithm known only to run in polynomial time.

**Packing descriptions into one count.** Fix the cap family. Use a single counting machine $U$ on index $n$ of the respective class. For a bit string $s$ set $`[s]=1^{|s|}0s`$. Parse the canonical binary representation of $`n+1`$ as

```math
1[x][y]0^{cv},\qquad
y=\mathrm{bin}(m+1),\qquad u=|x|,\quad v=|y|,\quad J=L(n)=3+2u+(2+c)v.
```

Here $x$ is an explicit deterministic two-head table description including a positive integer multiplier $c$. Use $`c=1`$ at a unit cap. The root can use the floor convention throughout since any input variant first returns to a blank machine and forwards to the unit promise. For specificity, store the multiplier as framed binary, the positive state count and starting index as unary integers each followed by a zero. Give each state a two-bit status for live, accepting or rejecting. For a live state give the destination index in unary followed by zero and the two move bits for each of the sixteen ordered symbol pairs in a fixed order. Reject any unused code, bad numeral, wrong number of entries, out-of-range index or wrong padding length. Require the whole encoding. Every intended input has a unique parse.

For fixed $x$ the encoding produces an index $`n=E_x(m)`$ strictly increasing in $m$. At fixed $v$ only the binary numeral increases, and at a change of $v$ the entire bit length increases. Since $`2^v\le2(m+1)`$, writing $`1^n`$ costs polynomial time in $`m+2`$ for this description, with the exponent allowed to depend on $c$. Also $`m\le n`$. Invalid encodings have count zero.

On this input $U$ runs the checked interval procedure, looking up transitions by deterministic scans of the table. It uses exactly the word choices and completion above. All bounds for **this single procedure** are uniform. The table has at most $J$ states, so $`J(m+2)^2`$ simulated steps suffice. In the squared-logarithmic case $`cv^2\le J^2`$, so even the worst valid supplied multiplier fits. The table, binary counters, positions and code validation fit in $`O(J^2)`$ cells, with no unary expansion of an unverified field. For the root case the interval itself uses at most $`m+2`$ positions, and a unary input $n$ is counted first. Each simulated step and validation scan costs a fixed polynomial in $`n+2`$. The count of $U$ at $`E_x(m)`$ is therefore exactly the checked census for $x$ at $m$.

Apply the previous blank timer and forward map **once to** $U$. This produces the claimed complete promised verifier. Every comparator function first maps to a description, then into $U$, then to this one verifier. Composition proves completeness by equality at the mapped index. Conversely, a polynomial-time exact algorithm for this fixed verifier lets one handle every checked description by computing its table code and the composed bounds. For a blank-history input first apply the effective forward compiler. This uses one computable translation with per-description polynomial time. A separate polynomial algorithm for each promised description would already give one for the complete verifier. This proves the equivalences.

**Two limits.** The universal packing only specifies exact counts at $`E_x(m)`$. Other codes can have positive counts at earlier indices. Recover an exact answer from two inclusive queries if necessary, then sum exact answers for the intended description. In contrast, the direct two clock translations do preserve inclusive counts in one query. Also the complete verifier combines arbitrary descriptions, including ambiguous ones. The direct translations preserve the uniqueness promises and give reductions on the corresponding promised domains. The argument packing all descriptions does not upgrade separate algorithms on just those domains to a uniform one.

## Tests, attribution and remaining review

Run `python3 -B transport.py` here. The [controls](transport.py) enumerate path labellings through eight vertices. The factors for zero through three word bits are $`1,6,90,2520`$. Four positive patterns at eight vertices give 10,080 positive labellings. The script then tests the explicit code for six-state tables, with arithmetic on the binary indices. Across 720 encodings it checked round trips, strictness, short and long pads and cap sizes. All 1,440 word-count comparisons with direct enumeration matched. One immediate acceptance at another code predates a permanently looping description's query at length 63. These are finite tests of the encoding and simulation. They do not materialize the large unary outputs.

**Prior result.** [Bertoni and Goldwurm, Proposition 8, p. 147](https://www.numdam.org/item/ITA_1993__27_2_135_0.pdf#page=14) already prove completeness for the census of one-way deterministic two-head languages. Their proof encodes computations of one strictly increasing duration per unary input and gives equality at the corresponding increasing word length. Their general reduction convention permits a single oracle call. [Beame, Van den Broeck, Gribkoff and Suciu, Lemma 3.8 and proof](https://homes.cs.washington.edu/~suciu/file41_paper.pdf#page=7) give a universal unary counting machine using a padded pairing, with equality on the encoded input. [Kuželka, version 1, section 2.2](https://arxiv.org/pdf/2609.32959v1#page=3) identifies both antecedents in studying a one-tape time threshold. [Chen, Müller and Yokoyama, Theorem 3.7](https://arxiv.org/pdf/2211.06121v1#page=10) concerns exact halting decision. It does not by itself count witnesses.

The additional comparison here requires binary words, a unit distance bound on every input including rejections, exact indexed witnesses and an inverse that retains all suffix choices. It also distinguishes the simultaneous tape bound from unrestricted unary counting. The complete-verifier argument relies on padding the checked table so its own interval fits the universal budget. No novelty verdict is claimed.

The shared program search and public and local literature checks used census functions, unary accepting paths, parsimonious reductions, finite ambiguity, two-head distance and exact clocks. The local graph includes S2AG CS v2 dated 10 November 2026 with citing years from 2020, arXiv 316 through 25 December and July 2026 Crossref–arXiv links. Checks included both identifiers for the symmetric model-counting paper and the later one-tape preprint. The older census title search missed the original and the Valiant DOI lookup did not resolve in the local snapshot. The original census proof and Valiant's definition were checked against the paper texts. Empty or partial indexed citation lists leave priority open.

**Next decision.** Seek independent review of multiplicity on mixed equal-effect tags, canonical timer completion and the one-clock reverse simulation. Review the optional literal polynomial variants separately, especially the fixed-width arithmetic phase. The earlier independent verdicts on existence stand on their original scope. This supplies counting comparisons under the clock obligation and leaves the unrestricted decision inspector question open.
