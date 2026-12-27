# A maximization proof for exceptional prefixes

This checks the finite extraction step of the [prefix report](https://github.com/amcnamara/research-complexity/blob/79f99408b301807cfc9377cbc7cce6b34a8452cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-180342-prefixes.md) by a different count. The report tracks when each integer threshold is first reached. Here one maximization pays for all copies, including when the same prefix is available in different copies. The graph realization is a separate obligation.

## Input to the argument

Ignore constant predicates, which need zero gates. A nonconstant single-column-per-bit span predicate $f$ satisfies $f(0)=0$ and $f(1)=1$ on the two constant vectors. Take $r=B+1$ independent copies and one padding string of length

```math
m=Tg+(B+1)n,\qquad T=2^k-1,\qquad g=h-l
```

for the requested integer interval $`[l,h]\subseteq[0,n]`$ with $`g\le d-1`$. Assume a positive projection of this entire cube into the promise computing the OR of the copies, with equal observations at equal **combined** weight. Padding is irrelevant to the answer. Only a fixed choice of tests and hidden locations is used. A prefix is an actual binary word of length less than $k$, including its length. The exceptions form one set of at most $B$ such words.

As a binary integer, the transcript of NOT **inputs** is nondecreasing on comparable projected words. At its first different bit all earlier NOT outputs agree, and the producer uses monotone gates after those outputs are fixed. This remains true when that bit uses an earlier NOT directly. Later bits may fall.

Each exceptional prefix defines the integer value of the first leaf in its right subtree in lexicographic order. Write $E(a)$ for the number of such thresholds at most $a$. Count even unreachable prefixes if desired. The function is nondecreasing and bounded by $B$. Two different transcripts for equal observations have different $E$ values. Indeed the first difference is at a common prefix which must be exempt, and the corresponding threshold lies above the smaller integer and at most the larger.

## Pay for a change in two ways

A state has $i$ earlier copies fixed to saved false words, the rest zero, and the first $u$ padding bits set. Write $A(j)$ for its transcript after setting $j$ **additional** padding bits, clamped at the end. For $`i\le B`$ let $D(x)$ instead insert the word $x$ in the next copy at unchanged padding. This gives $`A(0)\le D(x)`$. If $`u+n\le m`$, then $`A(|x|)`$ and $D(x)$ are transcripts for equal observations. Form

```math
W=\sum_{j=0}^{g-1} A(l+j),\qquad
e=E(A(0)),\qquad
Q=W+ne\le gT+nB .
```

A sum with zero terms is zero. Take a state of **maximum** $Q$ subject to $`i\le e`$ and $`u\le Q`$. The all-zero start qualifies. A maximum exists by the integer bound. In particular one active copy and at least $n$ padding positions remain. The anchor is pointwise nondecreasing under both padding advances and saving a false copy.

* If $`A(h)\gt A(l)`$, increasing $u$ by one increases $W$ by $`A(h)-A(l)\ge1`$ and cannot reduce $e$. This preserves both restrictions and beats the maximum. Thus $A$ is constant at some $a$ on the interval.
* If a true $x$ in the interval has $`D(x)\lt a`$, then $`e\le E(D(x))\lt E(a)`$. Advancing by $`|x|`$ makes the new $A(0)$ equal to $a$.
* If a false $x$ there has $`D(x)\gt a`$, then $`e\le E(a)\lt E(D(x))`$. Save that word and increase $i$ by one. Its transcript $D(x)$ becomes the new $A(0)$.

In each of the last two cases $e$ increases by at least one and $W$ cannot fall. Thus $Q$ increases by at least $n$, enough to pay for the offset, and $`i\le e`$ persists. In particular the last copy can never be lost. This contradicts maximality. Every true word now has transcript at least $a$ and every false one at most $a$. If $B=0$, equality of observations already forces **all** these transcripts to be $a$, including on a single weight.

## Pay for the actual gates

Use the fixed comparison of [packing.md](https://github.com/amcnamara/research-complexity/blob/79f99408b301807cfc9377cbc7cce6b34a8452cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/packing.md#a-fixed-comparison-costs-one-binary-gate-per-not) written for **input** bits. Cut every NOT output to the complement of the corresponding bit of $a$. Retain every binary gate once, including the wires producing the cut inputs. Starting with the cut final output, visit the cut inputs backwards. At position $j$ take the OR of the current result with the cut input if $`a_j=0`$, and the AND if $`a_j=1`$. Up to the first true mismatch the circuit's cut inputs are the actual ones. Matching bits pass the suffix. The first mismatch discards its suffix and forces one for a larger transcript, zero for a smaller one. On equality the cut final value is correct because the other copies are false. This proves the bound of $`s-k+k=s`$ gates, with no cost for choosing a restriction nonuniformly. If $B=0$, drop all guards for $`s-k`$. If $k=0$, the word is empty and no guard is ever used.

## What Lean checks

[Window.lean](Window.lean) proves `ObservationCheck.Model.extract`. Take `S` to include padding offsets and the ordered list of saved negatives, permitting a final inactive state. Take `X` to be the words in the band. The field `a` is the relative anchor, `mark` is $E$, and `code` is $D$, arbitrary when inactive. In `push` shift the offset, in `save` append a negative. Clamping keeps the anchor shift identity valid for all later indices. The bound on the original offset in those fields leaves $n$ spare positions. The `slice` field is exactly the equal-observation implication proved above. The formal statement derives the usable state, offset, common anchor, both inequalities and equality at zero exceptions. The circuit interpretation, graph, projection and guard implementation are hand arguments.

With Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and Lean 4.19.0 run from the repository root

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-observations
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Window.lean")
```

The axiom report for `extract` lists only `propext`, `Classical.choice` and `Quot.sound`.
