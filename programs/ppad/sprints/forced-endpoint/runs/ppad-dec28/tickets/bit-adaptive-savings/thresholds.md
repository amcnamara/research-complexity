# The last printed bit depends on whether the colour is supplied

Use [the preceding compact placement](https://github.com/amcnamara/research-complexity/blob/d757f281e79486b7ba673a3d9b5316c8f6c2b38c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-printed-ambiguity/compact.md) and its [signed-clock control](https://github.com/amcnamara/research-complexity/blob/d757f281e79486b7ba673a3d9b5316c8f6c2b38c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-printed-ambiguity/colour.md). Both have three genuine answers besides zero. The first successor is a fixed internal vertex. A role specifies which of the three vertices, distinguished by public tags, is under consideration. The **whole** name in a role is an injective function of its own raw word and public data. The task is to hit one such name.

**Result for all agreeing prints.** When either common colour is possible and the colour is not supplied, one bit below the actual zero-call read threshold the exact number of witnessed Boolean calls is **one**. Both the positions and the label can be fixed in advance. At that budget there is no adaptive saving. The earlier [linear jump](https://github.com/amcnamara/research-complexity/blob/d757f281e79486b7ba673a3d9b5316c8f6c2b38c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-printed-ambiguity/tradeoff.md) was at a smaller threshold for a *specified* common colour. The difference is exactly one address suffix, even though the two thresholds have the same first-order asymptotics.

## Parameters and access

Use $`L=n^2`$ ideal membership attempts, counting every candidate including outputs. More generally take $`1\le L\lt2^a`$ and put

```math
a=\begin{cases}n&\text{compact},\\[0pt] n-1&\text{signed clocks},\end{cases}
\qquad d=a-\lfloor\log_2 L\rfloor,\qquad p=\lfloor r/\ell\rfloor.
```

Here $a$ is the dimension of **one** role for a fixed colour. In the compact case the raw bits are that colour followed by $n$ independent digits. For signed clocks the raw word has length $n$ and the colour is its parity. Conditional on either common colour, the three role words may be chosen independently. Both families admit all colour patterns before imposing agreement. We require deterministic success for every promised print and every legal total reply rule. A Boolean function of a full vertex gives its value on some answer. A repeat of the same function agrees, while mixed functions may be answered either way. Any inspected print positions used for setup, question choice, evaluation of auxiliary circuits or decoding count toward $r$. The label's only private argument is one answer vertex. There is no free access to either map.

All variable wiring consists of disjoint $\ell$-bit address suffixes. Their parities are the raw digits, one suffix per digit in each role. Every table entry, high part of an address, padding choice and other wire is fixed. This description includes the inverse map and the detached source. The total binary length with two ordered addresses and four truth bits per record of both maps is $`N=2m(2\lceil\log_2 m\rceil+4)`$ for vertex width $m$. We count the suffixes by their physical positions, even if several addresses happen to have equal values.

For lower bounds answer the first $`\ell-1`$ distinct reads of a suffix by zero, and use the last bit for one direct raw digit query. Repeated physical reads agree. Any unfinished suffix remains completable to its prescribed parity at the end. Thus at most $p$ direct digit observations suffice to simulate the entire strategy on an adverse print. Conversely a direct digit can be obtained with $\ell$ reads and $`\ell-1`$ binary XOR gates. This exact budget conversion works with adaptive choices and interleaved labels and trials.

## Direct thresholds

With the colour supplied, the threshold is $`r_0=\ell d`$. After $`p\lt d`$ direct digits, choose consistent replies, for example from any one print on that colour slice. In each role the set of words still possible has more than $L$ members. For clocks this uses one parity equation plus at most $p$ coordinate equations. Reject all attempts and choose an untested word independently in each role. Conversely, read $d$ chosen noncolour digits of one compact role, or $d$ distinct raw digits on the clocks. The remaining $`2^{a-d}\le L`$ possible names form a trial list.

With the colour unknown, the threshold is

```math
r_1=\ell(d+1).
```

For necessity suppose $`p\le d`$. Use the all-negative attempt path and return zero on each completed variable digit. This is always consistent with common colour zero. If a compact colour suffix is completed then at most $`d-1`$ noncolour digits were exposed in any role. On that colour-zero slice the previous lower bound applies.

Otherwise **both common colours remain possible** on the observed print bits. This includes signed clocks since $`p\le d\le n-1`$, leaving a free raw digit in each role. For each colour separately at least $`2^{a-d}`$ words remain in each role. To hit all triples of a fixed colour a list must exhaust one entire role on that slice. Otherwise one may choose an untested name in every role. Lists for opposite colours use disjoint names. A common list must therefore have length at least

```math
2\cdot2^{a-d}=2^{1+\lfloor\log_2 L\rfloor}\gt L.
```

Thus some agreeing print realizes all the failed guesses and observed bits, including any adaptive decisions made after the failures. This argument also applies to prefixes, so no impossible negative branch is needed. To attain the threshold read the compact colour and $d$ payload digits of one role, or $`d+1`$ distinct clock payload digits of one role without conditioning on parity. Enumerate the remaining $`2^{a-d}`$ names, computing every helper field from the raw word in the clock case. The positions are fixed.

## Consequence at one bit below each threshold

At $`r=r_1-1`$ there are still $d$ complete suffix reads. Ask the single label $`f(v)=v_0`$ for the first bit. On the entire agreeing family the response is the actual common colour, independent of the witness. Use exactly the supplied-colour strategy above. Zero calls fail by the direct lower bound. A fixed circuit can leave the last $`\ell-1`$ reads unused and take the colour and the same $d$ digit parities as its inputs to the list generator. On mixed prints the colour response would give no such conditioning in a predetermined role.

At $`r=r_0-1`$ there are just $`d-1`$ complete suffix reads. This is the comparison with the previous fixed-position constant. The leading call cost is identical with or without public colour at this *same read budget*. Fixing either colour gives a lower bound. Conversely one can ask the colour first and use the corresponding public-colour strategy, caching the answer on repetition. For fixed position sets this last conversion uses the same addresses when the two strategies differ only by relabelling the colour. In the compact family flip the common first bit and in the clock family complement one specified raw bit of each role and adjust the deterministically computed fields. Each is a known bijection between the two name slices. Binary address parities change by flipping one predetermined low bit of each affected suffix, preserving every inspected position. Relabel both the Boolean questions and the attempted names by the same bijection. These transformations use no other print reads. Thus the conditioning issue changes the direct threshold and cannot be ignored when specifying the last bit.
