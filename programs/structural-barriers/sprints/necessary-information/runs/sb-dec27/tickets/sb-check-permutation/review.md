# A bit order with a bounded number of table intervals

**Confirmed under `redesign`.** Write $`h=2^n`$ and $`L=n-\log_2 n-\log_2 K`$. Let $`s_{\rm fixed}`$ and $`s_{\rm mix}`$ be the two optimal peak bit costs in the question. For all integers $`n\ge1`$ and all real $`1\le K\le 2n+1`$ I obtain

```math
L-4\le s_{\rm mix}\le s_{\rm fixed}\le L+9.
\qquad (1)
```

A mixture can spend many more than $K$ intervals on some seeds. The lower bound charges the average number of intervals directly. A single fixed order achieves the upper bound by dropping part of the first address and restoring one bit from the other address between table intervals.

**Scope.** The five default files for `sb-permutation` were read using `git show` at `238dc87b7fc611279a2c05a40566246a0113923e`. This verdict covers the [interval claim](https://github.com/amcnamara/research-complexity/blob/238dc87b7fc611279a2c05a40566246a0113923e/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-permutation/permutation.md) only. Every pair of $n$-bit addresses $`x,i`$ and every binary table $V$ of length $h$ is legal. The required answer is $`[x=i]V_i`$ with probability at least $2/3$. The input precedes the independent public seed. Each seed fixes a permutation of the $`h+2n`$ individual bits before any read. Layer, order, seed, description and local work are free. Only the current state and current bit carry input information into the transition. All control is charged. The output uses only public information and final state. The number $J$ of maximal runs of table reads satisfies $`J\le K`$ for the fixed order or $`\mathbb E J\le K`$ for the mixture.

**Prior exposure.** I reused a CHECK session with prior reviews of the deterministic opening, partial table, fractional, allocation, weighted and total-query claims. I had seen program records, searches, the earlier stream material and closely related squared-bias arguments. At freeze I did not recall a proof of this permutation statement. Before opening the parent I recorded a conditional interval calculation and a different construction using a selector and dropped bits. The parent's assignment also mentions a conditional test. Its proof uses all transition maps together and its construction uses a Hamming partition. This review uses a local logarithmic score and a variable-length block name.

## Lower bound by resampling one interval

Fix the test distribution before any coins. Draw the common address $`x=i`$ uniformly and independently of a uniform table. The desired bit is $`V_i`$. For a fixed seed let $W$ bound the number of states per layer, padding and relabelling each layer if necessary. Take the same $`W\le2^s`$ for every seed.

Fix a table interval with address set $A$ and reveal every table bit outside $A$. For a matched address in $A$ the entry state is now determined by the address and the revealed bits. Partition $A$ by that state. Take one resulting group $C$.

* Given the entry state, the interval sees only the fresh bits. Its exit is one of at most $W$ values, possibly chosen using every fresh bit.
* For any fixed candidate exit $b$, the suffix gives one fixed guess $`d_b(i)`$ for each $`i\in C`$. This uses the entire address and the revealed bits. No bit in $A$ is read again.

Score a guess $d$ for a bit $v$ by $`\lambda(v,d)=[v=d]\ln2-\ln(3/2)`$. For a fair bit and a fixed guess, the exponential of the score has mean one, since the two weights are $4/3$ and $2/3$. For each fixed $b$, independence gives

```math
\mathbb E\exp\left(\sum_{i\in C}\lambda(V_i,d_b(i))\right)=1.
```

The exponential for the actual exit is bounded by the sum over the possible exits. Jensen's inequality gives expected total score at most $`\ln W`$ for the group. Sum over at most $W$ groups, average out the revealed bits, then sum over the $J$ disjoint intervals. Each address occurs once. It is valid to condition on a different outside set for each interval since all the expectations return to the same uniform table law.

For the bias test recorded at freeze, the same group argument also works with signs $`\sigma_i=2[V_i=d_b(i)]-1`$ and weights $`\exp(g_i\sigma_i-g_i^2/2)`$, where $`g_i`$ is the conditional mean sign for the actual exit. For fixed $b$ the product has mean at most one by $`\cosh g_i\le e^{g_i^2/2}`$. The actual expected log weight is $`\sum_{i\in C}g_i^2/2`$. Thus Cauchy–Schwarz bounds the sum of conditional mean signs in the interval by $`\sqrt{2\lvert A\rvert W\ln W}`$, even for unequal groups. Summing and averaging bounds mean diagonal bias by $`\sqrt{2W\ln W\,\mathbb E J/h}`$. In particular, concentrating reads in a few large intervals cannot evade the test.

For the logarithmic score, pointwise success and averaging over the seeds give

```math
\frac{h\ln2}{15}
\le h\left(\frac23\ln2-\ln(3/2)\right)
\le W\ln W\,\mathbb E J .
\qquad (2)
```

The first comparison uses $`(3/2)^5\lt2^3`$. Hence $`2^n\le15Ks2^s`$. This rules out zero bits. If $`s\le n`$, replace the factor $s$ outside the exponential by $n$ and use $`15\lt16`$ to get the lower side of (1). For $`s\gt n`$ it holds immediately. A fixed order is an admissible mixture.

**Why fixing one good seed would be insufficient.** For $n=3$, use three equally probable machines. Two read the table consecutively and answer constant zero and constant one. The third stores the entire input, separating the first six table bits with the six address bits and ending with the last two table bits together. It answers exactly. This has $`\mathbb E J=3`$ and success $2/3$ on every input, yet the only seed with diagonal accuracy at least $2/3$ uses seven runs.

**Pinned proof check.** The parent stores all $W$ transitions for every run in a common report of at most $`W^{JW}`$ possibilities at that seed. The maps contain no address reads. The decoder can determine the entering state at each run by replaying earlier maps and the bits of the common address. The full-table squared-bias estimate and its linearization $`6g-1\le9g^2`$ therefore apply before averaging. I find no missing state or uniformity assumption in that proof.

## Upper bound by restoring dropped address bits

For $`n\ge8`$ choose the powers of two and remaining lengths

```math
\ell=\lfloor\log_2 n\rfloor-1,\qquad b=2^\ell,\qquad
r=\lfloor\log_2\min(K,b)\rfloor,\qquad
a=2^r,\qquad m=n-r-\ell,\qquad U=2^m.
```

Here $`a\le b\le m`$, since $`r\le\ell`$ and $`2\ell\le 2^\ell=b\le n/2`$. Split $x$ into an $r$-bit selector $t$ starting at zero, an $m$-bit word $y$, and an $\ell$-bit offset. Write $z$ for the corresponding middle word of $i$.

**Order.** Read all of $x$. Read the table in binary address order, in $a$ turns numbered from zero according to the selector field. Each turn contains $U$ consecutive blocks of $b$ bits each. Between turns $j$ and $`j+1`$ read the next bit of $z$, starting with its most significant bit. After the last turn read all still unread bits of $i$ in order. This is a permutation because $`a-1\lt m`$ and $`aUb=2^n`$. Exactly $a$ table intervals occur.

**Encoding.** For a binary word $w$, write $`C(w)`$ for the integer whose binary digits are a leading one followed by $w$. The empty word has code one. Use one data integer $`0\le d\lt4U`$ and two parity bits. The following rules include the mode in $d$.

1. During the selector reads, append bits to a leading one. As the last selector bit arrives, replace the code by one if $t=0$ and by $`2U+t`$ otherwise. An empty selector starts at one. While reading $y$, skip the first $t$ bits, setting $d$ to one on the last skipped bit. The layer gives the position and the temporary code gives $t$. Append every remaining bit to the marker by $`d\gets2d+\text{bit}`$. The offset of $x$ is used only for equality.
2. If still waiting immediately before turn $j$, the register contains the code of the suffix of $y$ after dropping $t$ bits, followed by the first $j$ bits of $z$. Append a bit between turns only while waiting. For $`j\le t`$ the number of coded bits after the marker is $`m-t+j`$. Thus $`d\lt U`$ before the selected turn, and $`U\le d\lt2U`$ at the selected turn. No separate copy of $t$ is needed.
3. At the first cell of each block with middle address $w$ in turn $j$, compare $d$ with $`C(\mathrm{rot}_j(w))`$, where rotation moves the first $j$ bits to the end. The layer determines this value. On a match replace the name by $`2U`$ and consume that very cell as the first payload bit. Every full name occurs once because rotation is bijective. For $`x=i`$ the stored name is precisely $`C(\mathrm{rot}_t(y))`$.
4. While filling, use $`[2U,3U)`$ for the partial payload with the first bit in the low position. On the last bit move it to $`[3U,4U)`$ by adding $U$. The layer gives the bit number. The saved range persists through later table reads and ignores further restoration bits. Each offset bit of $i$ selects the low or high half of the remaining payload. The layer determines the half size. This leaves one bit.

For example, at $`n=8,K=4`$ consider selector $`t=2`$ and middle word $`y=1011`$. On equal addresses the waiting codes in successive turns have binary digits $`111`$, $`1111`$ and $`11110`$. Only the last has four bits after the marker. Those bits are the rotation $`1110`$ of the selected word.

The equality check XORs an independent uniform two-bit vector for each address coordinate whose current bit is one, using the same vector on both copies. Update it on every address read. Return the saved bit if the final parity is zero and return zero otherwise. Equal addresses always pass and select the required cell. Unequal addresses leave an independent uniform contribution from a differing coordinate, so the probability of a false one is at most $1/4$. This argument needs no assumption about the payload selected on a mismatch.

There are at most $`16U`$ states. The temporary selector fits because $`t\lt m\lt U`$, and $`b\le m`$ lets a block occupy the low $m$ bits. Since $`n/b\lt4`$ and $`K/a\lt8`$ we obtain

```math
m+4=L+4+\log_2\frac{nK}{ab}\lt L+9.
```

Indeed if $`K\lt b`$ then $`K/a\lt2`$, and otherwise $a=b$ with $`K\le2n+1\le8b-1`$. For $`1\le n\lt8`$ read $`x,V,i`$ in that order. Keep $x$ and one bit, replace the bit by the selected cell at its layer and clear it on any mismatch while reading $i$. This costs $n+1$ bits and $`nK\le105`$.

**Pinned construction check.** The parent's alternative uses a head of $`a-1`$ bits. For a nonzero syndrome, flipping the bit at the position with that label gives the center. A zero syndrome needs no flip. The omitted power-of-two coordinates are determined by the stored coordinates. The first disagreement with the center on the diagonal therefore identifies the intended turn. If none occurs, the fallback turn is correct. The pinned order separates the last nonzero turn from the fallback using one middle bit, available since $`n-(a-1)-\ell\ge1`$. With $a=1$ the head is empty and no separator is needed. The first payload bit replaces the name on the matching transition. The four modes and the equality state fit the stated allowance.

## Verification coverage

* [Local.lean](Local.lean) proves the logarithmic lower bound from a list of bit instructions on the diagonal. Each instruction uses its own transition. A cut certificate splits that list around each table run. `locality` proves the prefix and suffix are unchanged by resampling the run, while inside it only the entry state and fresh bits matter. `remix` verifies the uniform resampling law. `mixture` and `lower` handle finite seed weights, the expected interval budget and a real log-width cap. In applying the formal statement, take the maximal runs of a permutation as the cut certificates and substitute the common address at both sets of address wires. These identifications are by hand. Arbitrary public tapes reduce to a distribution on finitely many deterministic machines, since the wire set, padded states, binary transition tables and output maps are finite.
* [Marker.lean](Marker.lean) checks the alternative upper construction's name encoding, updates, size and turn detection. `identifies` proves exact block selection on equal words. `available` covers differing words. `pack` counts two further bits given the bound on $d$. The order, parameter inequalities, payload and equality arguments remain hand proofs.
* Both files ran independently of any project proof under Lean 4.19.0 with zero trust and warnings fatal. All printed declarations use at most `propext`, `Classical.choice` and `Quot.sound`. I checked the nine library revisions against the local manifest, including Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. I read the pinned `Intervals.lean`. Its `Choice` import lies outside the pin, so I left that dependency and the parent build untouched.
* [rotate.py](rotate.py) tests one packed integer between layers. For four tiny orders it explores all tables, addresses and seeds, representing 2,101,312 runs. At an unread table cell it branches on both bits and merges identical pairs of state and target. For $`n=8,9`$ the same method covers all tables at 2,304 matched addresses across six orders on fixed sampled tapes. The reachable-state counts at each layer also include unequal addresses. It checks 96 block endpoints and mismatch cases at $n=16$, 526,336 budget cases through $n=512$, and the three-seed example on all 16,384 inputs. The pinned `replay.py` also passed from `git show`, including all 40,320 wire orders at $n=2$ with one sampled two-state machine per order.

Replay the independent files from the root with the built Mathlib packages.

```sh
here=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-permutation
python3 -B "$here/rotate.py"
pkgs="$HOME/Workspace/math/.lake/packages"
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for f in Local Marker; do
    "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -j 2 -DwarningAsError=true "$here/$f.lean"
done
```

## Prior work and decision

These comparisons concern attribution only. [Arunachalam and Podder, v2 Fact 4.4](https://arxiv.org/pdf/2005.04068v2#page=16) and [ITCS 2021 Fact 8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol185-itcs2021/LIPIcs.ITCS.2021.61/LIPIcs.ITCS.2021.61.pdf#page=14) concern a stationary memoryless protocol. Their transition-table simulation explains the cost per saved map in the parent. Free layers here permit a separate map for each run. [Nayak, v3 Theorem 2.3](https://arxiv.org/pdf/quant-ph/9904093v3#page=2) gives the entropy rate for random access. Equation (2) accounts for the seed-dependent number of reports. [Bollig, TR14-167, Section 3 after Definition 4](https://eccc.weizmann.ac.il/report/2014/167/download/#page=5) describes width $`O(h/\log h)`$ for the ordinary single-address multiplexer using a split address. Here the second copy on the diagonal permits restoring dropped bits between runs.

I checked index metadata and semantic searches for table intervals, oblivious branching programs, direct storage access, multiplexers and memoryless communication. The local academic graph covered S2AG computer science v2 from 10 November 2026 with citing years from 2020, arXiv 316 through 25 December and July 2026 Crossref links. DOI vectors were stale. The S2AG citation and reference counts were two and 44 for `2005.04068` with no resolution of `10.4230/LIPIcs.ITCS.2021.61`, and 70 and zero each for `quant-ph/9904093` and `10.1109/SFFCS.1999.814608`. For `10.1007/s00224-015-9657-x` they were four and zero. The Bollig comparison uses the indexed primary text because the live ECCC page returned 503. Priority remains open.

**Decision.** Accept (1) for the stated total predicate and both preselected order models. The other comparisons in the pinned publication are outside this verdict. Reassess if the pin or the order rule changes. In particular the interval proof needs a fixed set of fresh cells before their values are seen. An order chosen from data would require a separate argument. No inference to unrestricted computation follows.
