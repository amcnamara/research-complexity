# Which outside words must be rejected?

Assume $`Y\subsetneq\{0,1\}^N`$ is nonempty. Write $`M=|Y|`$, $`h=\log_2 M`$ and $`s=1+h+\log_2 N`$. The order of choices matters. The following constructions preserve the [positive closure theorem](proof.md), its $O(s)$ advice bound, $O(Ns)$ running time and one final bit. They need no time-dependent local transition rule.

## A specified negative example

For **each** $`z\notin Y`$, prepare for $`Y\cup\{z\}`$ and also store the full-word residue of $z$. After the last batch perform a fixed sweep comparing the computed residue with this target. Reject equality. This accepts $Y$ and rejects $z$. The larger catalogue increases $h$ by at most one. The same argument works for any fixed number of prescribed outsiders using a constant number of tracks. Rejecting some outsider chosen by the preparation requires only $`N,Y`$, by choosing the first missing word, for example.

In fact one can supply **both answers** on the augmented catalogue and require all assemblies from those histories to return the correct supplied histories there. The proof is unchanged, since the guard applies before the comparison and deterministic replay supplies the final bit. No closure on words outside the augmented catalogue is needed. If the prescribed outsider is part of the challenge, the shared preparation can depend on it. A single preparation chosen before *every possible* challenge would have to give exact membership.

## A quantitative partial test

For $`M\le 2^{N-1}`$ one fixed preparation depending only on $`N,Y`$ can reject a fraction

```math
\Omega\big(\min(1,s/M)\big)
```

of the **whole cube**, with no false rejections. Let $b$ be the width in the prepared proof. Choose

```math
d=\lceil\log_2(2M)\rceil,\qquad
q=2^{\lfloor\log_2\min(b,2^d)\rfloor},\qquad
k=d-\log_2 q .
```

Then $`d\le\min(N,b)`$. At depth $d$ of the prefix tree at most $M$ of the $`2^d`$ prefixes are live. Group them by their first $k$ bits into groups of $q$. Some group has at most $`q/2`$ live extensions. Store this parent prefix and a length-$q$ bit mask for its live extensions. Reject just the absent extensions of that parent. This excludes a mass at least $`q/(2\cdot 2^d)`$, giving the bound since $`2M\le 2^d\lt4M`$ and $`b=\Theta(s)`$.

The first batch has all $d$ digits. After its measurements, compare the parent and store a mismatch flag. The next $`\log_2 q`$ digits index the mask. To avoid any random access, move the digits one at a time by full sweeps into a low-digit-first counter, using marked source and destination positions. Test every mask position in order, comparing its sequential index with that counter. An index flag, a binary counter increment, a full equality test and fetching the marked mask bit take $O(b)$ per position. Mark the two digit intervals and mask extent in the preparation, allowing an empty parent. There are $`q\le b`$ positions. Keep a single decision bit through all remaining batches and answer only at the end. All branches take the same number of steps for this preparation. The extra cost is $`O(b^2)=O(Nb)`$. All flags fit on constantly many tracks and the verdict can be combined with the preceding specified-word comparison.

## Why one setup cannot do much better on every catalogue

Fix any deterministic machine. With at most $a$ bits in consecutive cells it has fewer than $`2^{a+1}`$ possible preparations at this length. Even without a time bound, let a preparation's set of accepting words have density $`1-\delta`$ in the cube. A uniform random $M$-subset is contained in it with probability at most

```math
(1-\delta)^M\le e^{-\delta M},
```

by sampling without replacement. By a union bound some $Y$ forces **every** preparation accepting it to miss at most a fraction $`\min(1,(a+2)\ln(2)/M)`$ of the cube. Indeed if the second quantity is less than one, the probability of even one covering preparation with larger missed fraction is at most $`2^{a+1}2^{-(a+2)}`$. Nontermination is included among the misses, so this also bounds actual rejections. Positive closure only restricts the choices further.

For $`a=O(s)`$ this matches the preceding order for worst-case catalogues up to constants in the budget. With at most half the cube positive, changing the denominator to the number of outsiders affects the fraction by at most a factor of two. No assertion of optimal density in the dense case is needed.

## Every outside word after the setup is fixed

If every negative must be rejected, the accepting set determines $Y$. Universal correctness for all $M$-subsets would require

```math
a+1\ge\log_2\binom{2^N}{M}\ge M(N-h).
```

This already fails for arbitrary singleton catalogues with logarithmic advice. It does not settle recognition for any particular short-description family. A positive-path test sees only the observed successful continuations. A prefix **outside** that set can have the same residue as one inside. Even perfect separation on all live prefixes supplies neither a test that a prefix remains live nor the table of terminal decisions. One rejecting history, and even the quantitative test above, leave that missing implication intact.
