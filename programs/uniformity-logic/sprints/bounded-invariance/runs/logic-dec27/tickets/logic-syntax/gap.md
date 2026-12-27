# A single logarithm on every input forces a constant gap

**Separate candidate for review under `syntax`.** This result concerns a
promise about the automaton itself. The [checked logarithmic problem](windows.md)
does not have that promise. The following proof uses arbitrary inputs,
including ones that will be rejected. Its conclusion does not apply when
only eligible witnesses are subject to a cap.

Fix an automaton $A$ in the deterministic [binary two-head model](rows.md#model-and-compiler).
Let $`q\ge 1`$ be the number of states. Let $`G(\ell)`$ be the largest absolute
head separation reached at any time on any word of length $`\ell`$, counting
both endmarkers and halting positions. If

```math
G(\ell)\le \log_2(\ell+2)+O(1),
```

then the machine is finitely synchronized, meaning that $G$ is bounded by
one constant. This suffices for a decision procedure for **global**
invariance of the flagged paths under that promise. The bound need not be
supplied. This is a promise algorithm, with no test of whether the promise
holds on arbitrary descriptions.

## First visits to large distances

Suppose instead that the attainable distances are unbounded. They change
by at most one per step. Write $`N_d`$ for the least number of instructions,
over all input words, needed to reach distance $d$. We prove

```math
N_d=O_A\!\left(2^d d^{-1/(8q)}\right). \qquad (1)
```

Fix a shortest execution through its first visit to $d$. Index the
predecessor configurations by $`0\le t\lt N_d`$. No head can already be at
the right marker. Once one gets there the distance can only decrease or
stay constant. If the very last move arrives at that marker replace it by
a bit. The instruction used the symbols **before** the move. We can thus
take a word consisting only of the bits through the furthest reached
position, of length at most $`N_d`$. It has length at least $d$.

A relative configuration retains the state, the identity of the leading
head (or a tie), and the entire closed interval of symbols between the
heads, including a left marker if present. It forgets absolute positions.
No relative configuration occurs twice on this shortest execution. Indeed,
at the earlier occurrence append the suffix strictly beyond the leader
from the later occurrence. The prefix through the earlier leader already
determines the execution so far. The recorded interval and fresh suffix
give identical future reads with translated positions. This would reach
$d$ earlier. This operation is allowed because neither the description
nor acceptance imposes any condition on a word used to reach a gap.

The same argument bounds the time of the **last tie** by a constant
depending only on $A$. For each reachable relative tie type with a bit or
the left marker, fix a shortest prefix reaching it. A longer prefix to that
tie could be replaced and the remaining suffix replayed. If replacement
already hit $d$ it would give an even earlier visit. There are only finitely
many tie types. Thereafter the orientation is fixed. Also, at most $2qd$
predecessors have a head still at zero, since for each orientation and gap
the absolute positions are then fixed and a state cannot repeat there.
We can exclude these exceptional starting times from the argument below.

## A short gain in the model with two independent inputs

Fix an orientation. While both symbols are bits, temporarily give the
trailer and leader separate infinite binary streams. Use a finite directed
graph whose states are the control and the two current bits, hence at most
$`S=4q`$ states. An instruction retains each stationary symbol, and freely
chooses the new bit for each moving head. Give the edge weight equal to
the leader's advance minus the trailer's advance. An instruction entering
a halt state may be used, with no subsequent edge from it.

For a positive deficit $`r\le K`$, call a state productive for $r$ if some
path starting there has total weight at least $r$. It can then reach gain
$r$ in at most

```math
B=S(S+K+1)
```

instructions. If no positive cycle is reachable, deleting cycles suffices.
Otherwise reach a positive simple cycle by a simple path, losing at most
$S$ units, and take at most $S+K$ circuits of length at most $S$.
Stop at the first required gain, possible because upward increments are
at most one. Choose a fixed such path for each productive pair.

The separate streams are a relaxation. We will only **realize** paths
shorter than the current separation, so that the trailer cannot reach the
leader's initial position. In that range the only old data constraining
new reads are the intervening bits for the trailer. The leader can be given
any required fresh bits by substituting a suffix. Stalls preserve the bit
under the stationary head.

## Counting high windows without assuming independence of a run

Take $`K=\lfloor(\log_2 d)/(2S)\rfloor`$, $`m=\lfloor d/4\rfloor`$ and
$d$ large enough that $`K\ge 1`$ and $`m+B\lt d-K`$. Call a predecessor
**high** if its gap is in $`[d-K,d-1]`$. By the relative configuration
count there are at most $`O(q2^{d-K})`$ low predecessors. For gap $j$ there
are at most two orientations, $q$ states and $`2^{j+1}+2^j`$ contents,
counting a possible left marker.

Consider a high starting time after the last tie, with both heads on bits
and more than $m+B$ instructions left. Fix the gap $g$, orientation, state
and current bits here. The remaining part of this relative configuration
is a binary word $W$ of length $g-1$ **strictly** between the heads.
Count the possible $W$ for starts at which at least $m/2$ of the next $m$
predecessors, including this one, are high.

For each $`p=0,\ldots,m-1`$ use only the first $p$ bits of $W$ to make the
following test. In the separate-stream graph, is there a path of at most
$m$ instructions with these properties?

1. The trailer has moved exactly $p$ times, reading those $p$ bits in
   order as its new symbols. The initial bits are fixed. The leader's new
   bits are unrestricted.
2. Starting with separation $g$, all intermediate separations stay positive
   and below $d$. The endpoint has separation $d-r$ for some
   $`1\le r\le K`$, and its graph state is productive for $r$.

Mark $p$ if the answer is yes. Use a fixed order to select **one** such
path and productive pair from this prefix alone. Follow it by the short
gain path above. Write down the trailer bits newly required by that
continuation and fill with zeros on the right to length $B$. This is a
**forbidden block** for positions $`p+1,\ldots,p+B`$ of $W$. If it matched,
the entire selected path could be realized on the original prefix through
the leader with a suitable new suffix. The trailer takes at most $m+B$
steps and cannot reach that leader position. The new word would reach
$d$ in fewer instructions than $`N_d`$. The selected path need not be the
one taken on the original input.

Each actual high visit in the indicated span gives a mark at its number
$p$ of trailer advances. Its remaining path to $d$ certifies productivity
in the separate-stream graph because the orientation never changes again.
For any one $p$ there are at most $qK$ such visits. The trailer position is
fixed and the $K$ possible gaps determine the leader position. A repeated
state at the same positions would repeat a configuration. Thus at least
$m/(2qK)$ distinct offsets are marked, even with long pauses.

Some residue class of offsets modulo $B$ contains at least
$`R=\lfloor m/(2qKB)\rfloor`$ marks. For a fixed class, expose the initial
bits before its first offset and then expose consecutive disjoint
$B$-bit blocks at those offsets. At each marked offset at most $`2^B-1`$
of the $`2^B`$ choices are allowed. The mark and the forbidden block depend
only on what was already exposed. For a uniform $W$, the fraction surviving
with at least $R$ marks in this class is at most $`(1-2^{-B})^R`$.
To see this, branch at the first block. An unmarked node keeps the same
remaining quota and a marked node decreases it by one, with at most
$`2^B-1`$ children. Induct on the number of remaining blocks, counting
unconstrained final bits freely. [Avoid.lean](Avoid.lean) proves the
integer count for arbitrary prefix-dependent markings.

Taking the union over the $B$ classes, the possible fraction is at most

```math
B(1-2^{-B})^R\le B\exp(-R2^{-B})
\le B\exp\!\left(-\Omega_q\!\left(\frac{\sqrt d}{(\log d)^2}\right)\right).
```

Here $`B\le S(S+1)+(\log_2 d)/2`$ and $`R=\Omega_q(d/(\log d)^2)`$.
This fraction is smaller than any inverse power of $d$ for large $d$.
It counts a set of windows by size. There is **no** assumption that the
bits seen on a shortest run are independent, or that the actual leader
choices use only the exposed prefix.

## Summation and global inspection

Relative configurations are distinct. Summing the last bound over gaps
and endpoint data gives $`o_q(2^d d^{-1/(2S)})`$ high starts of the kind
just counted. For the other high starts with a full span but fewer than
$m/2$ high visits, charge more than $m/2$ low occurrences in each span.
A low occurrence belongs to at most $m$ spans. These starts therefore
number at most twice the low count. The exceptional prefix through the
last tie, starts on the left marker and the last $m+B$ steps together cost
$`O_A(d+B)`$. Including the low starts themselves and using
$`2^{-K}\le 2d^{-1/(2S)}`$ proves (1).

A word of length $`\ell\le N_d`$ so obtained has
$`\log_2(\ell+2)\le d-(\log_2 d)/(8q)+O_A(1)`$, contradicting the
all-input unit-logarithm bound for large $d$. The proof even precludes
unbounded gaps under an additive $`o(\log\log(\ell+2))`$ allowance.

To use the promise, test successive constant distances $`d=1,2,\ldots`$
for reachability in the finite relative graph truncated at $d$. Start with
both heads on the left marker, choose each fresh bit freely, or choose
EOF and retain it forever at the leading position. Consecutive intervals
agree on their overlap. Realizability follows by extending the tape at
each fresh position and completing any unfinished suffix at the end of
the path. Thus the first missing $d$ certifies an absolute bound $d-1$.
Under the promise the search terminates. Reachability of an accepting state
in that graph now decides nonemptiness, equivalently failure of global
order-invariance for the flagged paths. This method finds a finite bound
for a promised description without computing the constant in (1).

## Scope and checks

This is a hand argument except for the adaptive count. In [Avoid.lean](Avoid.lean)
a tree node represents the current prefix, the branching parameter is
$`k=2^B`$, and `LagBlocks.avoiding` bounds the number of surviving paths
of length $n$ with at least $r$ marked choices, multiplied by $`k^r`$, by
$`k^n(k-1)^r`$. Run `lake env lean` from `lean/` on this file. Lean 4.19.0
with `import Std` reports `propext` and `Quot.sound`. It does not formalize
productivity, the replay argument or the asymptotic bound.

[Ibarra and Tran](https://doi.org/10.1016/j.tcs.2012.04.006), TCS 449
(2012), section 7, already distinguish checking a given constant from
deciding finite synchronization without a promise. Their [author text](https://www.researchgate.net/publication/267077351_On_synchronized_multi-tape_and_multi-head_automata)
states the two results as Theorems 16 and 14. For the older sublogarithmic
space comparison see [Geffert and Popély, introduction](https://www.numdam.org/item/ITA_2000__34_5_357_0.pdf#page=2)
(2000). A one-way work-space bound allowing constant-factor changes of
encoding does not supply (1) for the distance between two heads reading
the same binary word. No priority claim or extension to the checked model
is made.
