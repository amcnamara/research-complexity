# Allowing guesses of transition times and wires

A potential shortcut around [ordered probes](routes.md) is to predict the trajectory of an ordinary site and stop propagating masks there. On the original family, the visible level and just one bit of clock membership determine that trajectory on the intact path. Here is a variant that keeps the colour cheap while closing this shortcut for sparse routing. It also supports a [separate test of shared setup](reuse.md).

## Hide the lower levels

Use the [same clocks and physical blocks](clocks.md#what-is-hidden) with $`k\ge128`$. Write

```math
a=k/8,\qquad V_0=\{k/2,\ldots,3k/4\}\times J,\qquad
N_0=ab,\qquad G=(2a+1)b .
```

Here $`V_0`$ refers to active sites. Its first level and each adjacent pair above it give $2a+1$ levels. The $`N_0`$ tested starts are the active even levels above its first level in those columns.

Initially assign all low odd blocks by the even Hamming weight convention, all low even blocks by halves. Keep the **union** of the $G$ active labels in these low blocks public. Assign them bijectively to $`V_0`$ in **any order**, even across different levels. Leave all low dormant labels at their original levels. The higher blocks retain the original rules. The only exchanged names permitted are still the original logical active and dormant pair on any one eligible odd link, regardless of where their labels now lie. The low relabelling is conjugation by a coordinate permutation fixing position one. All these sites have two copy outputs, and the binary tables elsewhere are symmetric. Relabelling changes no public tables. The proof of unique endpoints, the use cap, the printed length and the legal source remain unchanged.

For the distribution, permute the $G$ labels uniformly and independently of the higher choices. Use the intact versus upper-quarter exchange law at the end of [the scale comparison](routes.md#scales-and-applicability). Thus all low sites move on both branches, including after trimming $k/8$ from each end. Every tested output is capable of changing the colour on an intact input by a permitted low exchange. The low exchanges themselves are outside this distribution. We use them separately in [the reuse test](reuse.md).

## A hybrid stopping rule

Take $`R=2\lfloor\sqrt{\ell}/2\rfloor`$, $`1\le w\le R`$ and the order requirement of [the relaxed model](routes.md#a-relaxed-requirement-on-a-probe-sequence). Use $`V_0,N_0,a`$ in place of $V,n,d$. The individual low level sets are now hidden. Allow the following at the same time, in addition to leaving the rectangle.

* Up to $`N_0/(512wR)`$ completely free exceptional sites, even with hindsight.
* At **every** label in the rectangle a list of at most $`\lfloor\sqrt a\rfloor`$ guessed transition times, specified by the transcript. Stop if **any** guess is right.
* For each of $S,P$ at every such label a list of at most $`\lfloor\sqrt b\rfloor`$ guesses of the destination, also specified by the transcript. Stop if **any** guess is right.

The method gets all the true guesses for free and incurs no penalty for incorrect guesses. The list bounds are totals per label at a leaf. In particular a prediction can be approximate. Given any binary string estimating the trajectory at times from zero through $3k/4$, list all step functions on those times within Hamming distance $`\lfloor\sqrt a/4\rfloor`$ of the string. The Hamming distance between two step functions is their change-time difference in absolute value. The list has at most $`2\lfloor\sqrt a/4\rfloor+1\le\lfloor\sqrt a\rfloor`$ possible change times. A sufficiently accurate string therefore supplies a stop.

Even under this rule, covering half of the tested starts with probability bounded away from zero costs

```math
\Omega\!\left(\frac{m}{w}\log_2\ell\right)
```

adaptive binary observations, with the same permission to use arbitrary binary predicates of the description. The result is superlinear at bounded $w$. It allows sharing, hints on every label, arbitrary choices of successful hints within the lists, and independent coins.

## Count the correct guesses before selecting walks

Fix coins and one of at most $`2^t`$ transcripts at depth $t$. Put $`s=\lceil N_0/(512wR)\rceil`$. Choose $s$ distinct physical labels in the public low set.

For time guesses, **do not expose the low level sets**. At each chosen label at most $`b\sqrt a`$ logical sites are acceptable. In a sequential exposure of the $s$ sites there are always at least $ab$ choices left. Thus the probability of success on all $s$ chosen labels is at most $`a^{-s/2}`$. The same holds if we condition on the upper edit decision and upper layout, since these were chosen independently of the low permutation.

For destination guesses, count only true destinations inside $`V_0`$. Now expose the low partition into levels. Conditional on **any** such partition, the remaining permutations within the levels are independent uniform. Fix a direction. For each of at most $`(\sqrt b)^s`$ choices of one destination from each list, the directional exposure in [the exact wire count](routes.md#paying-for-exact-names-only-once) bounds the probability by $`(e/b)^s`$. This argument starts with a fixed list from a fixed possible transcript. It makes no uniformity claim conditional on the outcome of the probes.

The union bound on having $s$ successes of at least one of the three kinds is

```math
2^t\binom Gs\left(a^{-s/2}+2(e/\sqrt b)^s\right).
\qquad (1)
```

Since $`G/s\le1536wR`$, $`wR\le\ell`$ and $`\log_2a=\ell/3+O(1)`$, this is at most $`3\cdot2^{t-s\ell/8}`$ for all sufficiently large $k$. It tends to zero when $`t\le N_0\log_2R/(1024w)`$.

In the remaining case the free sites, all correct time hints and all correct wire hints with destinations in the rectangle account for at most $`4N_0/(512wR)`$ sites. A correct destination outside can only matter at the discarded boundary. Conditional on the level sets alone, apply [the packing and list bound](routes.md#packing-many-walks) with this many free sites, even chosen with hindsight. We bound the event of **some** successful such selection. We do not condition the permutations on having few correct hints. This gives another vanishing probability. Adding (1) and averaging over coins proves the bound.

## What the actual endpoint costs

On the entire variant, a single whole observation still gives the colour with success $2/3$. Set the low labels and the public levels below them to their known clock indicators. In an intact low rectangle every active low $S$ output is one. A low exchange forces exactly one of them to zero, detected deterministically. For upper odd links use the original [simultaneous mask and sum test](clocks.md#a-single-observation-can-test-the-colour). Their $P$ observations look upward to known even levels and their $S$ tests read only the corresponding high odd blocks. They use no hidden low level information. These two tests fit into the same query. Zero whole observations fail by identical public data. The colour therefore costs exactly one whole observation and $`\Theta(m)`$ map bits. Its printed complexity is $`\Theta(m\ell)`$ by the upper-quarter edit law, which still has $`\Theta(m)`$ possible records and $`\Theta(\ell)`$ flips per record. The same lower bounds hold for full recovery.

On the subfamily with only intact or high exchanges, full recovery still takes exactly two whole observations at success $2/3$ and $`\Theta(m)`$ map bits. The first observation reveals the upper active sets and the second detects the exact high cut. All low active labels are one at the sink. The one-observation lower bound uses [the uniform pair law](clocks.md#why-a-single-observation-loses-the-full-name) on the $k/16$ highest odd links with uniformly mixed high odd blocks. Its upper bound on success is $`2b/(2(2b-1))+16/k\lt2/3`$. As before, that law differs from the digit law.

For a low exchange the colour test does **not** identify the set of low labels preceding the cut. For full recovery allowing low exchanges, retain the general [submaximal map-bit upper bound](../bit-surviving-uses/decision.md) and the $`O(\ell)`$ whole upper bound. The [shared setup test](reuse.md) concerns a different order of access. The hybrid lower bound concerns a sufficient intermediate computation and does not impose it on arbitrary endpoint trees.
