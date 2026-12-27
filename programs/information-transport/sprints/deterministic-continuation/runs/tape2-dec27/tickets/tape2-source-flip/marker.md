# Which endmarker bits preserve the accepting bound?

**Comparison model for [the sparse certificate](pins.md).** Keep the exact same source, the two last-bit choices and the full-domain decision requirement. Put $`Z=S\lfloor\log_2 S\rfloor`$ as there. If the only extra observation is one bit at the permanent endmarker, the following can hold simultaneously.

1. For every fixed decider the accepting crossing inequality (1) of [the proof](pins.md) holds outside seed mass $`2^{-\Omega(Z)}`$. In particular the event of prefix moves $`P\le AN`$ and fewer than $`cNZ`$ later moves on YES has exponentially small mass for each fixed positive $A$ and sufficiently small machine-dependent $c$.
2. One fixed deterministic decider on an initially blank tape copies through the common cut in $N-1$ steps and $`N/2`$ moves. On **all** wrong last bits it halts in two further steps with no further work moves. It decides MCSP exactly on **all** words.

The bit in this comparison is a function of $`O(Z)`$ fixed input positions. Its evaluation is supplied for free. The result isolates a resource missing from an attempted proof about the ordinary machine. It gives no cheap algorithm for generating the bit.

## A preservation principle

For an arbitrary sequence of Boolean marker functions $`b_N`$, change the input marker to carry the value $`b_N(x)`$ on the whole input $x$, first visible after the last advance. Suppose that on each YES word in our source, this **marker value** has a certificate of at most $`t=o(N)`$ positions. The set may depend on the entire word. All words of length $N$ agreeing there must give the same marker value. No behavior is prescribed for other inputs beyond the definition of $`b_N`$. Fix the functions before analyzing a machine. The exceptional seed estimate is per fixed machine and marker sequence.

Choose one such certificate per supplied YES. Use the groups and local records of [the proof of (1)](pins.md#acceptance-with-imperfect-chunks), with the following additions.

* Record the marker value and last letter in each group. Require the same last letter at the positive-advance visit after the cut. This costs a constant per group and keeps the one-letter continuation fixed, including through pauses.
* The pre-cut advances of a group consume a set of $`n_i`$ positions determined by its recorded visit cursors. Among them specify its $`k_i`$ certificate positions using the count, the binary rank of the subset in lexicographic order, and their values. Keep the certificate positions in unexchanged portions unchanged.

These additions preserve the **reference** certificate. A donor for a changed portion certifies the same local subset and carries the recorded values there. If the last position matters it agrees too. Thus the assembled input receives the reference signal, which agrees with every donor used after the marker. The visit replay is legal. It does not require the reference certificate to be found by the machine. The signal has no influence on any pre-cut movement.

Writing $`k=\sum_i k_i\le t`$ over the full groups, the extra bits are bounded by

```math
O(nj)+k+\sum_i\log_2\binom{n_i}{k_i}
\ \le\ O(nj)+t+\log_2\binom Nt
\ =\ O(nj)+o(N).
```

Indeed these are disjoint sets of consumed positions, so taking the union injects the product of local subset choices into the subsets of size $k$. Eventually $`t\le N/2`$ and the entropy bound applies. Counts and rounding are included in $`O(nj)`$. The records remain prefix-free. For each augmented record its designated positions were already fixed. The good-occurrence probability estimate uses the original uniform seed law, with no conditioning on the extra data. The proof absorbs $`O(nj)`$ into the group budget and $`o(N)`$ into the final linear inequality. This proves the first assertion for **any** such marker, even on a sound selected accepting path. The claim also covers any deterministic adaptive inspection of $`o(N)`$ raw bits returning a single marker bit, since the inspected coordinates certify its value.

## An exact control with a projected YES test

Use the single public set $C$ of [equation (2)](pins.md#statement-and-model). Define

```math
b_N(x)=1 \quad\Longleftrightarrow\quad
\exists y\in Y:\ y|_C=x|_C .
```

For lengths outside the construction take the bit to be one. Every marker value on every word has certificate $C$. Every true YES receives one. Every wrong last bit on the source receives zero by (2). A positive signal leaves the full extension problem to the machine. In particular the $`2^{N-|C|}`$ words agreeing with a given YES on $C$ outnumber the $`2^{8Z}`$ possible YES words.

Use one initially blank work tape. On the first letter write it with a start tag and advance both heads. On even-numbered letters retain the bit in the finite control and advance only the input. On later odd-numbered letters write the pending even letter and the new odd letter together in one fresh cell, advancing both heads. The last position is even at every relevant length. At the common cut the machine has a lossless copy in $`N/2`$ changed cells after $N-1$ steps and $`N/2`$ moves. Read the last letter and then the marker in two more steps. On signal zero halt in rejection with no further work moves or edits.

On signal one save the pending letter and run an exact exhaustive MCSP decision on the copy. Charge all steps through halt. The head can find the left tag, derive the length and fixed rational threshold by finite computation, and use fresh tape for scratch. No upper bound on this branch is needed. No length information or marker schedule is supplied in the initial configuration.

The paired version fits every fixed cap $`A\ge1/2`$. To fit any prescribed positive fixed cap change the finite machine. Choose a constant power of two $a$ with $`1/a\le A`$ and $`a\ge 2`$. Write and move only at positions congruent to one modulo $a$, storing all pending letters along with that new letter. For sufficiently large $n$ the final position is a multiple of $a$, hence all $`N/a`$ moves and edits again precede the cut.

## Size of a rejecting certificate

Any certificate forcing NO in the whole domain at these thresholds fixes at least $`(1-o(1))Z`$ positions. This applies in particular to every path giving a conclusive NO in a sound one-sided adaptive probe procedure. Conversely the projected test above suffices with $`O(Z)`$ fixed probes on every wrong flip. The order is sharp in this query model with free evaluation. A certificate forcing YES must fix at least $N-8Z$ positions simply by counting its completions.

For the lower bound fix $`0\lt\epsilon\lt1`$. Pad any smaller assignment arbitrarily to $`v=\lfloor(1-\epsilon)Z\rfloor`$ distinct positions. Apply the charged De Morgan partial synthesis bound [CSLib Frontier, complexityOn_le](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/PartialSynthesis.html), with $`\eta=\epsilon/2`$. Some total extension has cost at most

```math
(1+\eta)\frac{v}{\log_2 v}+O_\eta(n+1)
\ \le\ \big((1+\epsilon/2)(1-\epsilon)+o(1)\big)S\ \lt\ S ,
```

since $`\log_2 v\sim L`$ and $`n=o(S)`$. This bound charges even the constants. Thus no such assignment forces rejection. This auxiliary comparison uses a known synthesis result. Neither (1) nor (2) needs it.

## Consequence for the original test

A proof preserved under the addition of marker bits with sublinear certificates cannot force costly rejection on these particular wrong flips. Such bits preserve even the accepting path argument with its exponential seed tail. This gives a second way to separate the two branches beyond the product count, now for a **full-domain** local machine with an explicit additional observation. Returning to a blank tape **without** that observation requires pricing either the recognition of the projected assignments or a different route to the same verdict. The comparison gives no lower bound on the price of that recognition.
