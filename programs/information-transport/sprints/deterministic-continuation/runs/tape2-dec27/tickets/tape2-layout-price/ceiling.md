# A sharp limit for the use of catalogue size alone

**LAYOUT · candidate · [reuse](../../../../../../OBLIGATIONS.md).** There are two comparison languages bracketing MCSP. Each preserves every generated diagonal and admits a square of the original size, with logarithmic catalogue size $`(1+o(1))SL`$. The smaller language admits a fast blank-start rule. In the larger one, every fixed exact decider even with an arbitrary length-only starting tape must travel order $`\rho`$ on many wrong tags. Neither comparison decides this price on the genuine graph.

Use the [original parameters and packing margin](gates.md) and the [certificate budget](price.md). Thus $`V=2^m`$, $`K=2^{p-1}`$, $`Y=2^{U+16S}`$ and

```math
\rho=Y2^{-2r}=4YK^2/V^2,\qquad \log K,\log\rho=(1/2-o(1))U .
```

All statements concern large lengths. At smaller lengths one can use the exact original language. The conclusions concern the **entire square**, without requiring a particular ordering of its tags.

## A comparison inside the true language

Accept exactly $Fab$ where $F$ belongs to the [generated family](../tape2-layout/tags.md#model-and-sufficient-test) and the first $`t_0=2m-A`$ bits of $a,b$ agree. These words are genuine positives. The tag bank takes $A$ bits. Add the field seed of $`q^2\le S/256`$ bits in a second packed bank addressed by the computed field pair. Its leading cost $`q^2/v`$ and the field arithmetic fit within the $`4SJ/v`$ reserve from [packed routing](gates.md). The zero body alone gives $`2^A`$ words. All comparison positives fit the true catalogue budget. One tag per prefix suffices for a square and there are at least $K$ prefixes. In fact **every** true independent set projects injectively there.

A fixed machine from blank can check this language exactly on every input. Even copying and testing each possible basis and order by a scan for consistent seed values takes $`NS^{O(1)}`$ time. There are at most polynomially many models in $S$ and each test can use polynomial time in $N$ since the exponent is fixed. For the sharper bound on generated bodies, reuse the [early projection check](../tape2-layout/tags.md#early-check), marking the end of the prefix within the first tag. In the tag scan compare only the marked part. Return the conjunction of body membership and prefix equality at the true marker, preserving the literal tags at earlier phases. This gives $`O(N\sqrt S)`$ on both labels. On MCSP itself it would wrongly reject $`0^{N-2m}0^m1^m`$, computed by a single address threshold of cost $O(n)$.

## A comparison containing the true language

Keep **all** actual YES words. Add both orders on the zero body for at most $`Y/8`$ extra unordered tag pairs. Even if all additions are new, the catalogue still fits $Y$ by the [explicit cone count](price.md). Its projected graph is also covered by at most $Y$ occurrences. Thus the affine selection and bucket rule still supply a square of size at least $K$, with no edge of that graph on distinct chosen tags. Only the added pairs change the full-domain soundness requirement.

### Which rejection relations can be spoiled?

Consider any family of fewer than $`2^{\rho/128}`$ relations on ordered unequal tags, fixed independently of the extra pairs. Regard a relation as the pairs on which a test issues NO with the zero body, ignoring any other behavior. There is **one** choice of the additions that intersects every relation of size at least $`K(K-1)/2`$, counting either orientation.

To see this, set $`M=\binom V2`$ and let $a$ be the number of unordered pairs missed by one such large relation. Its unordered support has at least $`K(K-1)/4\ge K^2/8`$ elements. With

```math
Q=4V^2/K^2,\qquad s=\rho/128,\qquad Qs=Y/8 ,
```

we have $`(M-a)Q\ge M`$ and hence $`a(Q+1)\le MQ`$. The block lengths are integral powers of two here. Among lists of $Q$ independent uniform unordered pairs with replacement, the fraction avoiding this relation is at most half, since $`(1+1/Q)^Q\ge2`$. With $s$ blocks the fraction is at most $`2^{-s}`$. Summing over the family leaves a list hitting all the large relations. Repeated pairs cost nothing extra. [Cover.lean](Cover.lean) proves the integer inequality $`2^s a^{Qs}\le M^{Qs}`$ and the strict aggregate bound on missed lists.

Thus an arbitrary short rejection rule whose only graph information is a common description of fewer than $`\rho/128-1`$ bits cannot work for every comparison. Count all descriptions up to that length, including unsuccessful ones. Even if the rule chooses its own square, covering just half the unequal pairs of a square of size at least $K$ requires that many pairs in the relation. The argument permits more rejections elsewhere and unlimited fallback for unclassified pairs. Only the indicated rejections must be sound.

### Locality makes this a travel lower bound

Here is a simultaneous version with no bound on starting tape size. Enumerate fixed finite deterministic interpreters in the [one-head model](../../../../SPRINT.md). For the first $n$ interpreters, for each integral radius $`0\le R\le Y`$, form possible views consisting of the starting state and all $`2R+1`$ work symbols relative to the head. Include the views with at most $j$ nonblank symbols whenever their number

```math
H(R,j)=|Q_{\mathcal M}|\sum_{i=0}^j \binom{2R+1}i (|\Gamma_{\mathcal M}|-1)^i,\qquad 0\le j\le2R+1 ,
```

is at most $`2^{\lfloor s/2\rfloor}`$. Here $`Q_{\mathcal M},\Gamma_{\mathcal M}`$ denote the interpreter's states and alphabet. This counts positions and contents, and permits the initial head and state to depend on the language and length. For each view take its relation of **all** zero-body NO halts before the first exit from that interval. There is no clock. The relation is computable by stopping also at repeated configurations, since the interval and input cursor range are finite. The permanent marker has one cursor position. The same construction works for a determined common view immediately after advancing off the zero body and before any tag inspection if one also records the input cursor and whether the run has already halted. A polynomial factor in $N$ suffices for these options.

The number of choices of interpreter, radius, support cap and cursor has log size $`O(U+\log N)=o(s)`$. Thus the family fits strictly below $`2^s`$ for large lengths. Choose a hitting list as above, for example the first by finite search. This fixes a computable comparison language once and for all. Its definition need not know the eventual interpretations of advice. For each fixed interpreter, eventually **any** sound view in this family makes fewer than $`K(K-1)/2`$ unequal rejections inside the interval. Otherwise it rejects a pair just made positive.

Consequently for any exact decider of this comparison with arbitrary length-dependent preparation, on **more than half** the unequal ordered pairs of **every** qualifying square, the run on the zero body goes outside that radius whenever the view satisfies the bound. In particular take $`j=2R+1`$ and $`R=\lfloor c_{\mathcal M}\rho\rfloor`$ for a sufficiently small positive constant depending only on the machine. Even a completely filled interval then qualifies. More than half of those runs visit $`\Omega_{\mathcal M}(\rho)`$ distinct cells and make at least that order of moves. This is a single-run statement. The same charge after the zero body holds from the common cut for machines reaching it. No edit lower bound follows. Also, for a uniform upper radius $`R=O_{\mathcal M}(\rho)`$, the initial interval must contain $`\Omega_{\mathcal M}(\rho)`$ nonblanks if it serves all those rejections. For $`j=o(\rho)`$, the binomial sum has log size $`o(\rho)`$ by the bound $`\binom{l}{i}\le (el/i)^i`$ for $`i\ge1`$.

The [preloaded directory](price.md) matches the radius and time order on some such square. For exact fallback put the list of additions on a remote, delimited part of that same tape and decide the union of the true catalogue and these additions there. This extra storage can be huge. The $`O(\rho)`$ figure counts the accessible certificate, computation and travel on the square only. The construction and selection of the **artificial** language are outside that price. For true MCSP exhaustive fallback needs no remote list.

## What generation from a list costs

In a separate comparison let the only unknown input to the generator be an unsorted distinct list of forbidden unordered pairs. All other information is independent of that list. A deterministic procedure certifying even one particular nonedge in the unknown graph must have examined **every** list slot. Otherwise replace one unexamined slot by that nonedge. The list remains distinct, its length is unchanged and the entire observed transcript is identical. This also holds when part of the examination is deferred to the particular rejection, counting all probes up through it. It applies to an unknown list augmenting a fixed baseline if the certified pair is outside both and replacement is permitted. It gives no such lower bound on enumeration of structured circuit codes.

## Exactly what is missing for MCSP

The smaller comparison loses true edges, including simple edges between different prefixes. The larger keeps every restriction from packing, but can impose exclusions on **any** further pair by adding a positive word. There is no proof those extra words have small circuits. Real occurrences come from a single fixed decoding law on short gate descriptions. They can be generated uniformly, their two endings share one cone, and one cannot freely replace a slot while preserving that law. A fast genuine rejection could exploit these restrictions. Neither a graph size nor the mandatory prefix cliques capture them. The lower bound does not cover just a single selected cyclic successor per tag, which would require far fewer rejections.

## Checks

The Lean file prints `propext` and `Quot.sound` for `halving`, with `Classical.choice` also for `cover`. The relation counts, interpretation and machine argument are by hand. [ceiling.py](ceiling.py) checks 5,832 block inequalities, 6,605 orientations and size choices, and 5,040 single-slot list replacements. One finite example has 2,048 edges. It hits all 15 prescribed triangular relations while retaining 3,880 tags by a separate bucket rule. That sample illustrates the quantifiers. It supplies no asymptotic inference.
