# Removing the NOT by deletion

**Constructive class.** At a false input above the switch, look at the minimal positive witnesses for the lower branch inside that input. If their number is bounded by a constant, one can eliminate the NOT at polynomial cost. The bound is local. The collection over all false inputs may be exponentially large. There is a stronger test using the coordinates common to the witnesses.

## Starting point

Take a size-$`s`$ circuit on $n$ bits with one NOT, whose input is $`G(x)`$. Set its output first to zero everywhere and then to one everywhere. Call the two answers $A$ and $B$. By positivity downstream of that gate, $`A\le B`$. Copy only the downstream gates and use both frozen wires at every use of that signal. The [one-use calculation](../neg-sign/proof.md) at `afe0a2195debf4deb4561b6d858189b0908a9134` gives, at total size at most $`2s+1`$,

```math
F=A\lor(B\land\neg G).
```

All three subcircuits are positive. Assume throughout that $F$ is increasing on **all** inputs. Identify a word with its set of ones. At $`G=0`$, $`F=B`$, and at $`G=1`$, $`F=A`$. Where $`A=0,B=1`$, the two increasing functions $G$ and $F$ are opposite, so both are constant along any path of comparable points staying in that region.

For the upper approximation we may even replace $B$ by any positive circuit agreeing with $F$ below the switch. Use the original $A$, which is a lower bound on $F$ everywhere. The expression still computes $F$, and the construction below does not need $`A\le B`$ for such replacements.

## A recursion on positive circuits

Let $`G^*(z)=\neg G(\neg z)`$. Swap AND and OR and exchange constants once in $G$ to obtain its positive dual at the same cost. Define

```math
E_0(x)=B(x),\qquad
E_{d+1}(x)=B(x)\land G^*\big((E_d(x\setminus\{i\}))_{i=1}^n\big),
\qquad U_d=A\lor E_d. \qquad (7)
```

All tests here are positive, and $`E_{d+1}\le E_d`$ by induction. A low true input passes at every depth. Indeed for every absent coordinate the recursive call is on the same input, so its result is one by induction. The vector being fed to $`G^*`$ therefore dominates the complement of $x$. This proves $`U_d\ge F`$.

At a false $y$, every subset $w$ with $`B(w)=1`$ has $`G(w)=1`$. Otherwise $`F(w)=1`$ would force $`F(y)=1`$. A **witness** means an inclusion-minimal true word of $B$. Suppose at most $d$ witnesses lie inside $y$. Then $`E_d(y)=0`$. For zero witnesses this is immediate. Otherwise choose one witness $w$. Deleting any coordinate of $w$ removes that witness and leaves a false input with at most $`d-1`$ witnesses. In (7) the complement of the recursive answer vector thus contains $w$, so $G$ accepts that complement. This kills the outer test. [Eliminate.lean](Eliminate.lean) verifies this argument for any covering list of witnesses.

It suffices to bound the witness count on false inputs with $`G=1`$. A low false input already fails $B$. It is enough even to check the maximal false inputs, by positivity. The circuit for a supplied $d$ never has to enumerate or recognize the witnesses.

For the actual charge, use a state for a deletion set $S$. It evaluates $`B(x\setminus S)`$ and, away from the last depth, one copy of $`G^*`$ on child answers. Repeated coordinates can return to the same subset with a smaller remaining depth, so one safe count for $`d\le n`$ is

```math
O\left((s+1)(d+1)\sum_{j=0}^d\binom n j\right). \qquad (8)
```

Here $s$ can denote the total supplied size after rewriting. Alternatively a tree of all deletion orders costs $`O((s+1)(n+1)^d)`$, including the copy of $A$. Even with no bound on local witnesses $`d=n`$ works. At each step choose a witness contained in the remaining set, so each deletion strictly decreases its size. If the empty word is a witness on a false input then $G$ is constant one and one round suffices. We take $`n\ge1`$. For zero inputs the answer is a constant.

Apply the same construction to $`F^*(x)=\neg F(\neg x)`$ with branches $`B^*,A^*`$ and switch $`G^*`$, then dualize the answer back. This gives a lower approximation controlled by the number of maximal false words of $A$ containing each low true input.

## Exact test for the depth

On a false word $y$, the following game gives the least sufficient depth of (7).

* Stop at cost zero whenever $`B(y)=0`$.
* Choose any $`P\subseteq y`$ with $`G(P)=1`$. Pay one. An opponent chooses any $`i\in P`$ and deletes it. An empty choice of $P$ wins immediately after paying one.

Minimum worst-case cost equals the least $d$ with $`E_d(y)=0`$. Induct on the available time. A winning choice forces rejection of every indicated child, so kills the dual test. Conversely, if the dual test kills the state, use the set of coordinates whose children reject. When the previous round did not yet reject $y$, no absent coordinate belongs to that set. If it already rejected, use its shorter winning strategy. The local list argument is one strategy. It need not be optimal.

In particular, at $`B(y)=1`$, one round works exactly when $G$ accepts the intersection of **all** witnesses inside $y$. A coordinate is in that intersection precisely when its deletion kills $B$. Thus the condition can hold even with exponentially many local witnesses.

**Example.** Take odd $`t\ge3`$, odd $`l\ge3`$ and $t$ groups, each consisting of arms of lengths $l$ and $2l$. Include $`l-1`$ more bits. In each group demand one full arm, and on the extra bits demand at least half ones. Their conjunction is $B$. Set $A$ to $B$ AND the event that some group has a one on both arms. Let $G$ be majority on **all** bits, with threshold $`(3t+1)l/2`$. Where $`B=1,A=0`$, each group is exactly one full arm and one empty arm. If at most $`(t-1)/2`$ long arms are full, even all the extra bits leave weight below the threshold. Otherwise the full arms alone reach it. Comparable words in this region use identical arms, hence $F$ is increasing. At a high false word with $`B=1`$, the selected arms lie in every witness. One round suffices. With all extra bits set, the number of witnesses there is $`\binom{l-1}{(l-1)/2}`$.

**Sharpness of the list bound.** For positive $d$ take $`2d`$ bits, with $`d-1`$ core bits, $d$ petals and one additional bit $z$. Let $G$ test weight at least $d$, $B$ be $z$ OR the conjunction of a full core with a nonempty petal set, and $`A=z\land G`$. The target is just $z$. At the false word with every bit but $z$ present, the $d$ witnesses are the core plus one petal each. The player can select any such witness. Conversely every legal selection contains some remaining petal, and the opponent may delete just that petal. The depth is exactly $d$ for this supplied decomposition. Rewriting the target directly removes the difficulty.

## What survives after rewriting

For the [near-square examples](price.md) at length $`n=4m`$ and cap $`s=O(K)`$, $`M(F)\ge K^{2-o(1)}`$ and $`n=K^{o(1)}`$. The following elementary argument fixes difficult inputs **before** the rewrite.

For any nonconstant increasing $F$ on $`n\ge1`$ bits there is a nonempty set $Y$ of its maximal false words such that every positive size-$`u`$ circuit $`U\ge F`$ satisfies

```math
\Pr_{y\in Y}[U(y)=0]\le\frac{(n+1)(u+1)}{M(F)}
\qquad (M(F)\gt0). \qquad (9)
```

Start with all maximal false words. If (9) fails, take a violating circuit and remove the words it rejects. When $r$ of the remaining $j$ words are removed, its cost plus one is strictly below $`M(F)r/((n+1)j)`$. If this process exhausts the set, AND the chosen circuits. They still accept every true word and reject every maximal false word, hence compute $F$. But $`\sum r/j\le\sum_{i=1}^{2^n}1/i\le1+n\ln2\le n+1`$, contradicting minimality. This is the greedy covering argument with one extra gate per circuit. Dually there is a set $X$ of minimal true words on which every positive $`L\le F`$ accepts at most the same fraction. Both sets have at least $`M(F)/(n(n+1))`$ elements by using the one-clause or one-term test for an individual word.

Fix $`0\lt\delta\lt1`$. Consider **any** one-NOT rewrite of size $`K^{1+o(1)}`$ of the near-square example, including a different positive switch. Use

```math
d=\left\lfloor(1-\delta)\frac{\log K}{\log(n+1)}\right\rfloor.
```

The tree bound gives $`U_d`$ of size at most $`K^{2-\delta+o(1)}`$. By (9), except on a fraction $`K^{-\delta+o(1)}`$ of the **same** set $Y$, the deletion game needs more than $d$ steps. In particular $`G=1`$ and more than $d$ distinct witnesses of $B$ are contained in each such word. The dual conclusion holds on $X$. The exceptional set can vary with the rewrite. The estimate is uniform for a common size cap. By (5), $d$ tends to infinity. Thus rearranging the positive gates, sharing the two branches or even choosing a new switch cannot generally make the local depth bounded at comparable cost.

See [weight tests and repeated labels](weights.md) for a different conversion using the internal gates of $B$, and [the mask lower bound](masks.md) for an obstruction to combining restricted branch values.
