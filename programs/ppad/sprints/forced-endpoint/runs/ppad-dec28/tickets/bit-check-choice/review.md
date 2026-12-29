# Independent check of the cost of choosing one of three endpoints

CHECK · [Sharing obligation](../../../../../../OBLIGATIONS.md) · [Pinned claim](https://github.com/amcnamara/research-complexity/blob/424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-prefixes/unrestricted.md#L13-L33) in `bit-three-prefixes` at `424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b`

| Assertion | Verdict | Scope |
| --- | --- | --- |
| Quantitative | **Confirmed** for fixed $`K\ge1`$ | One constant integer $`c_K`$ works at all widths $`m\ge3`$. All preparation, verification and output gates are charged. |
| Polynomial | **Confirmed** for fixed $`K\ge2`$ | Polynomial size for the common first bit on agreeing triples is equivalent to polynomial size for one joint choice on all triples, including mixed ones. |

Write $`F_K(m)`$ for the first optimum and $`W_K(m)`$ for the second. The bound checked here is

```math
F_K(m)\le W_K(m)\le 131072m\,F_2(c_Km)+N^{O_K(1)}.
```

The displayed multiplier is a sufficient bound on the number of copies. The model allows a fresh nonuniform Boolean DAG for every width and task, exact on its own promise. AND and OR have fan-in two, NOT is unary, and constants, wires and fan-out are free. All bits of the original print remain available. No conclusion here concerns the optimal copy count, prefix existence, deletion prices, a uniform algorithm or a circuit lower bound.

**Independence.** I recorded previous exposure to the model, agreement and labelled traces, locality two, shared parity, ordered gates, unary mass, the three-to-one bound and the signed seam. I did not recall inspecting a proof of these choice statements. Before opening this parent I tested incompatible mixed replies and zero-padded arity extensions. I also checked the incidence bound below by counting the loss from overlaps directly.

## What an arbitrary mixed reply can hide

The known source $`z=0^m`$ obeys $`P(z)=z`$, $`S(z)\ne z`$ and $`P(S(z))=z`$. A mutual arrow $`x\to y`$ requires $S(x)=y$ and $P(y)=x$. A nonzero word is eligible exactly when one of $`P(S(x))=x`$ and $`S(P(x))=x`$ holds. Loops have both, isolated vertices neither. We require exactly three eligible words. Taking the first output wire of any joint choice DAG is correct whenever all three first bits agree. This proves the lower inequality without changing any gates.

The triple $`\{001,010,100\}`$ permits zero as the reply in every coordinate. A stronger control uses any five distinct nonzero words. All ten triples on them allow the **same** reply to every Boolean test on words, namely the majority over the five. At least three words give that bit and every triple contains one. Each list of two candidates misses some triple. This challenges a decoder using only those replies, even if it asks every test. It does not constrain a DAG that also reads the print.

Indeed, every triple here is possible at arity one. Order its words as integers $`a\lt b\lt c`$. Choose a set bit $i$ of $b$, and a bit $j$ set in $c$ and clear in $a$, available at their highest difference. Set $S(x)$ to $c$ or $a$ according as bit $i$ is one or zero. Set $P(x)$ to $b$ or zero according as bit $j$ is one or zero. Each output depends on at most one bit. The only arrows are $`z\to a`$ and $`b\to c`$. The information missing from the common replies must be handled in the proof of the upper inequality.

## The interface for each Boolean label

For any fixed Boolean label $L$ on words with the linear gate bound below, a call needs a print of locality two with **exactly** the three old answers under projection, bearing first bits $L(x)$. Every call uses the same exact width $`M=c_Km`$. If all three labels are the same, each copy of an optimum for $`F_2(M)`$ must return that value. Otherwise both bits occur and any return value is legal. Different calls may have different witnesses. The proof requires no information from an off-promise copy beyond its single Boolean output.

### Why linear width is available

The [printed step](https://github.com/amcnamara/research-complexity/blob/424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-prefixes/printing.md#L5-L39) cites the [trace representation](https://github.com/amcnamara/research-complexity/blob/b986bfa61e7b6d0555982b68efde59e1a41b0185/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/traces.md#L17-L39) and [two-input representation](https://github.com/amcnamara/research-complexity/blob/b986bfa61e7b6d0555982b68efde59e1a41b0185/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/two.md#L7-L103) at `b986bfa61e7b6d0555982b68efde59e1a41b0185`. I checked their interface again for the needed multiplicity and cost.

* **Vertex circuits.** For a legal printed row, build a binary gate description of $S,P,L$. Each output of an old map can use a tree on $`2^K`$ table entries, branching on its ordered argument pins. Extend an active table by ignoring unused arguments, with legal dummy names for them. Arity zero is constant. Reused names, where allowed, select the same vertex bit. Only the generated description uses these names as wires. The original names, arities and tables are inputs to its preparation. The width plus gate count $r$ of the described circuits is $`O_K(m)`$.
* **First representation.** The complete trace includes both compositions, direction flags, a zero flag and the label masked off at zero. It has $O(r)$ wires. A hub stores it. An edge is subdivided by filling the opposite trace a layer at a time and then erasing the first. Two registers and a unary clock of length $O(r)$ suffice. Each validity constraint inspects a constant number of bits. Gate consistency by depth and the full-side direction flag determine the opposite vertex even when its register is still empty. Every subdivision vertex is internal. Only the hubs can be eligible. The hub of zero is translated to zero, leaving the old input and masked label positions unchanged.
* **Arity two.** The local updates, flags and individual tests have constant depth and total size $O(r)$. This depth controls the number of slots in the second representation. Each slot stores at most two traces of these local rules. Subtracting the trace at zero by XOR makes shifted gate updates preserve zero. The [failure registers](https://github.com/amcnamara/research-complexity/blob/b986bfa61e7b6d0555982b68efde59e1a41b0185/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/traces.md#L41-L55) force every test to pass on both sides of a mutual edge. Each of their coordinates reads at most two bits. In particular, an inactive slot cannot carry stray data and two slots cannot be active together.
* **All components.** For a mutual pair with activity, copied inputs determine the full traces by depth induction. Regenerated inputs and the same induction then determine every present prefix. At the central switch both full inputs are fixed by copying in opposite directions before either regeneration equation is used. The direction flags and source marker force the indicated port and the correct hub. Conversely the intended adjacent states reproduce one another. The blank word is a loop before the final translation. A dedicated source precedes the old source hub, now internal. The remaining hub endpoints are in bijection with the old nonzero endpoints. The final mask moves the dedicated source to zero without touching the projected label. This argument concerns mutual pairs everywhere, including components disjoint from the source.

### Price of producing the calls

A potential cost error is to charge $O(m)$ for **evaluating** a vertex circuit with free input-dependent wiring. The linear count above instead bounds the circuit **being described**. Preparation can scan the explicit row to set each address and truth bit, compute the shifts on the designated traces, and generate all output records. The two representations have polynomial-time printers on these gate descriptions. Unrolling bounded scans, choices and arithmetic gives polynomially many charged Boolean gates per print. Take a polynomial clock and arbitrary defaults on malformed inputs. This avoids needing the stronger shared preparation bound in the parent.

The parent's optional source extension also works. It inserts a new source and a bridge before the tagged old source, makes unused tag-zero words loops, and changes the predecessor of the tagged old source to the bridge. No incoming arrow to the old source was lost since $P(z)=z$ and $`S(z)\ne z`$. The old source now has both directions. On tagged old answers the gated label is unchanged. The extra vertices and the masking gates keep $`r=O_K(m)`$.

There are constantly many slots, each with $O(r)$ data and tests, and a constant number of guard bits per test. Choose an integer $`c_K`$ dominating the resulting width divided by $m$ uniformly, using the absolute label bound below and increasing it for any small widths. Append zeros to both output maps and ignore extra input bits. Any incident word must have zero suffix, and on that slice both compositions are unchanged. This gives the exact width $`c_Km`$ without any monotonicity assumption on circuit optima.

With $`a=\lceil\log_2(K+1)\rceil`$ and $`w=\lceil\log_2(m+1)\rceil`$, the header and $2m$ records give

```math
N=m+1+2m(a+Kw+2^K)=\Theta_K(m\log(m+1)).
```

Using the same format at cap two and the new width takes $`O_K(N)`$ printed bits per call. All live names use the new index width. Use zero-filled inactive fields, including constant output rows for the suffix. A repeated parent of a binary gate can also be collapsed to its unary diagonal if distinct names are required. Each auxiliary print can be prepared independently, so even multiplying the polynomial preparation cost by the number of calls below stays within the additive term.

## From independent replies to a list containing a true word

The [pinned coding argument](https://github.com/amcnamara/research-complexity/blob/424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-prefixes/unrestricted.md#L35-L64) uses only fixed labels. I checked the width, total calls and external theorem conditions as follows.

**Parameters.** Let $h$ be least positive with $`q=2^h\ge128k`$ for $`k=\lceil m/h\rceil`$, and put $s=128k$. Taking $h=3m$ would suffice, since $`128m\le 2^{3m}`$ for $`m\ge3`$. Hence $`kh\le m+h\le4m`$. Also $`h\ge2`$ and $`\lceil m/(h-1)\rceil\le 2k`$. Minimality gives $`q\lt512k`$. In particular $`k\le m`$ and the field has polynomial size, even when $k=1$.

**Fixed symbol tests.** For any two disjoint nonempty sets of at most three symbols, a fair Boolean table on $q$ symbols gives opposite constant images with probability at least $1/32$. Ordered triples with repetitions cover all such choices. For $256h$ independent tables the union bound is

```math
q^6(31/32)^{256h}=\big(64(31/32)^{256}\big)^h\lt1.
```

Thus the nonuniform DAG can fix one family at each width. The tables depend only on width and their lookup gates are counted. This is the separation property of [Stinson and Zaverucha, Definition 1.2](https://cs.uwaterloo.ca/~dstinson/papers/shfv3.pdf#page=1).

**Label size.** Zero-pad each word to $kh$ bits. Interpret the blocks in a binary basis of the field of size $q$ as coefficients of a polynomial of degree below $k$. Use $s$ fixed distinct evaluation points. At a fixed point, evaluation is a binary linear map with $h$ output bits. Group its input columns by their entire $h$-bit pattern. The group parities cost at most $m$ XORs, and combining these parities in the outputs costs at most $qh$ XORs. There are at most $q$ patterns. A Boolean table on the symbol uses at most $q-1$ binary switches. Both XOR and a switch use at most four charged gates. Thus each label fits the bound

```math
4m+4qh+4q\le10244m,\qquad (256h)s=32768kh\le131072m.
```

The second quantity counts the parallel copies of the colour optimum. A separate dense computation for every output bit of the linear map could have cost an extra factor of $h$ in vertex width.

**Agreement.** At each point take any ordered triple, repetitions allowed, whose images contain the corresponding replies for every test. The actual three symbols qualify. All $`q^3`$ triples can be tested in parallel using the $256h$ received bits and fixed table entries. A chain of priority switches chooses one compatible triple, with a default on impossible inputs. Discard repetitions to obtain a set of at most three symbols. Were this set disjoint from the true set, one test would force opposite replies. Therefore there is a match at every point. Counting these hits over the three fixed original words, some one word matches the chosen sets in at least $`t=\lceil s/3\rceil`$ positions. This uses neither a fixed responding endpoint nor a common symbol across different positions.

### Checking the reconstruction premise

Let $p$ be the number of **distinct pairs** of a point and one retained symbol. Then $`128k\le p\le384k`$. There can be three pairs with the same first coordinate. [Sudan, Theorem 5, author manuscript p. 8](https://people.seas.harvard.edu/~madhusudan/papers/1996/reeds-journ.pdf#page=8) requires distinct pairs, so repeated abscissae are permitted.

**Correction to the pin.** In [the displayed comparison](https://github.com/amcnamara/research-complexity/blob/424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-prefixes/unrestricted.md#L49-L56) the degree multiplier is inside the ceiling. On p. 8 of the cited manuscript it is **outside**. The sufficient threshold for degree bound $k$ is

```math
k\left\lceil\sqrt{2(p+1)/k}\right\rceil-\lfloor k/2\rfloor.
```

The expression in the pin need not bound this threshold. Take $m=110$, $h=11$, $k=10$, $s=1280$, $p=3380$. These parameters allow 820 three-symbol sets and 460 two-symbol sets. In the stated range one has

```math
26^2 k\lt 2(p+1)\le27^2k,\qquad 260^2\lt2(p+1)k\le261^2.
```

The manuscript gives $`10\cdot27-5=265`$, while moving the factor inside the ceiling gives $261$. This is a counterexample to the intermediate comparison only. The required agreement is $t=427$. For all parameters the direct bound is

```math
2(p+1)\le 768k+2\le770k\le28^2 k,\qquad k\left\lceil\sqrt{2(p+1)/k}\right\rceil-\lfloor k/2\rfloor\le28k\lt42k\le t.
```

This verifies the actual premise and leaves both assigned verdicts unchanged.

The [note after step D on p. 6](https://people.seas.harvard.edu/~madhusudan/papers/1996/reeds-journ.pdf#page=6) permits deterministic running time polynomial also in the field size. Here both the pair count and field size are polynomial in $m$. This is an application of the published reconstruction result. The field description and arithmetic have polynomial Boolean cost, even using fixed operation tables with charged lookups. Deduplication and compaction use polynomially many comparisons and switches. One may unroll the deterministic computation for every possible value of $p$ and select the corresponding result. There are polynomially many lengths. Thus the whole list step, including all choices and bit operations, has polynomial gate count.

**Independent list bound.** Suppose twelve distinct polynomials of degree at most $k$ qualified. Their sets of matching pairs each have size at least $42k$. Each two such sets overlap in at most $k$ pairs, since a common pair requires a root of the nonzero difference and only one symbol at that point can match both. When adding the next set after $j$ earlier sets, at most $jk$ matches are already covered. The union would contain at least

```math
12\cdot42k-\binom{12}{2}k=438k\gt384k
```

pairs. This contradiction verifies the cap of eleven independently of the parent's second-moment calculation.

### Verification and the joint output

Keep candidate coefficient words of degree below $k$ with the specified padding. The zero polynomial is allowed at this step. At least one retained word is an original answer by the agreement threshold and reconstruction guarantee. Check each candidate against the original print, discarding zero and requiring exactly one incident direction. In particular, a candidate outside the true triple cannot win by matching many symbols.

It suffices to price a simple lookup. For each of at most $K$ live arguments per output, compare the printed name with each position, gate the corresponding bit and OR the matches. This costs $O(mw)$ gates per argument. Selecting the arity and truth bit adds $`O_K(1)`$ per output since $K$ is fixed. Four proposal evaluations, both equality tests, the exclusive OR and the zero test cost $`O_K(m^2w)`$ per candidate. A priority circuit on the valid flags controls the same choice for all $m$ output bits, at $O(m)$ additional cost for this bounded list. Thus the circuit returns an entire eligible vertex even on a mixed original print. This completes the upper inequality. The use of larger polynomial overhead here avoids relying on sharp sorting or shared preparation costs.

## Polynomial equivalence

At every given width $u$, for $`K\ge2`$ the cap-two print embeds in the cap-$K$ format by wires and constants. Keep the unary header, widen the arity by adding high zeros, preserve the two name fields and insert zero fields, and copy the four table positions followed by zeros. The active table and its ordered live names are unchanged. Thus $`F_2(u)\le F_K(u)`$ at the **same** width. Apply this at $`u=c_Km`$. The print lengths there and at width $m$ are polynomially related with fixed $K$. A polynomial bound for $`F_K`$ therefore gives a polynomial bound for $`W_K`$. The first output wire proves the converse. The quantitative comparison includes $K=1$, but this fixed-width embedding gives no inference from a unary-only colour hypothesis.

## Verification, comparison and decision

* [Adverse.lean](Adverse.lean) checks the two-arrow construction under the chosen bit conditions and the common five-point reply. [controls.py](controls.py) checks all 4,985 triples of nonzero words at widths three, four and five. It checks the simultaneous replies for all 32 label patterns on five points. It also tests 70,896 record extensions across name-width transitions and caps two through eight, including 5,936 with repeated live names.
* [Layout.lean](Layout.lean) checks exact incidence and source preservation for the auxiliary source extension and zero padding, the reciprocal failure register, and legality of each label reply given the image condition. [Costs.lean](Costs.lean) checks the symbol and call bounds under the minimality conditions, the integer union bound, the correct rounding, the numerical counterexample and the agreement margin. [Matches.lean](Matches.lean) verifies the eleven-candidate bound from size and pairwise-overlap hypotheses.
* The [pinned Lean proof](https://github.com/amcnamara/research-complexity/blob/424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-prefixes/Agreement.lean) passed for compatible triples and one-third agreement. I replayed the relevant portions of [the pinned Python checks](https://github.com/amcnamara/research-complexity/blob/424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-prefixes/sharing_test.py#L1-L62) on 625 pairs of symbol sets, 137,256 coverage patterns, 2,940 graphs with a source extension and 10,000 widths. The formal checks used at most `propext`, `Classical.choice` and `Quot.sound`. The complete compiler, the interpretation of the cost bounds as physical gates, the invocation of the reconstruction theorem and the final circuit comparisons remain hand arguments.

I checked the cited author manuscripts for [the separation definition](https://cs.uwaterloo.ca/~dstinson/papers/shfv3.pdf#page=1) and [the reconstruction guarantee and its rounding](https://people.seas.harvard.edu/~madhusudan/papers/1996/reeds-journ.pdf#page=8). The comparison uses these versions. Scoped program and historical searches covered mixed labels and endpoints. The history index and DOI vectors reported staleness. I checked semantic and academic title results on separating families and list decoding. The local graph used arXiv 316 with updates through 25 December 2026, S2AG CS of 10 November 2026 with citing years from 2020 and Crossref links from July 2026. The [Sudan DOI](https://doi.org/10.1006/jcom.1997.0439) and [Stinson–Zaverucha DOI](https://doi.org/10.1109/TIT.2008.921887) resolved with respectively 156 and 3 citing records and no outgoing references in that sample. Separate arXiv records and edition equivalence were not established. No priority claim follows.

Run the checks from the repository root using the checkout's Lean 4.19.0 toolchain and the indicated Mathlib build.

```sh
set -eo pipefail
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-choice
parent=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-prefixes
pin=424c4b7d9ae7bacd2ad66410c5ddf25f6c81867b
python3 -B -Werror "$here/controls.py"
pkgs=$HOME/Workspace/math/.lake/packages
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
check_lean_file() {
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$@"
}
for file in Adverse Layout Costs Matches
do
  check_lean_file "$here/$file.lean"
done
git show "$pin:$parent/Agreement.lean" | check_lean_file --stdin
git show "$pin:$parent/sharing_test.py" | python3 -B -Werror -c '
import sys
ns = {"__name__": "checks"}
exec(sys.stdin.read(), ns)
for name in ("disjoint_sets", "stub", "parameters"):
    ns[name]()'
```

**Decision.** Retain the two stated comparisons under `sharing` using the corrected threshold. Any use of the parent should replace its intermediate rounding step. The mixed-reply examples give no unrestricted lower bound. No verdict extends to the other parent statements or later work.
