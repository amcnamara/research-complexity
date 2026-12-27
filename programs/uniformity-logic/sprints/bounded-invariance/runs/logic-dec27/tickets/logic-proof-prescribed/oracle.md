# The obstruction to the full converse

Write $`(\ast)`$ for [the condition on final intervals](classes.md#one-sentence-suffices). The remaining implication is

```math
 (\ast)\ \Longrightarrow\ \mathrm E=\mathrm{NE}.
```

There are two separate restrictions. The graphs do not supply arbitrary bits by moving monotonically through one block. And even the equivalent ability to recover extremal words for all nondeterministic tests does not give arbitrary membership by a relativizing argument. Below, when relativizing the condition, allow the **same** oracle on both sides, with the usual query tape written at unit cost per symbol. No oracle predicate is added to two-variable syntax.

## Two unconditional limits on encoding

For any fixed sentence, beyond a constant initial segment there is [at most one rising step per binary length](tail.md#consequence-and-direct-upper-bound). Boundaries can add a falling step. Given $h$ input bits, any nondecreasing assignment of graph sizes in $`[1,2^{O(h)}]`$ at a fixed sentence can change answer only $`O(h+1)`$ times in lexicographic order. Even the last input bit needs $`2^h-1`$ changes. The same argument works with a fixed Boolean combination of constantly many such maps. It does not address arbitrary permutations, branching or a computation using the input itself.

More generally, fixed finitely many sentences and arbitrary adaptive queries with unary sizes at most $`2^{O(h+1)}`$ can be replaced by $`O((h+1)^2)`$ advice bits at input length $h$. Give the beginning of the interval, with an empty flag, for each length through the largest needed one for each sentence. Hardwire the finitely many early exceptions. Each lookup takes polynomial time in the binary length after reading the query. This is a nonuniform simulation, with no assertion that advice is efficiently generatable. In particular an $`\mathrm E`$-time procedure using this resource stays in $`\mathrm E`$ with quadratic advice. There is no corresponding bound here for arbitrarily varying descriptions.

## Two recursive oracles

1. There is an oracle $A$ for which every $`\mathrm{NE}^A`$ language has its first word at length $k$ or the absence flag computable deterministically with $A$ on $`1^k`$ in $`2^{O(k+1)}`$ time. Yet some $`\mathrm{NE}^A`$ language is outside $`\mathrm E^A`$ even with polynomial advice.
2. Conversely, fix any computable integer width $`1\le w(k)\le k+1`$ with $`w(k)=o(k)`$. There is an oracle $B$ for which **all** $w(k)$-bit outputs on $`1^k`$ computable in deterministic $`2^{O(k+1)}`$ space with $B$ can be produced in deterministic $`2^{O(k+1)}`$ time with $B$. Yet some $`\mathrm{NE}^B`$ language has no first-word algorithm in that time with $B$. In particular even the decision version of the [adaptive query condition](classes.md#adaptive-questions-with-the-whole-output-required) can hold while the full output version fails.

The second assertion uses a fresh oracle for a given width. In both cases space includes the query tape, and outputs can be stored on a work tape. For decisions take $w=1$. Adaptive queries to $`\mathrm{NP}^B`$ in the stated time fit the space bound by enumerating certificates with access to $B$. Also, putting a binary $h$-bit input behind the leading one of $k$ shows that the second oracle can give

```math
 \mathrm{DTIME}^B(2^{O(2^h)})=\mathrm{NTIME}^B(2^{O(2^h)})
```

by deterministic space simulation of the nondeterministic branches. This emphasizes the significance of the output length in the characterization. The ideas of padded oracle answers, enumerating their possible values and changing hidden witnesses are closely related to [Allender, Theorem 1](https://people.cs.rutgers.edu/~allender/papers/mst.upsep.pdf#page=9). See [the comparison](sources.md).

## A common encoding

Use raw strings

```math
 0\,1^k\,0\,x\,y,\qquad |x|=k,\quad |y|=2^k .
```

For any oracle $O$, let $`L^O`$ consist of those $x$ for which **some** such raw string is positive. This language belongs to $`\mathrm{NE}^O`$. The remaining meaningful strings start with one. They will supply a bounded number of summary bits per machine and unary length.

Enumerate deterministic oracle transducers with positive integer indices $e$ and positive space exponents $`d_e`$, including every machine with every exponent. At $`1^k`$ cap the number of cells of each tape, including query and result, at $`t_e(k)=2^{d_e(k+1)}`$. Use a conventional space model with a bounded input head, a result tape readable as work space and a query tape cleared on returning the bit. On overrun, repetition of a configuration without halting, or a nonbinary result, use zeros. Truncate any finite binary result to its first $w(k)$ bits and pad missing bits with zeros. This fallback is effective for each *finite* simulation with available query answers. In particular infinite loops within the cap can be detected by recording the finite configurations. No running-time guarantee on constructing the oracle is needed.

In the first construction take $`w(k)=k+1`$, in the second the stipulated width. For $`0\le j\lt w(k)`$ encode bit $j$ of the $w(k)$-bit output by

```math
 1\,1^e0\,1^k0\,1^j0
 \quad\text{padded with zeros to length}\quad
 \lambda(e,k)=2^{(d_e+2^e+2)(k+1)}.
```

Use zero for all other strings except the raw ones. Canonical padding fits and all address fields are unique. Each of these answers only queries strings of length at most $`t_e(k)\lt\lambda(e,k)`$. Given raw bits up to any cutoff, fill all other bits through the cutoff in increasing length order. Thus no summary depends on itself or on any later stage.

The output of a fixed correctly bounded machine can now be obtained with the final oracle in deterministic $`2^{O_e(k+1)}`$ time. Read the $k+1$ candidate addresses for $`j=0,\ldots,k`$, padding invalid bits with zero. For a machine required to output exactly $w(k)$ bits, the positions beyond its output can instead be detected by having a second fixed machine fill **all valid positions** with ones. The length detector prints $k+1$ ones in its own computation, so the simulator can count valid positions without computing $w(k)$. A machine with the required width is unchanged. This convention uses computability of $w$ only in constructing the oracle.

At width $k+1$ this entails the minimum-word guarantee. Given a fixed $`\mathrm{NE}^A`$ machine, enumerate all words of length $k$ in order and all branches of its exponential clock per word, recording at most exponential space, including the queries. Output the first successful value as $k+1$ bits, or $`2^k`$ if none. One of the indexed space bounds covers this computation. The [first-word equivalence](classes.md#one-sentence-suffices) between conditions 4 and 5 relativizes verbatim, by guessing a word no larger than the input and keeping oracle access. Hence $`(\ast)^A`$ holds.

For the counting argument, consider an observer whose clock on all inputs at a stage is at most $`p=2^{D(2n+1)}`$, for a fixed integer $`D\ge3`$. All summary addresses it can reach satisfy

```math
 2^e(k+1)\le D(2n+1).
```

There are at most $D(2n+1)$ possible pairs $(e,k)$ by summing the geometric series, even counting all earlier addresses. Write $`H(n)`$ for the number of accessible summary bits, counted by all their addresses of length at most $p$. Then $`H(n)=O_D(n^2)`$ at full width, and $`H(n)=o_D(n^2)`$ at the second width. For the latter, the maximum width through $`D(2n+1)`$ is $`o_D(n)`$ by splitting off the finitely many small indices. Both counts are computable by finite enumeration.

## Full width still leaves arbitrary membership unresolved

Use stages for all deterministic clocked oracle deciders with an advice tape, including all integer exponents $D$ above. Cap each run on $n$ bits at $p$. Clocked machines include every $`\mathrm E`$-time algorithm in the stated oracle model. In fact permit advice of length at most

```math
 b(n)=\max(0,2^n-n^4).
```

Every polynomial length eventually fits. For each stage choose $n$ large enough that $`b(n)=2^n-n^4`$, the new raw strings for length $n$ are beyond the old frozen prefix but of length at most $p$, and

```math
 H(n)+b(n)+1+n+D(2n+1)\lt 2^n .
```

The quadratic estimate ensures such a choice. Simulate the decider on **all** $`2^n`$ inputs for every possible common advice string through length $b(n)$ and every assignment to the fresh summary addresses up to $p$. Retain the frozen prefix and set all fresh raw bits to zero in these trials. The advice and the summary assignment are each shared across all inputs of one trial. Allowing even inconsistent assignments only enlarges the count.

- There are at most $`2^{H(n)+b(n)+1}`$ output vectors. This is strictly less than $`2^{2^n}`$. Choose a target vector of length $`2^n`$ different from every one.
- The number of raw queries in **all** trials together is at most $`2^{H(n)+b(n)+1+n}p\lt 2^{2^n}`$. For each $x$ of length $n$ some possible witness $y$ was never queried in any trial for any input. Select one such witness when the target bit is one.

Set exactly these fresh raw strings positive and all remaining fresh raw bits through $p$ zero. Compute the actual summary bits in order and freeze the oracle through $p$. Their assignment was included among the trials. With this assignment and any allowed advice, induction on steps gives the identical transcript, since none of the newly positive raw strings was queried. Thus every advice choice disagrees somewhere with $`L^A`$ at this stage. All future bits lie beyond the clock. One may repeat each pair of machine and exponent infinitely often to cover eventual time and advice bounds. Taking the first successful choices in finite searches makes the limit oracle recursive, as the frozen cutoffs increase unboundedly.

## Sublinear width leaves even the first word unresolved

Now diagonalize against deterministic first-word transducers without advice. Include each transducer with every clock exponent $D$ on the unary inputs $`1^k`$, $`n\le k\le 2n`$, using the common cap $p$. Choose $n$ large enough for all raw strings at these lengths to be fresh and of length at most $p$, with

```math
 H(n)\lt \sum_{k=n}^{2n} k,\qquad
 2^{H(n)}(n+1)p\lt 2^{2^n}.
```

These inequalities follow from the subquadratic estimate. For an effective search the second can be tested by integer exponents and a ceiling on the logarithm of $n+1$. Try all summary assignments with fresh raw bits zero, one trial on all $n+1$ unary inputs per assignment. There are fewer output tuples than choices of a tuple of one $k$-bit word $`x_k`$ for every $k$ in this interval. Pick a tuple absent from the trials. For every $`x_k`$ pick an unqueried witness among its $`2^{2^k}`$ raw strings, possible by the second inequality. Set just these fresh raw bits positive and finish the stage as before.

Each selected length now has a unique word in $`L^B`$. The actual summary assignment still induces a tried computation on every input. This defeats the transducer at some length and proves the second assertion. In particular the upward closure of $`L^B`$ within each length is an explicit $`\mathrm{NE}^B`$ final-interval language outside $`\mathrm E^B`$, since binary search would otherwise recover the first words.

## Scope of the barrier

The first oracle blocks the missing class implication under simultaneous relativization. It also supplies one oracle-aided algorithm for the **ordinary** prescribed-size graph problem via the stretched upper bound. That language's nondeterministic test may ignore the oracle. The second oracle concerns the class condition and its weakened decision versions. No construction here compiles an oracle machine into ordinary finite graph syntax. Neither oracle gives an unrelativized separation. A proof of the remaining implication must exploit more than the properties of machines that hold in the first oracle as well.

## Formal and finite checks

[Diagonal.lean](Diagonal.lean) proves the finite step for a list of adaptive binary query trees, one per trial with summary and advice fixed. Each tree runs the whole group of inputs and carries its output vector at each leaf. Only raw queries are needed in these trees, since the other replies are fixed during a trial. Its cost bound is the total number of inputs in a trial times the individual clock. The lemma finds a missing vector and unqueried choices for every raw address group, then proves that changing just a subset of these choices leaves all the outputs different from that vector. The string coding, enumeration, recursiveness and asymptotic inequalities are hand arguments. [clocks.py](clocks.py) checks sample budgets for full width and width one. It constructs no infinite oracle.
