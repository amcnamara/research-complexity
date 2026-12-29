# Shifted equality with a supplied witness

GEOMETRY · 29 December 2026 UTC · Candidate for [alternative](../../../../../../OBLIGATIONS.md)

A short witness can select a successful test after seeing every data bit. Counting a separate copy of the circuit per witness loses too much. We bound the information needed to select a test of high sensitivity and count paths only in the original wiring.

## The comparison

Let $`\pi_s(i)=(i+s)\bmod n`$ on positions $0$ through $n-1$. A single Boolean topology takes two data words $X,Y$ of $n$ bits and controls. For a fixed shift $s$ and a witness $w$, the controls are **arbitrary functions** of $s,w$ alone. The number of outputs is a fixed constant $b$. Every data port is wired to a fixed literal. No control-dependent rewiring is free. Signed wires, constants and unrestricted sharing are allowed. Depth $`d\ge2`$ counts AND and OR along the longest path. Each has unrestricted fan-in. Charging NOT gates too only restricts this model. Count all predecessor ports with multiplicity and the output ports in $W$. Free control computations may feed paid ports. There is no uniformity hypothesis.

For every $s,z$ select a witness $`w=w(s,z)`$. For **that same witness** the output vector at

```math
A=(z,\pi_s z),\qquad (\pi_s z)_i=z_{\pi_s(i)}
```

must differ from its value after any one flip in the first word. This follows if some witness accepts on each equality and **no** witness accepts on one mismatch, even when the interpretation of the outputs depends on the shift and the witness. We require nothing on multiple mismatches. The choice of witness is uncharged, may vary arbitrarily with $z$, and need not be unique. Define

```math
h=H(w\mid s)
```

in bits for an independent uniform shift and word. Any choice among at most $`2^a`$ options has $`h\le a`$. Only the image of the finite set of matched inputs matters.

**Bound.** At each fixed $d$, either $`h=\Omega_d(n/\log^{d-1}n)`$ or the same wire bound as for [the earlier comparison without witnesses](../bit-fixed-depth/cuts.md#a-single-comparison-without-requesting-the-vector) holds. More precisely there is $`c_d\gt0`$ such that, if $`h\le c_dn/\log^{d-1}n`$, for all sufficiently large $n$,

```math
W=\begin{cases}
\Omega(n^2), & d=2,\\[0pt]
\displaystyle\Omega_d\left(
 n^{1+1/(2d-4)} / (\log n)^{((d-1)^2-2)/(2d-4)}
\right),& d\ge3 .
\end{cases}
```

Constants may depend on $b$. In particular a polynomial number of candidate witnesses causes **no loss of exponent**, even in the logarithmic factor. This is the bound for testing one comparison. The [stronger vector estimate](../bit-fixed-depth/cuts.md#all-outputs) assumes simultaneous access to every read result and is not needed here.

## Selecting a sensitive predicate

Suppose each member $`f_j`$ of a finite family on the uniform $n$-cube has the following property at the same $p$. Independently leave each input free with probability $p$ and otherwise fix it to a fair bit. For $`D_j`$ the minimum decision-tree depth of the resulting restricted predicate assume

```math
\mathbb E[2^{D_j}]\le 3 .
```

Choose an index $`J=J(z)`$ arbitrarily after seeing the whole uniform word. Write $`s_z(f)`$ for the number of single-bit flips changing a predicate at $z$. Then

```math
p\,\mathbb E_z s_z(f_{J(z)})\le H(J)+\log_2 3 .\qquad (1)
```

To see this, generate the restriction by starting at $z$ and hiding the independent free positions. The index is held fixed during all flips. Each sensitive bit survives with probability $p$. Every surviving bit must be queried on the path at $z$ by any correct tree for the restricted selected predicate. Otherwise flipping it would follow the same path to the same leaf. Thus the left side is bounded by $`\mathbb E D_J`$. For a fixed index of probability $`q_j\gt0`$, Jensen's inequality gives

```math
2^{\mathbb E[D_j\mid J=j]}
\le \mathbb E[2^{D_j}\mid J=j]\le 3/q_j .
```

Take logarithms and average. This argument needs no independence between which predicate succeeds and its restricted depth. A deterministic selector suffices throughout. The same proof permits independent private coins for selection before the free positions are drawn.

**External input.** Use [Rossman, *Criticality and Decision Tree Size of AC0*, 21 June 2017, Theorem 6.1, pp. 6–7](https://www.math.toronto.edu/rossman/criticality-circuits.pdf#page=6). For a single-output depth $l$ circuit of size $S$ (AND and OR gates, input negations free), under the above random restriction one has $`\Pr[D\ge t]\le e^{-t}`$ for all positive integers $t$ at $`p=1/O(\log S)^{l-1}`$. A smaller $p$ works by further restriction. We use this author manuscript as an external result. Compare [Aaronson, Ingram and Kretschmer, full version, Theorem 42 and Lemma 43](https://arxiv.org/pdf/2111.10409#page=34) ([CCC 2022](https://doi.org/10.4230/LIPIcs.CCC.2022.20)) for the restriction bound and the route to sensitivity tails. Here the tail gives $`\mathbb E 2^D\le1+\sum_{t\ge1}2^{t-1}e^{-t}=1+1/(e-2)\lt3`$. The proof below uses (1) for a whole collection of recorded ports at once. A separate ordinary switching argument at the requested logarithmic budget appears below.

## Accounting for changes

Assume $`n\le W\le n^2`$. Every first-word coordinate must be used, and larger wire counts already suffice. Prune unused gates and replace constant gates by constants. Use an explicit unary AND for any output which is a raw terminal, at a constant additional cost. Internal signs can be pushed to the inputs by duplicating the positive and negative versions of each gate for the sensitivity theorem only. Mark all output gates, including those used internally. At levels $`2\le l\le d-1`$ also mark every gate of fan-in exceeding

```math
T_l=t L^l,\qquad L=C\log_2(2n),\qquad t\ge1.
```

Level means maximum depth from an input. Let $`k_l`$ be the number of marked gates at level $l$, with $`k_l\le b_l+W/T_l`$ at the internal levels and $`k_l=b_l`$ at the two extremes, where $`\sum_l b_l\le b`$ counts distinct output gates.

**One record per level.** Fix a shift. At each marked gate record the first port at the controlling value, one at OR and zero at AND, in a fixed order. Use a null symbol if none. For a given matched input and its witness let $`R_l`$ be the tuple of these indices at level $l$. In (1) take $`J=(w,R_l)`$. For fixed $w,r$ the predicate on a variable diagonal word $x$ asks whether the level's tuple at $`(x,\pi_s x)`$ with this witness is $r$.

This is a depth at most $l$ test. A specified first port requires its controlling value and non-controlling values at all earlier ports. Null requires all non-controlling. All requirements at this level form **one AND** of signed predecessors of levels at most $l-1$. Even an inconsistent record is harmless. The test uses a polynomial number of gates, with the witness and shift now constants. It is an analysis tool, absent from the circuit. A single sufficiently large absolute $C$ gives $`p^{-1}\le L^{l-1}`$ for $`l\ge2`$ by the stated theorem, using polynomial padding if needed. At level one use an absolute constant in place of $`L^0`$. Indeed a conjunction of literals is constant or is decided by the surviving literals if not killed. For $k$ distinct consistent literals, $`\mathbb E 2^D\le 1+((1-p)/2+2p)^k\le2`$ at $p=1/4$.

At $z$ the test for its selected tuple is true. Its sensitivity counts the **union** of the directions changing any recorded index at that level with the original witness. A paired flip sends $A$ to the adjacent matched input $`C'=(z^{(j)},\pi_s z^{(j)})`$, where the superscript flips bit $j$. Since the tuple has at most $`(W+1)^{k_l}`$ possible values, (1), averaged over shifts and summed over levels, bounds the expected number of directions changing any marked index by

```math
O\left(\sum_{l=1}^d L^{l-1}\left(h+2+k_l\log_2(W+1)\right)\right)
=O\left((h+2+bL)L^{d-1}+(d-2)W/t\right).\qquad (2)
```

The witness entropy appears once per level, even when many marked gates share its bits. Bounding one gate at a time under selection would pay for it repeatedly.

**A common predecessor.** For each remaining direction set $`i=\pi_s^{-1}(j)`$. Insert $B$ between $A$ and $C'$ by flipping only $`X_j`$, so the second step flips only $`Y_i`$. Keep the same witness throughout. There is a first marked gate in topological order changing from $A$ to $B$, since some output changes. Every earlier marked gate is constant on all three settings. Its index on the two matched inputs agrees and determines its value.

At the chosen gate there is a port with equal bits at $A,C'$ and the opposite bit at $B$. For a non-null index use that port since the middle gate value is non-controlling. For a null index take a controlling port in the middle since both ends have none. Its predecessor $v$ is unmarked. Trace a changed input backwards on each step separately starting at $v$, stopping at a raw literal or level-one gate. The two paths avoid all earlier marked gates. The argument uses just stability of the recorded indices. No acceptance or canonical choice of witness at $C'$ is assumed.

**Integrated cost of a path pair.** The lists of possible unmarked terminal paths below each such $v$ are fixed by the physical topology. They do not change with the shift, word or witness. If their terminals have $k,r$ distinct data variables respectively before matching, the first terminal must use $`X_j`$ and the second $`Y_i`$. Each choice of $j,i$ determines the shift uniquely, so there are at most $kr$ experiments summed over shifts, before averaging over $z$.

A changing bottom AND needs all its **data** literals true at some end of its step. An OR needs all false. Controls can prevent this event but cannot relax the data pattern. At any of the three settings each independent data bit supplies at most two variables, with predetermined flips. Hence the first event has probability at most $`2^{1-k/2}`$ and the second at most $`2^{1-r/2}`$ over unconditional uniform $z$, even with adaptive controls. The same bounds cover raw literals. A terminal without data never changes. Bound the joint probability by the geometric mean. Every fixed ordered path pair thus costs at most

```math
2kr\,2^{-(k+r)/4}\le16
```

in expectation over words, summed over shifts. This uses neither independence of the two events nor a union over witnesses.

**Counting pairs and balancing.** For each unmarked vertex $v$ below level $d$ let $`p_v`$ count all unmarked paths from it to the specified terminals, stopping upon reaching one. Count the ordered pairs once per starting vertex, even if it feeds many marked gates. Each raw terminal in use and each bottom gate contributes at most one to $`\sum_v p_v^2`$, giving $O(W)$ in total. At level $`2\le l\le d-1`$, an unmarked gate of arity $a$ has $`p_v\le a\prod_{r=2}^{l-1}T_r`$ by branching. Skipped levels do not increase this bound. Since $`a^2\le aT_l`$, that level contributes at most

```math
W T_l\left(\prod_{r=2}^{l-1}T_r\right)^2 .
```

For $`d\ge3`$ the largest factor occurs at $l=d-1$. Divide the integrated cost by $n$ shifts and combine with (2). All $n$ directions must be covered, so

```math
n\le O\left(
(h+2+bL)L^{d-1}+(d-2)W/t+
(dW/n)t^{2d-5}L^{(d-1)^2-2}
\right).\qquad (3)
```

Take $`t=(n/L^{(d-1)^2-2})^{1/(2d-4)}`$, eventually at least one. The last two terms are $O(dW/t)$. For sufficiently small $`c_d`$ the entropy and output allowance consumes at most half the budget, giving the claimed wire bound. At depth two the pair count is $O(W)$ outright and (3) is replaced by $`n\le O((h+2+bL)L+W/n)`$. Depth one is included by allowing depth two. In particular $`W=n\log^{O(1)}n`$ at fixed depth forces $`h=\Omega_d(n/\log^{d-1}n)`$.

## A second route at the logarithmic budget

For at most $`n^K`$ possible witnesses, with $K$ any fixed constant, one can derive the same wire bound **without the large-tail criticality theorem**. Use the ordinary Håstad switching lemma in its canonical tree form, for example [Thapen, *Notes on switching lemmas*, arXiv v1, 11 February 2022, Lemma 1](https://arxiv.org/pdf/2202.05651v1#page=2). For an ordered DNF of width $r$ the canonical decision tree has depth at least $q$ under a random restriction with probability at most $`(9pr)^q`$ for $`p\lt1/9`$. This is the standard switching lemma, with the locator specifying the tree and constants.

Fix a shift and a witness temporarily. Work on matched inputs. At the bottom, list the controlling literals of each gate in port order as single-literal terms. Under a restriction with free probability $1/18$, except with probability at most $`2^{-q}`$ per gate, the canonical tree has depth at most $q$. It gives the first controlling port or null as well as the value, because it tests terms in order and stops at the first true one. Take $`q=\lceil(K+10)\log_2(2n)\rceil`$.

At the next level, given previous success, represent the event that a child provides the required controlling value by the DNF of its appropriate tree leaves, width at most $q$. Include raw literals and constants as needed. Concatenate these DNFs in **port order**. The first satisfied term identifies the first controlling port of the parent even with repeated wires and negations. Restrict further with probability $`1/(18q)`$ of remaining free, independently on the remaining variables. By the same lemma the new failure probability per gate is at most $`2^{-q}`$. The ordered DNF and its trees are fixed before this new step. A first term already satisfied by the restriction ends the canonical procedure as soon as it is reached. Empty DNFs give the null record.

Continue through level $l$, retaining earlier trees by restriction. Equivalently generate all masks independently of $z$ and reveal fixed bits in stages. A union bound over gates and witnesses, for a fixed shift, gives total failure probability $`O(n^{-8})`$. This can use the *same* masks for all witnesses. Each fixed witness's failure bound is unconditional over the random restrictions, so there is no independence requirement between different witnesses. At level $l$ the net free probability is $`p_l=(1/18)(18q)^{1-l}`$.

For any marked gate at that level, at most $q$ surviving directions change its record on success, and at most $n$ on failure. Before thinning the record and the witness are selected from $z$ independently of the masks. Thus its expected number of changes is at most $`(q+O(n^{-7}))/p_l=O_{d,K}(\log^l n)`$. Summing over marked gates gives (2) with the entropy term omitted and constants depending on $K$. The path argument is unchanged. This controls the polynomial disjunction even though compiling that disjunction by copying would cost $`O(n^K W)`$ wires.

## Provenance and checks

I constructed the earlier [paired change argument](../bit-fixed-depth/cuts.md) at `24897175d8980cc7ca1ac318926b33648a3f3801`. The new prediction was that a successful witness could be held fixed across both changes, with exceptional sensitivity paid through restriction tails. Recording a full tuple and its information cost improves the direct per-gate estimate. The comparison with [Aaronson, Ingram and Kretschmer, v4, 24 April 2024, Lemma 43](https://arxiv.org/pdf/2111.10409v4#page=34) concerns the step from restriction to sensitivity. The conditional selection, cost of a whole tuple and wire accounting are deductions here. Independent review and priority remain open.

The program and history searches used shifted equality, sensitivity, nondeterminism and short witnesses. The local semantic history reported staleness. In the offline S2AG CS v2 snapshot of 10 November 2026, arXiv 316 through 25 December and July 2026 Crossref-to-arXiv snapshot, the Rossman note did not resolve by title. The Aaronson et al. arXiv and conference identifiers returned the same S2AG record with 21 citing and 56 referenced papers. The Thapen arXiv identifier gave two in each direction. The statements used above were checked in the specified primary versions. These searches do not exhaust the literature on wire bounds or limited nondeterminism.

[Adaptive.lean](Adaptive.lean) proves the retained-direction lemma for a whole record and a finite weighted selection inequality. For trees of depths $`D_j`$, code lengths $`k_j`$ satisfying Kraft's inequality and the given exponential moment bounds, the latter proves average retained count at most $`\mathbb E k_J+3`$ on an arbitrary list of samples. Taking ceiling information lengths gives at most $`H(J)+4`$, sufficient for (2). The hand proof (1) has a slightly better constant. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound` for `retained`, and `propext` and `Quot.sound` for `selected`. The [parent local gate lemmas](../bit-fixed-depth/Cut.lean) apply with the supplied controls held fixed. The criticality or switching input, distribution, record circuits, path sums and asymptotic conclusions remain outside these Lean checks.

[selection.py](selection.py) tests a fixed four-bit circuit on every shift and pair of words. The witness can be empty, the prefix through the first one (or all zeros), or the entire first word. The menus give unique successful witnesses on matches. Four cut choices produce $3072$ paired experiments, including $392$ with changing indices invisible in the marked values. In the full-word case all $1024$ experiments change a record. For $1208$ selected transcript predicates counted across the tests, the code enumerates subcubes and computes minimum tree depths exactly. It checks the moment premise at free probability $1/4$, the retained-direction inequality and the two selection estimates. This finite choice of probability makes no assertion about the constants at other widths.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-short-address
git diff --exit-code 24897175d8980cc7ca1ac318926b33648a3f3801 -- "$d/../bit-fixed-depth"
(cd lean && ~/.elan/bin/lean "../$d/Adaptive.lean")
python3 -B "$d/selection.py"
node graph/github_math.cjs "$d/entropy.md"
```
