# One separator against all fixed choices of print wires

A stronger interpretation of [the support bound](gates.md#counting-physical-gates-including-the-direct-output-wires) is possible. It addresses a difficulty with hardwiring separate replies. The labels seen at polynomial size can vary with the local name and there can be exponentially many of them.

## Exact statement

Assume polynomial-size common-colour separators on the full promise at all locality-two widths. Fix a polynomial bound on the size of a tuple and the description of a Boolean circuit on it, as functions of the source width. There exists **one** polynomial-size separator family, valid on the full promise, with the following property on [the product prints](prints.md).

Give a system of [scalar tests](transport.md#local-tests-with-a-shared-summary) these resources.

* An arbitrary common summary with $A$ values, all of $x$, a fixed set of $s$ underlying address bits and $h$ product membership questions per test.
* Any number of calls to this separator on canonical labelled copies of the source or tuples of the source. A label can be chosen adaptively, with no restriction to preset circuits. The label description may depend on the current name and on any of the preceding resources or replies. The printer may use the entire source internally. Only the colour comes back from a call.

All direct use of address bits in **specifying** labels counts in the fixed set, even for a wire copying such a bit into a label. We allow arbitrary computation on the specified information. The same set must work at the entire width, including every $x$. For each source, between one and $R$ names must accept and each must return a valid projection.

Let $\ell=\log_2 r=2t$ and $k=\lceil\log_{3/2}(8R)\rceil$. If $12Ak(1+h)\lt\ell$, then for all sufficiently large $r$,

```math
s\ge t\big(r-12Ak(1+h)\big).
\qquad (9)
```

For partner circuits take $h=2$ if only the final role tests use membership. Count additional membership access in $h$. If there are $g$ ordinary physical gates outside these calls and $a$ raw address bits copied directly into label specifications, then

```math
2g+2c+a\ge t(r-36Ak)
```

when $36Ak\lt\ell$. Indeed the direct mate outputs still have at most $2c$ direct print wires, and all other ordinary raw gate inputs together see at most $2g$ address bits. A call returns a bit and discloses no internal wires. This bound grants the cost of the designated calls for free. For ordinary implemented circuits, including arbitrary calls and intermediate wires, charge **all** their gates and use (6), which does not need the separator hypothesis or the restriction on $\ell$.

## Construction before seeing the tests

Use the first $\ell^2$ individual bits of $x$ as $\ell$ indices in $[r]$, using zero-based addresses and allowing repetitions. Call their set $J$. For large $r$ at least one further bit is available, so either forced colour is possible with any specified $J$. The graph and the parity bit are unchanged. This convention is used only by the separator.

For each slot outside $J$ fix the smallest free positive digit computed from that slot. For a hidden slot in $J$ consider **all three** positive digits. This gives at most $3^\ell$ words. Form the corresponding entire compiled strings $w_x(v)$ using the all-star template, even when the candidate does not work on the actual graph. Evaluate the label on each, repeating the same string in every position of the requested tuple.

For each assignment of nonstars on $J$, retain only words avoiding the forbidden positive digit in every hidden slot for that assignment. Compute the set of attained bits. Two such restrictions share a word, so all their bit sets have a common bit. Return zero when common, otherwise one. Each actual star in $J$ admits every positive digit. Refining these stars arbitrarily to nonstars proves that the returned value is attained on the actual graph. Repetition is valid for the tuple of independent copies. This computation is polynomial since even a double enumeration costs at most $9^\ell$ times the size of each individual computation.

Implement it on the [marked layout](gates.md#which-separator-calls-this-rules-out) with the full label description and tuple size in place of the stock index. Pad to one strictly increasing polynomial width per source width, with a fixed injective encoding and reserved positions for the inert marker. Verify the source family and the exact target by regeneration, including all padding. On every other input use the hypothesized separator. The cost includes all table fields, extracting and checking the tags, evaluation, regeneration, and selection of the reply. No label-dependent advice is needed. The chosen output at the marked input depends only on $x$, the outside slots, and the label, even though the verification sees the entire source. This construction works at once for all legal choices of the label within the stated bound. Widths too small for the index convention can use the original separator.

## Why a change of wiring cannot avoid the test

Fix any such test system **after** the separator. Let $U$ consist of slots with at least one unread bit in each address group. Choose $x$ so that $J$ contains $`\min(\ell,|U|)`$ of these slots. Fix the outside states to stars. Freeze all bits except one unread bit of each group in each of the chosen slots. Allow those bits to range freely. The visible address data are fixed and the reply function on every label is the same throughout this restriction. Even if a new label can be designed after each reply, an undisturbed transcript with a repeated summary therefore replays.

Apply (4) on the chosen slots. It gives

```math
\min(\ell,|U|)\le 12Ak(1+h)\lt\ell .
```

So at most $12Ak(1+h)$ slots belong to $U$, proving (9). Choosing the public indices after the wiring is legitimate because every print has to work. No common set of bad slots for all wirings was assumed.

## A fixed law also works

For $h=2$ and $A\log(R+1)=o(\sqrt{\ell})$, the success bound $o(1)$ on [the same distribution](distribution.md) continues to hold with these calls whenever

```math
2g+2c+a\le(1-\eta)rt
```

for a fixed $\eta\gt0$. Fix a deterministic design that succeeds at least once. Then $`|U|\ge \eta r`$. Under uniform $x$, the number of the $\ell$ independent draws hitting $U$ has mean at least $\eta\ell$ and variance at most $\ell/4$. With probability at least $1-1/(\eta^2\ell)-\binom{\ell}{2}/r$, at least $\eta\ell/2$ distinct draws hit $U$, by Chebyshev and the collision union bound.

Fix such an $x$ and the outside data. Apply the chain for (8) only to $U\cap J$, using $`u=|U\cap J|`$. The restriction fixes the reply function as above. The slot law remains independent, and changing just the unused bits within this set leaves every paid raw wire unchanged. The choices of $L,k$ in that proof can use $\ell$ in place of $r$ to give $Lk=o(\sqrt{\ell})$. Thus the success probability tends to zero uniformly on this event. The exceptional probability tends to zero as well. Averaging also works for mixtures of designs chosen independently of the input.

The same proof applies to any fixed bounded $h$, with disturbance term $8hLk/u$. There is no assertion about arbitrarily relabelled or modified **source graphs** outside the tagged class. Likewise direct uncharged splices of private bits into labels could answer arbitrary bit queries by labels constant in the witness. The ordinary gate bound, which has neither restriction, is linear on this family and is attained by [explicit redesign](gates.md#attaining-the-order-by-changing-pairs).
