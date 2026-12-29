# What changes if the available graph wires change?

## Why even an explicit list does not settle failure here

The [positive exception argument](https://github.com/amcnamara/research-complexity/blob/4128eea6056f6998d40494e911a0a90b56beac7b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-calibration/invariance.md#reprinting-a-forced-function) needs a short enough **replacement print**. Its verifier only has to check the listed exceptions individually. It does not have to prove that the list includes every invalid name. To prove completeness one can choose the exact set of disagreements with the forced bit, which is contained in the invalid set.

In [our construction](gap.md) we go further. A polynomial-time procedure knows the entire invalid set, and the tests use it. Every missed prediction has a **singleton** fibre. The right singleton can be named before the matrix is evaluated. To use extensionality, though, the singleton function has to be in the class of same-length prints. In the negative case it is not. This is why guessing the exceptional set separately and simulating the tests on an oversized predicate could certify the wrong answer.

With $p$ slots and a true condition, the exceptional word alone costs $n$ bits to list, but testing its equality from scratch by a binary tree on raw bits requires $`n-1`$ gates. Each bit is essential and the cone bound applies. The compact predicate can instead use its $p$ new gates on the actual graph signals. In the false case the [additional verifier gate](gap.md#upper-bounds) needs only one more slot, yet no choice of the original $p$ slots suffices. The number of exceptional words and their ease of discovery are therefore insufficient resource measures.

## A one-line change in the graph implementation

Compare two ways to supply the predecessor's low bit, also in the other call of the verifier.

```math
(u_0\lor u_1)\land\neg D\space
\quad=\quad\space
(u_0\land\neg D)\lor(u_1\land\neg D).
```

The right implementation exposes both masked side selectors. Start from $`u_i\land\neg D`$ and spend $p$ gates excluding the chosen column for each index, even for an arbitrary row. Only a zero or a singleton guard survives the mask on that side. The chosen columns already exclude every guard. Thus **both** indicators now fit, regardless of the matrices. Use the two-input truth table for AND with a negated second input. Distributing costs exactly one extra gate per low-bit computation. Two identity buffers on a preserved successor coordinate in the original layout equalize the two prefix counts when including verification. The graph functions, invalid set, predicate capacity and full lengths agree.

This provides an adverse test for any proof claiming robustness to **graph recompilation**. In the main theorem every reimplementation of the predicate at a fixed graph print is permitted. Across these two different graph prints, applying the same active tests to both would destroy the menu assumption. The full bounded-exception extension uses the common correct fallback on the alternate graph print. It does not assume that agreement of the **graph functions** forces identical test replies. The [finite audit](printed.py) checks the two versions.

## Charging a separate predicate

If the encoding instead gives a stand-alone gate budget with **no** references to graph gates, the above singleton threshold for $p$ new gates does not apply. In that convention the singleton already needs exactly $`n-1`$ binary gates for $`n\ge2`$, including any input polarities in the truth tables. Both of the above graph layouts then lead to the same cost.

Here is a positive result for that convention that also tolerates some sharing. Let $M$ be total query length. Assume polynomial-time typing, polynomially many invalid names (at most $`d(M)\ge1`$), a fixed clock for extensional tests and the ability to print either constant within the same length. For each eligible graph of raw width $n$, assume the **entire** cone of a candidate predicate, including any used graph ancestors, has at most

```math
n+c\lceil\log_2(M+2)\rceil
```

binary gates for a fixed $c$. The following proof works even if only one such equivalent print per failed function is assured. There is then a tally $`\mathrm{NP}`$ proof of failure anywhere at the length, marking an actual failed request. This requires neither a fitting list representation nor enumeration of the invalid names. The graph-count promise must hold on the typed domain. If arbitrary graph membership itself requires certifying that promise, this assertion is conditional on the membership check too.

Suppose a prediction $b$ misses. Its preimage on the raw cube is a set $U$ of at most $d(M)$ words. If empty, extensionality allows the constant $`1-b`$ as a witness. Check its canonical syntax and the actual prediction on that print. Otherwise trim the cone. Let $g$ be its binary gate count, $r$ the number of distinct raw bits referenced, and $h$ the number of distinct constant sources. Any one word in $U$ brings with it all $`2^{n-r}`$ choices for the unseen bits. Hence $`n-r\le\lfloor\log_2 d(M)\rfloor`$.

Counting edges with multiplicities, the excess of the sum of the use counts over one use per nonroot node is

```math
2g-(g+r+h-1)=g+1-r-h\le 1+c\lceil\log_2(M+2)\rceil+\lfloor\log_2 d(M)\rfloor .
```

In particular only logarithmically many nodes can be used more than once, including repeated uses by one gate. The zero-gate case has a single root and fits the same calculation.

A verifier may reject a purported nonempty case exceeding that bound **before** using the following count. Condition on the values of all multiply used nodes. Replace their outgoing uses by the corresponding constants, retaining each original node as a root constrained to give its conditioned value. The output root must give $b$. The remaining forest consists of disjoint trees with independent raw leaves. In particular a multiply used raw bit itself becomes one constrained leaf, counted once. For each tree store the two numbers of assignments giving each value. At a raw leaf they are both one. At a constant they are its two bit indicators. At a binary gate multiply child counts for each possible input pair and add by output value. Multiply the required root counts, sum over the polynomially many conditionings and restore the unseen-bit factor. Every assignment contributes exactly once because all conditioned values must equal the actual node values in topological order. All counts have polynomial bit length.

Finally guess a list of at most $d(M)$ distinct words, verify that each is invalid and gives $b$, and require its length to equal the computed count. The list is in the **proof**, outside the predicate. Equality with the count makes it exhaustive for the predicted fibre. Soundness does not depend on how the list was found. No advice or unbounded computation per length is needed for verification. This argument covers arbitrary reuse within the stated whole-cone bound. Counting just the gates after a shared prefix would invalidate its excess estimate.

## The separate-list question at larger budgets

For a stand-alone model with larger budgets the exact representation subproblem is worth distinguishing. Suppose the reader uses only predicate evaluations. Guess a graph, a bit $b$ and a list $U$ of at most $d(M)$ invalid words. Simulate the reader on the mathematical predicate $`[w\in U]`$ if $b=1$, or its complement if $b=0$. To infer a failure one must additionally justify that this function has a fitting print. A uniform polynomial-size proof of that representability fact would suffice. For syntax-reading extensional tests it suffices to certify **one actual** fitting representation on which to run the program. Extensionality alone does not specify a program's behaviour on an out-of-budget input.

Conversely a sparse representability instance can itself be the issue. Take an explicit list $U$ of $n$-bit words with $`|U|+2\lt 2^n`$. Enlarge it by zero and, if necessary, one more name to get an odd set $Z$. Order the remaining odd number of words. Join zero to the first, pair off the rest by consecutive directed edges and put loops on the remaining names of $Z$. Use self proposals on missing sides. As in [the earlier ranked graph](https://github.com/amcnamara/research-complexity/blob/58993f26b86f6bc2466f4e1cef4517f77de63f77/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-orientations/orientation.md#an-ordinary-graph-with-many-actual-answers), subtract smaller deleted words for ranking and invert by binary search. These are polynomial-time printable ordinary circuits. The invalid set is exactly $Z$ and the first remaining word $e$ is valid.

At a chosen capacity let the first test return $C(e)$ and the second do the same except when $C(e)=0$ and the restriction to $Z$ is the indicator of $U$. Then let it return one. The second test misses somewhere exactly when the indicator of $U$ has a fitting circuit. The empty list can be handled separately if constant anchors are required. Here the graph and list are public parameters, or can be generated by a fixed uniform sequence at the supported lengths. This comparison gives no unrestricted classification for *disjoint* stand-alone lists beyond the whole-cone bound. The second-level realization proved here is for the allowed **joint** physical list.
