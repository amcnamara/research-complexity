# Recovering a positive circuit above a library of restricted gates

Use the [source and notation](source.md). Fix any separator with $t$ distinct library signals and $b$ added gates of additional depth $d$. Choose an integer $`1\le a\le n`$. Define

```math
\delta(t,a)=t\left(2^{1-\sqrt n/2}+(2r+2)n^{-a}\right).
```

**Transfer.** If $`\delta(t,a)\lt1`$, replacing the $t$ signals by positive formulas on $x$ of unbounded fan-in depth at most 24 and size $`O(N^2+2^a(a+1))`$ each gives a circuit computing $H$ exactly. Size here includes input occurrences. In particular the replacement preserves a formula assembly, charging a fresh copy per occurrence, or a shared assembly, charging only once per signal. The depth bound on the new circuit is $`d+24`$. Even a heavily shared source pays no penalty for unfolding its hard subcircuits in this estimate.

The argument chooses one test interval for the entire wiring. Its address may depend on the circuit, including every pin and dual, and is then fixed for **all** $x$. This order of choices is essential.

## Choosing the interval

The following law is [the block experiment for the alternating guard](https://github.com/amcnamara/research-complexity/blob/e23916a23cecb8b0796afe7f01c464d26b33e0fb/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-readonce/balanced.md#sharp-obstruction-to-a-common-simulation), used here inside one source. In each bottom four-port block of $W$, independently retain in $Y$ one uniform member of each of the two OR pairs. Erase from $Y$ one uniform pair per block, independently, to get $X$. Thus all blocks pass on $Y$ and fail on $X$. Choose all $`s_i`$ independently and uniformly from the $`q=n^2`$ columns, independent of $`X,Y`$.

Let $`\rho`$ keep or pin each coordinate of $w$ independently of the draws, and put $`w_0=\rho(X)`$ and $`w_1=\rho(Y)`$. This means any fixed prescription, with no independence required among the pins. In particular $`w_0\le w_1`$. We have

```math
\Pr[W(w_0)=1,\ w_1\subseteq Y]\le 2^{-\sqrt n/2},\qquad
\Pr[W(w_1)=0,\ X\subseteq w_0]\le 2^{-\sqrt n/2}. \qquad (3)
```

Indeed the outer $`C_{k-1}`$ on block values requires at least $`2^{k-1}=\sqrt n/2`$ ones for success and as many zeros for failure. Each minimum doubles at a two-level step starting at one. Given $X$, a high $`w_0`$ must name a member of the erased pair in each of at least this many blocks. For $`w_0\subseteq Y`$ each must guess the missing member correctly. The events cost at most a half apiece by conditional independence. Given $Y$, a low $`w_1`$ leaves an entire pair empty in each of at least this many blocks. For $`X\subseteq w_1`$ every such chosen pair must be the erased one. This proves both bounds, using the order of the two queried words.

## What pinning a valid encoding can change

Call the original address string $`c\in\{0,1\}^r`$. Consider any fixed pinning of the encoded bits, including checks. For a dual gate here consider the **original** computation on complemented test inputs, with pins adjusted to their inner constants, before negating the result.

On inputs for which the resulting rails are valid, every represented bit with any pin has a fixed value. This is true even for a single rail pinned to zero, since the other must then be one. A completely untouched pair represents its original bit, or the complement in the dual calculation. Write $`c'`$ for the resulting valid address.

* In the ordinary calculation, either $`c'=c`$ or $`c'`$ belongs to a list of at most $2r$ fixed strings depending **only on the pinning**. To see this choose an index $i$ with $`c'_i\ne c_i`$. Its new value is fixed. For any address position $j$ without pins, the check for $`i,j`$ must have changed, so it too has a fixed value. XOR with $`c'_i`$ determines $`c'_j`$. This fixes all the bits for that choice of $i$ and its new value.
* In the complemented calculation there are at most two fixed possibilities for $`c'`$. Between any two unpinned address positions the new XOR equals the old XOR. Leaving their check untouched would complement it, contradicting validity. Hence these pairwise XOR values are fixed. If there is any unpinned position choose its value and recover all the others.

For any fixed candidate string, the probability that its column choices coincide with $`s_i`$ on at least $a$ rows is at most $`\binom na q^{-a}\le n^{-a}`$. This is **unconditional**. Validity or a changed bit could reveal information about the columns, so the argument takes a union over the fixed list before imposing these conditions.

Discard the events (3) and these column coincidences for each of the $t$ signals. The probability discarded is at most $`\delta(t,a)`$. In what follows fix any surviving encoding and interval.

## Replacing a signal

For every allowed signal $g$ construct a positive formula $`I_g`$ satisfying, for every $x$,

```math
g(l(x))\le I_g(x)\le g(h_+(x)). \qquad (4)
```

All input coordinates except the table are constant on each of the two test maps. A table entry is a constant or the corresponding $`x_i`$, independent of the endpoint. After taking the dual of an entire signal one may equivalently swap AND with OR throughout and flip the constants. Thus any shallow positive computation on either endpoint gives a positive formula. Most gates can simply be evaluated at the lower endpoint.

1. **Raw and guard gates.** Within the payload subtree use the [placement of the retained leaves](source.md#guard-and-data). All sibling inputs outside that subtree are fixed on a given map. Hence even the whole pinned guard and its dual reduce to one OR, one AND, a constant or a literal $`x_i`$. This also handles gates elsewhere in the tree.
2. **Access and error tests.** Address validity and the two masks are constant on each map. At a chosen endpoint each pinned lookup and any gate inside it uses only the bit of its own row. This holds even on invalid addresses. These gates, $`P,J,R_0`$, and the gates making modified inputs therefore give small formulas immediately.
3. **A gate inside either copy of $H$.** If the encoding is invalid, either $`U=1`$ or $`L=0`$ at each endpoint, even inside a dual computation. Formula (1) of [the construction](source.md#positive-implementation) forces a constant there. For a valid changed address, or any valid address in the complemented calculation, fewer than $a$ selected entries can depend on $x$. All others are constant since the new column misses the unique varying entry of the row, or a pin removed its variation. Hence the whole selected signal at the lower endpoint depends on fewer than $a$ bits. It is positive in those bits, including after outer negation in the dual case. Use a monotone DNF over its minimal ones of size at most $`O(2^a(a+1))`$.
4. **The remaining deep gates.** Here the address is valid and unchanged, in the ordinary calculation. For a gate on the $A$ side, if $`W(w_0)=0`$, the lower value is $`U(w_0)`$, so use that constant. Otherwise (3) was avoided, hence $`w_1\not\subseteq Y`$. The upper value is one and we may use one. For a gate on the $B$ side, if $`W(w_1)=1`$, the upper value is $`U(w_1)\lor L(w_1)`$, so use that constant. Otherwise $`X\not\subseteq w_0`$. The lower value is $`U(w_0)`$, so use that constant. These substitutions apply at any physical subgate by (1), whether or not other copies share the same data. No expression for the corresponding subfunction of $H$ is needed.
5. **Outer gates.** Combine the formulas using the positive gates above the two copies. The interval inequalities compose by monotonicity, with the dual connectives for a dual request. There are at most ten outer gates and five positive combining gates for a frozen source. Unfolding this bounded part costs only a constant factor. A guard or global OR or AND needs at most one level, a one-row function at most one variable, a modified input at most three further levels and the DNF at most two. Thus 24 levels and the stated size bound suffice, even counting the individual inputs to all wide gates.

Apply (4) through the whole positive assembly. For a one of $H$ its lower test has to pass, hence the new output passes. For a zero the upper test has to fail, hence the new output fails. The result is $H$ on **all** inputs, proving the transfer.

More generally, at fixed draws of the address and of the assembly the new output is correct on every $x$ for which the relevant original test was correct. This holds on the surviving event. On discarded addresses use a constant circuit. Under any law of $x$ independent of the address, the resulting success probability is at least the original success probability on the corresponding tests minus $`\delta(t,a)`$. No independence between successful tests is assumed.
