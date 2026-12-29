# The leading cost of three copies exceeds three

**Candidate negative answer for lift.** For the [ordered format and literal projection](records.md#format) with three input wires, locality two and at most three occurrences of each source bit, I obtain

```math
\liminf_{k\to\infty}\frac{N}{L}\ge\frac72,
\qquad
\liminf_{k\to\infty}\frac{m}{s}\ge\frac74. \qquad (1)
```

Here $`s=2^k`$ counts source wires, $m$ is the target label width, $`w=\lceil\log_2 m\rceil`$ and

```math
L=(s-3)(2k+4),\qquad N=2m(2w+4).
```

Both maps are printed, with both names and the complete four-bit truth table on every record. Constants, complemented literals, dummy positions and unused gates are charged. The layout may be nonuniform and depends only on size. There is no bound on how often a printed name is evaluated.

The requested exact bijection on nonzero endpoints, with directions and physical first bits, on every source-valid input implies this lower bound. In fact either of the following weaker guarantees suffices independently.

* Preserve existence of a red sink in both directions on all source-valid inputs.
* On sources consisting of a single **six-edge path from zero** and one isolated vertex, give every target answer the colour of the unique source answer. The same conclusion holds separately for the family of paths of one to three edges from zero with remaining labels isolated.

Require a legal target with a valid source on the indicated inputs. The promise versions impose no conditions elsewhere. No vertex decoder is used. An arbitrary separator on explicit input strings is outside this model.

## Where the extra space comes from

The [prior use bound](../bit-promised-copies/promise.md) at `191f8a425603db48e66d077b27dc1308cface816` forces almost all positions to occur at least three times at linear length on the short path family. We strengthen the counting unit to distinct output records, also for the other guarantees. A record that contributes a necessary third observation must itself have a way to affect the witness. If neither name in any opposite record ever reads its output, the witness can absorb the change except at a few pinned records.

The key is to test this dependence on a family where later source gates choose earlier ones. Call a name with few source argument bits weak. We can force almost all other names of one target map to read from a small common set while preserving many free input bits. There can be a powerful exception that follows a later choice of gate. We will force two copies in **different records** of the opposite map, while letting at most one exceptional name follow that choice freely. Enough weak names must then be printed to account for the difference.

The proof uses three intermediate results.

1. [The two-record test](records.md#two-record-test) and [its promised version](six.md#the-promised-version-of-the-two-record-test) rule out many independently variable argument words whose bits touch at most two records after erasing unread outputs. The proofs include the placement of controls and the failure of the next mutual edge.
2. [The distinct-record count](records.md#consequence-for-distinct-records), also obtained [under uniqueness](six.md), applies the test without erasure.
3. [The simultaneous restriction](bias.md) concentrates the indices of many signed names and tolerates subsequent sparse changes. We apply it to only one map at a time.

## 1. Count copies by their majority map

Work on any subsequence with $N/L$ bounded. Then $m=O(s)$, say $`m\le K s`$ for a fixed $K$. By the distinct-record count all but $o(sk)$ source name positions occur in three different target records and only in their names. In particular $`N\ge(3-o(1))L`$, so $`m\ge s`$ eventually and $w=k+O(1)$.

Let $R$ be one of $S,P$ and let $J$ be the other. Write $`A_R`$ for the number of source name positions with three such occurrences and at least two of them in $R$. Thus each position counted by $`A_R`$ has at most one occurrence in $J$ and

```math
A_S+A_P=(2-o(1))sk . \qquad (2)
```

Fix a small constant $`\theta\gt0`$. Call a name field of $J$ weak if fewer than $`2\theta k`$ of its slots contain copies of source **name** positions. Write $`W_J`$ for the number of weak fields of $J$. Each of the two names in a record counts separately.

**Claim.** For every fixed $`0\lt\delta\lt1`$, for every sufficiently small fixed $`\theta`$ depending on $`\delta,K`$, eventually

```math
A_R\le 2k W_J+\delta sk . \qquad (3)
```

The factor $2k$ comes from the capacity of one whole record read by a name. The same layout must pass the test in both choices of direction, though the source restrictions can differ.

## 2. Reserve later selectors and protect the controls

Suppose (3) fails along a subsequence. Use the [ordered family](records.md#realizing-the-test-in-ordered-pairs) with $`t=\tau s`$, where $`\tau=2^{-C}`$ is sufficiently small depending on $`\delta,K,\theta`$, fixed before taking $k$ large. The proof for promised colour uses [the modified wiring](six.md#wiring). Both versions use $6t$ controls from the first $256t$ wires and the last $16t$ wires for comparisons and output. Each control varies only one low position of a pool gate name. A selector copies either chosen argument. Ordinary middle gates XOR two entries of the same table of $t$ triples.

Scan backwards from the end of the middle interval until the late part contains at least $`\delta sk/16`$ positions counted by $`A_R`$. This is possible since $`A_R\gt\delta sk`$ and the reserved ends cost $O(tk)$. Each gate contributes at most $2k$, so the late part costs at most $`\delta sk/8`$ such positions for large $k$. All earlier middle gates form the set $G$ of possible ordinary gates, with $`|G|=\Omega_\delta(s)`$. There are enough late gates to select $t$ distinct selectors with at least $`\eta k`$ positions counted by $`A_R`$ in one chosen argument of each, where $`\eta=\delta/100`$. Indeed all gates failing the threshold together supply at most $`2\eta sk`$ such positions. Use ordinary gates for the rest.

For selector $i$ let $`H_i`$ be these positions in its chosen argument. Its full $k$-bit name will be set to the index of any gate in $G$. Say a field of $J$ is dominant for $i$ if it contains more than half the positions of $`H_i`$. There is **at most one** such field since each member of $`H_i`$ occurs in $J$ at most once. A nondominant field can depend on at most $`k-|H_i|/2`$ distinct bits of this selector name, even if it repeats other positions.

Choose the pool controls forbidding all the dominant fields, at most $t$ fields. As in [the pool count](records.md#realizing-the-test-in-ordered-pairs), each other name field has at most one distinct control position. This permits two indices over all settings of a control, and just one for a dominant field once selectors and ordinary names are fixed. The distinction matters. A field reading a selector and a free control could switch between both of the required outputs.

## 3. Concentrate the dense names

Call the low $`\ell=k-C`$ positions of both arguments of **all** ordinary middle gates the available positions for the restriction. They vary independently because the table block is aligned. For now set selector names and control positions temporarily to arbitrary fixed values and fix all other wiring outside these available positions. At most $O(tk)+O(Cs)$ source name positions lie outside the available set. This counts the two ends, the selectors and the high bits. They occupy at most three times that many target slots.

Set $`\lambda=\theta/100`$. Among the nonweak fields of $J$, set aside any with fewer than $`\theta k`$ available slots or more than $`\lambda k`$ slots occupied by selector names and controls together. Their number is $`O(t/\theta)+o(s)`$. Indeed a field in the first group has at least $`\theta k`$ slots from source names outside the available positions. The second group is charged to $O(tk)$ selector and control occurrences. Here and below the limit in $k$ is for fixed parameters, so $Cs/k=o(s)$.

Apply [the bias lemma](bias.md) to the remaining fields. Fix the resulting ordinary arguments. Add the $o(s)$ exceptional fields from the lemma to the set-aside group. Let $`\mathcal E`$ consist of this group and all weak fields. Then

```math
|\mathcal E|\le W_J+O(t/\theta)+o(s). \qquad (4)
```

All fields of $J$ outside $`\mathcal E`$ take their legal values in a common $`Q\subseteq[m]`$ of size $o(s)$. This holds through *all* settings of the selectors and controls, plus any reopening of available bits that changes at most $`\lambda k`$ further slots per such field, since $`2\lambda\lt\theta/24`$.

### Positions still available for the test

In gates of $G$, keep only positions counted by $`A_R`$ among the available bits. Exclude those meeting any field in $`\mathcal E`$, so those fields will never see the later reopening. Exclude also those touching a record of **either** map containing a control literal. Write $M$ for the number left. The losses satisfy

```math
M\ge A_R-\delta sk/8-O(tk)-O(Cs)-2\theta k W_J
          -O(tk/\theta)-o(sk). \qquad (5)
```

Here the first losses are the late part, the ends, high bits and at most $18t$ records carrying controls. Weak fields see fewer than $`2\theta k`$ source name slots each. The other excluded fields from (4) have width $`w\le2k`$. These estimates have absolute constants for the terms involving $t$ and $`t/\theta`$. Since $`W_J\le2Ks`$, we can first make the term with $`\theta W_J`$ at most $`\delta sk/16`$, then make the terms with $t$ at most $`\delta sk/16`$ and finally take $k$ large. By the assumed failure of (3),

```math
M\ge 2k W_J+\delta sk/2 . \qquad (6)
```

Keep both argument groups of each gate for counting. Later only **one** group of a chosen gate will actually be reopened. This is why it was useful to put an XOR at every ordinary gate.

## 4. Allow one extra read to follow a selector

Choose a uniform injection of the $t$ selector indices into $G$. For a completed tuple $z$ of gate choices, let $U(z)$ be the union of $Q$ and all legal indices that fields of $`\mathcal E`$ can name with these choices and arbitrary controls. Unused control codes can be included. Reopening the positions from (5) cannot change a field in $`\mathcal E`$.

Fix a selector $i$ and condition on the choices of all the others. Its own choice $g$ is uniform on $G$ minus the other $t-1$ selected gates. There is a set $`B_i`$ **independent of that choice** with

```math
|B_i|\le W_J+O(t/\theta)+o(s),\qquad
|U(z)\setminus B_i|\le1 \quad\text{for every remaining choice }g . \qquad (7)
```

To obtain it, start with $Q$. Take the union over all possible $g$ of the legal indices of every field of $`\mathcal E`$ except the one dominant for $i$, if present.

* Each field independent of this selector gives one index, with at most one extra for a control. At most $18t$ fields contain controls.
* At most $3k$ fields contain any position of this selector's varying argument. Except for its dominant field, each has at most $`2^{k-\eta k/2+1}`$ possible indices by the bound on distinct selector bits and the one possible control. Together these cost $o(s)$ even though their values may be different for every choice on a large subset of gates.
* The omitted field has no control position. For any completed tuple it contributes at most **one** additional index, independent of which table, roles or demands are programmed. If it is outside $`\mathcal E`$, its legal values are already covered by $Q$.

Together with (4) this proves (7). We never take a union over different choices of the other selectors in forming $`B_i`$.

For each position in (5) choose two different records of $R$ containing it. Count a miss for that position at a chosen gate if at least one of these record indices lies outside $U(z)$. Across all possible choices of $g$, at most $`(2w+4)|B_i|`$ positions have **either** designated record indexed by $`B_i`$, since one index of $R$ has only $2w+4$ slots. Every position with both indices outside $`B_i`$ is a miss when its gate is chosen. The one extra index in (7) cannot cover both. Thus the sum of misses over remaining choices for selector $i$ is at least

```math
\begin{aligned}
M-2k(t-1)-(2w+4)|B_i|
&\ge \delta sk/2-O(tk/\theta)-o(sk)\\[0pt]
&\ge \delta sk/4 . \qquad (8)
\end{aligned}
```

Here the excluded gates cost at most $2k(t-1)$, $2w+4=2k+O(1)$ and $`W_J=O(s)`$. Choose $`\tau`$ sufficiently small for this bound as well. Inequality (8) uses one common set of indices across the alternatives for $g$, without supposing a common extra index.

There are at most $s$ alternatives. Conditional expected misses for each selector are at least $`\delta k/4`$. By summing expectations, some **single** injection gives at least $`\delta tk/4`$ misses across its selected gates. Fix this tuple $z$, and put $`D=[m]\setminus U(z)`$. This is one set of outputs of $R$ to erase for the whole remaining family.

## 5. Reopen words simultaneously

We must ensure that the fields of $J$ outside $`\mathcal E`$ actually stay within the slot allowance of Section 3. For each selected gate keep the argument with the larger number of misses, keeping at least $`\delta tk/8`$ positions overall. Retain each of those positions independently with probability $`p=\lambda/10`$. Consider any field of $J$ outside $`\mathcal E`$. The number of its slots touched by the sample is a sum of independent indicators weighted by multiplicities at most three. Its mean is at most $`pw\le\lambda k/5`$ and its variance is at most $3w$. The probability of exceeding $`\lambda k`$ is $`O_\lambda(1/k)`$.

Delete every sampled position touching any field over budget. The expected total deleted is at most $w$ times the expected number of over-budget fields, hence $`O_{\lambda,K}(s)=o(tk)`$ for fixed $`\tau`$. So some outcome retains $`\Omega(tk)`$ positions with **every** field within budget. This gives $`\Omega(s)`$ gates with at least a fixed positive fraction of $k$ positions each, since there are $t$ gates and at most $k$ positions per gate. Keep such words, freezing the remaining positions.

Reopen these bits independently. All chosen gates are distinct, and the other argument of each stays fixed. Program the table and demands using the XOR correction. For promised cases include the roles. These are the only changes. On every required instance the fields outside $`\mathcal E`$ still name indices in $Q$ and those in $`\mathcal E`$ have all their possible legal indices in $U(z)$. Hence the opposite map avoids $D$. Every reopened position has at most two occurrences left in retained records, even if it originally had three in $R$. Only target names are involved, and (5) excluded any record with a control literal.

This is exactly the forbidden family in the [two-record test](records.md#two-record-test) for all-valid red sink preservation or the [promised test](six.md#the-promised-version-of-the-two-record-test) under uniqueness. The contradiction proves (3).

## 6. Convert the count to bits and label width

Adding (3) in both directions and using (2) gives $`W_S+W_P\ge(1-\delta-o(1))s`$. Count two disjoint sets of printed positions.

* Copies of source argument positions use at least $(6-o(1))sk$ **name slots**, by the distinct-record result.
* Each weak field has at least $`w-2\theta k`$ other slots, independently of how it uses constants and copies of truth positions.

Consequently

```math
\frac{N}{sk}\ge 6+(1-2\theta)(1-\delta)-o(1).
```

For each $`\delta`$ the estimate holds at arbitrarily small fixed $`\theta`$. Letting the tolerances tend to zero gives a lower limit of at least seven. Since $`L/(sk)\to 2`$ and $N/(sk)=4m/s+o(1)$ on this subsequence, (1) follows. A subsequence with bounded $m/s$ also has bounded $N/L$, so the same argument handles either lower limit. In fact the weak fields alone require at least $(1-o(1))sk$ slots unavailable for copies of source names. At most $12(s-3)$ slots anywhere can be copies of source truth positions under the cap. Thus at linear length at least $(1-o(1))sk$ target name slots must be **constants**.

## Scope and decision

The earlier [uniform construction](../bit-three-copies/three.md) at `023f23f66f04a04a6d6143758b0dc901b6c93072` prints three copies of every argument bit and one of each truth bit, with a larger constant in $N=O(L)$. Subject to review of the respective arguments, the least possible worst multiplicity at linear length is three, yet three times the source length is unattainable at that multiplicity. In (1) even the six-edge test fixes the number of labels, path length, isolated count and unique answer count. Answer colour changes.

The obstruction is to the **input transformation**. It bounds the physical observations bought by a fixed literal layout across both lists. The witness may choose vertices depending arbitrarily on the input. Evaluating the same printed name many times does not create new printed slots. No conclusion follows here about the cost of an arbitrary separator reading an explicit circuit description, a general reduction that computes new bits, or the complexity of finding an endpoint.

A next decision is whether the constant $7/2$ can be approached at this multiplicity. Inequality (8) charges one weak name for up to a whole record of source positions. At equality it would need to serve almost two full argument names together. The immediate test is whether such a record can supply both necessary observations on arbitrary truth tables while its single output also admits the reverse checks. This argument does not settle that test.

## Author checks and provenance

[Count.lean](Count.lean) proves the finite inequality used in (8). Take a list of the surviving positions on gates still eligible after conditioning. Each position gives distinct indices $f(x),g(x)$ and has a gate. A seen set per gate has at most one index outside a common list. If each index occurs on at most $b$ positions, the length of the list of positions is bounded by $b$ times the length of the common list plus the miss count. This allows an arbitrary relationship between the chosen gate and its additional index. The application takes $b=2w+4$. With Lean 4.19.0 from `lean/` run `lean ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-leading-length/Count.lean`. The reported axioms of `Leading.Count.cost` and `budget` are `propext`, `Classical.choice` and `Quot.sound`.

Run `python3 -B selector_check.py` here. The [test](selector_check.py) enumerates 992 injections of two selectors into 32 abstract choices with 64 target coordinates, shared names, opposite signs and repeated control slots. For each selector it fixes the other choice and constructs the common set explicitly, with largest size 12. It checks (7) and the finite count in (8) across all choices, with a total of 19,545 misses. An adverse variant lets the extra index be $2g+c$ for a varying control $c$. This can cover both $2g$ and $2g+1$ over the whole family even though each individual input sees only one of them.

See the [certificate checks](records.md#checks), [bias experiment](bias.md#stress-test) and [path verification](six.md#verification) for the other local tests. The estimates, order of restrictions, asymptotic counts and applications of the earlier signed rectangle arguments are handwritten. There has been no independent review of this proof here.

Before comparisons I recorded prior authorship of the [ordered projection](../bit-map-cost/transfer.md) at `ac81f0bd320c741d73f37078f42ad467de25d822`, the [single-copy obstruction](../bit-single-copy/lower.md) at `6070259f2c0cbedb3c290b356ac634733b23a7e6`, the [two-copy test](../bit-two-copies/two.md) at `5ec85498ff1129683dca7d371d44de50a50c6653`, the promise result and the three-copy construction cited above. I predicted a positive gap and proposed testing whether two reads could be packed into one output while keeping the reverse checks. The coefficient in (1) came from the later selector count. The [all-valid filter bound](../bit-two-copies/filter.md) and the [role variant](../bit-promised-copies/roles.md) are internal mathematical inputs to the respective proofs. Their spectral and counting arguments are subject to review too.

### Comparison

[Bollig and Wegener, TR95-042, Definition 4 and Theorem 1](https://eccc.weizmann.ac.il/report/1995/042/download/#page=5) study projection multiplicity for decision diagrams. [Liao, Sotiraki and Zampetakis, v1, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=11) study constant-locality exact search. [Lee, 16 December 2026, Theorem 4.1(1b)](https://zenodo.org/records/25293698/files/Main.pdf#page=10) gives an endpoint correspondence with a quadratic width guarantee at locality two. These comparisons do not require a fixed literal layout with three occurrences and account for its leading printed length in this format. The spectral tools in the earlier rectangle estimates are related to [Sherstov, equation (2.2) and Proposition 2.2](https://arxiv.org/pdf/0906.4291#page=8). No external search completeness theorem is a premise.

On 29 December 2026 UTC I searched the program, historical and semantic indexes, the offline academic graph and primary sources under bounded multiplicity, projections, local endpoint maps and rectangle bounds. The history index was marked stale. The S2AG computer science snapshot dates to 10 November 2026, arXiv updates through 25 December 2026 and Crossref-to-arXiv to July 2026. The local citation check showed no neighbours for the Bollig and Wegener [conference](https://doi.org/10.1007/3-540-60922-9_40) and [journal](https://doi.org/10.1006/inco.1998.2710) identifiers. The Sherstov preprint and [journal](https://doi.org/10.1137/080733644) identifiers showed 14 and 11 incoming matches, possibly overlapping, and none outgoing. The December items lacked resolved citation neighbourhoods. External access was intermittent. I used the cached primary text for Lee and the ECCC version for Bollig and Wegener. Missing versions and citations remain coverage gaps. Priority is open.
