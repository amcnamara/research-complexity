# Constant-depth ordered support proposals fail even with full access to the bits

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author lower bound on the [registered grid](../../../../MODEL.md#the-registered-test). The readout can inspect **all** bits, share gates, distinguish labels and use arbitrary tie breaking. The input can have every pair positive and a law assigning positive mass to every mask.

## Decision

Use the [support slots](../cc-rational/support.md#an-explicit-joint-lift) at `e164d7cda9791564bddd32837af59085c47966dd` with integral cutoff $`2\le b\le(\log r)^{O(1)}`$, allowing any real component witnesses. For every sufficiently large $r$ there is a family of required encodings with the following property.

**No constant-depth, quasipolynomial-size ordered list rule covers the family**, for unbounded fan-in AND, OR and NOT gates. The same conclusion holds on a second choice of family when one also permits gates testing divisibility of the input sum by any **one fixed prime**. Equivalently use the union of the two families throughout. In each case charge the number of list positions and the circuit for the membership bits. The list may depend on all the input bits and use arbitrary nonuniform constants. All computation after producing the supports, including choosing which slots have positive weight and how their pair arrays sum, is left unrestricted subject to the slot conditions.

For fixed depth and prime, writing $`q=\lceil\log_2 b\rceil+5`$ and $`m=\lfloor r^{1/(4q)}\rfloor`$, the total cost is at least $`\exp(m^{\Omega(1)})`$. This includes an implicit list with an index-based membership circuit, since that circuit can be copied at each index with only product overhead. It includes an arbitrary choice among quasipolynomially many such lists by concatenation. The claim requires a readout of the proposed supports. A lift with no such readout, unrestricted depth or a different gate basis remains open. In fact the examples themselves have polynomial-size ordered lists generated at unrestricted depth.

The construction uses only the original cut inequalities on **whole masks**. Restricted tuples below are names of labels in those masks. We supply no coupling of independently chosen partial arrays. A single positive component of a successful decomposition will be forced to contain a short restriction fixing an entire trajectory.

## Genuine arrays with very simple input bits

Use $`p=2`$ for the first family and $`p=3`$ for the second, with addition modulo $p$. Take arbitrary bits $`u_1,\ldots,u_m`$. Put $`L=2q+1`$. Start with a uniform vector $`X_0`$ of length $L$ over this alphabet. Independently at each step $i$, choose a uniform vector $`D_i`$ whose coordinate sum is $`u_i`$ modulo $p$. Set $`X_i=X_{i-1}+D_i`$. The endpoint difference satisfies

```math
 \sum_{j=1}^L (X_{m,j}-X_{0,j})=\sum_{i=1}^m u_i\pmod p . \qquad (1)
```

Use $`n_0=m+(m+1)L`$ variables. Each $`D_i`$ is one variable taking **whole vectors** as its values. Each $`X_{i,j}`$ is one scalar variable. For every subset $A$ of at most $q$ variables, including the empty set, create a group of labels $`(A,\alpha)`$, one for each possible tuple of values on $A$, even if implausible under the law. A mask contains one true label per group. Add fixed fillers to reach size $r$, then leave any remaining labels unused. This fits since the total number of tuple labels is at most

```math
 \sum_{j=0}^q \binom{n_0}{j}p^{Lj}
 \le r^{1/4}\exp(O(q^2+q\log(q+1)))=r^{1/4+o(1)}.
```

Here $`q=O(1+\log\log r)`$. In particular many fixed fillers are available.

**Locality.** The probability of any two labels depends only on the bits $`u_i`$ for which the union of their domains explicitly includes $`D_i`$. There are at most $`2q`$ such variables. Inconsistent values give zero. Given consistent specified increments, the probability of those increments is a constant times the conjunction of their required coordinate-sum bits. For the remaining state observations join adjacent times whose intervening increment was specified. In each run of joined times all offsets from its first state are known.

To justify ignoring all other input bits, condition also on the sum of the coordinates of $`X_0`$. This fixes the sum at every time. The initial state of the first run is uniform subject to that sum. Every unspecified step adds an independent vector uniform subject to a prescribed sum. Given the complete past this makes the next state uniform with its required sum, independently of the past. Thus the starting states of the runs are independent under the conditioning. In each run fewer than $L$ distinct coordinates can be inspected since at most $`2q`$ scalar variables were named. Their joint law at the starting state is uniform regardless of its sum, because the last uninspected coordinate can pay for the sum. Translated observations are either consistent or impossible using just the specified offsets. This also removes the conditioning on the initial sum.

Let $`Y_0`$ be the integer sum of pair indicators over the $`p^{L+m(L-1)}`$ equally probable path samples. Use

```math
 Y=2^{16r}Y_0+\sum_{|I|=r} e_I
```

where $`e_I`$ is the pair indicator of $I$ on the full ground set of $`3r`$ labels. All entries use $`O(r+mL)`$ bits, within the registered fields. Use positive fields with zero subtracted fields for the lower bound. Every such bit is a constant or a function of at most $`2q`$ input bits. It therefore has a depth-two representation with $`2^{O(q)}`$ gates up to input negation. One can equally fix a common small cancellation. The support rule must work at least on these encodings. The uniform addition has normalized mass $`\epsilon\le2^{-13r}`$.

## A component exposing the path

Normalize each positive slot, writing $h$ for its singleton readings. Every positive $h$ lies in $`[1/b,1]`$. The weighted means are the input readings. Each cut sign holds separately by the small-cut implication, including for large sets of labels.

For every group use the cut consisting of all its labels. Also for each $`A\subset B`$ of size at most $q$ and each label $`(A,\alpha)`$, use the cut containing that label and all labels of $B$ **not restricting to** $`\alpha`$. These cuts have exactly one hit in every clean sample. In a component, for any such cut $S$,

```math
 |h(S)-1|\le F(S)+z(E(S)).
```

The right side is nonnegative and has weighted mean at most $`2r^2\epsilon`$ since its two terms vanish on the clean law. Also include the singleton reading of every label of clean probability zero as an error. Their means are at most $`\epsilon`$. There are only polynomially many errors. Some positive slot has their sum at most $`\delta=1/(16b)`$. This argument holds for any choice of feasible real components and does not require knowing which slot works.

In this slot all supported labels are individually possible in the clean law, since $`1/b\gt\delta`$. Each group has mass within $`\delta`$ of one. Subtracting the group and restriction readings gives

```math
 \left|h_{A,\alpha}-
 \sum_{\beta:\,\beta|_A=\alpha} h_{B,\beta}\right|\le 2\delta . \qquad (2)
```

In particular every supported label has a supported extension on every larger named domain, and every supported extension restricts to a supported label. The singleton floor gives both implications.

Start at the empty tuple, which is supported. If some additional variable admits two or more supported extensions of the current label, extend by one such variable, taking a positive extension of mass at most half the current mass plus $`\delta`$. This follows from (2). After $j$ such extensions the mass is at most $`2^{-j}+2\delta`$, since the empty mass is at most one. It cannot reach $`j=q-3`$ while staying at least $`1/b`$. We therefore have a supported tuple on at most $`q-3`$ variables with a unique supported extension to each further single variable.

These extensions determine a path with the correct increments. For each equation $`X_{i,j}=X_{i-1,j}+D_{i,j}`$ extend the tuple to include the two state variables and the one increment variable. This is a named domain, and its supported extension must have the specified single-variable values. The label is individually possible in a clean sample, so the equation holds. The same argument with one increment at a time gives its required coordinate sum. Only this special path is used. The argument gives no arbitrary hidden law or coupling as output.

## From all the slots to one endpoint test

The proof used real weights. The following readout uses only membership bits and the $`u_i`$.

1. In parallel for each slot and each supported tuple of domain size at most $`q-3`$, test uniqueness and existence for every one-variable extension. Use a disjunction of the allowed bits and the conjunction forbidding two distinct choices. For variables already named use the tuple value.
2. For every passing candidate check all coordinate equations and the prescribed sums of all increments. Each is a disjunction of explicitly allowed combinations of named values with a conjunction over equations. An increment already has a whole vector as its value. Enumerating these possibilities requires only $`p^{O(L)}`$ terms per check.
3. Report whether some passing candidate has zero endpoint sum difference. The endpoint test can enumerate all $`p^{2L}`$ pairs of endpoint values.

This adds constant depth and polynomial size in $r$ per slot. **Unused or misleading slots cannot give a false answer.** Every candidate passing the checks satisfies (1) by telescoping, and a successful decomposition guarantees one such candidate. Thus the result is exactly divisibility of the number of input ones by $p$ on every bit string.

We use these established external circuit bounds only at this step.

* For unbounded AND and OR with negations, [Håstad, SIAM J. Comput. 2014, Corollary 3.2, p. 1702](https://people.kth.se/~johanh/paritycorr.pdf#page=4) bounds the correlation with parity at fixed depth $d$ and size $S$ by $`2^{-c_d m/(\log S)^{d-1}}`$ for a positive depth-dependent constant. In particular quasipolynomial size in $r$ cannot give exact parity or its complement. The usual exponential-in-a-power exact lower bound also follows from the second item by adjoining gates modulo three.
* With divisibility gates for a fixed prime $a$, choose $`p=2`$ if $`a\ne2`$, $`p=3`$ otherwise. [Smolensky, STOC 1987, Theorem 2, p. 81](https://people.cs.umass.edu/~immerman/cs601/Smolensky.pdf#page=5) gives an $`\exp(m^{\Omega(1)})`$ fixed-depth size lower bound when the target modulus is not a power of the gate prime. Output conventions differ by a negation. Only this established special case for two different primes is used.

The reduction has constant depth overhead, and all additional size factors are polynomial in $r$ and the number of supports. Since $`\log m=\Omega(\log r/(1+\log\log r))`$, the cited lower bound dominates every quasipolynomial in $r$. This proves the statement. It also excludes bounded-depth rules that choose among quasipolynomially many branch lists with the help of an arbitrary selector, by checking all branch lists at once. The extraction uses no procedure for checking the linear lift itself.

## Opposing construction with unrestricted depth

These examples are inexpensive for an ordered rule able to compute the successive sums. Read $`u_i`$ by comparing two entries between a fixed filler and two labels naming $`D_i`$ alone, one whole vector of sum zero and one of sum one. Exactly the matching entry has the positive signal above the uniform addition. Recover all prefix sums modulo $p$ by a scan. Starting from the zero input path law, add $`u_i`$ to the first coordinate of $`D_i`$ and add the corresponding prefix sum to the first coordinate of each state. This permutes the tuple labels in every group. It produces the desired law since each increment becomes uniform on the specified sum and the initial state is unchanged.

A polynomial-size template suffices even for uniform generation. At zero input the initial $L$ symbols and the first $`L-1`$ symbols of every increment are independent uniform symbols. Every scalar in the path is a linear form in these symbols modulo $p$. For each pair of labels, keep the distribution of the vector of partial sums of the at most $`2qL`$ forms they inspect. The number of Boolean readings for a sample is at most $`1+\binom{3r}{2}p^{2qL}`$ including the constant, polynomial in $r$. Start with zero partial sums. Adjoin one independent symbol at a time and compress the sample list by [the integral dependence method](pools.md#producing-the-list) at `a6184c8e1a8934e23d83df33e5a0959fbb7a9790`. For each vector its next distribution is a mixture of $p$ known translates of its present distribution. Thus retaining these separate distributions exactly suffices throughout. At the end each pair inclusion is determined by its own vector, giving the required pure-support list. The number of expansion and deletion steps and all denominator bit lengths are polynomial by the same minor bound. No list of all path samples is generated.

After the input-dependent relabeling, add a strength-two pure list for the uniform part. The [standard slot charge](rounds.md#one-separator-for-the-stated-family) at `d49d7e35a2d3fc947eae8ecf69289e83c9002a74` gives polynomial size already at $`b=2`$. One can use only pure mass variables on these supports of size $r$, since the pair arrays of the masks are explicit. Comparisons on decoded fields, prefix sums, tuple permutation and all wiring have polynomial cost and polynomial-time generation. The membership calculation works on all duplicate encodings of the constructed family. Arbitrary other inputs still face the same sound slot constraints. There is no implied lower bound for the unrestricted grid acceptance bit.

## Checks

Run `python3 -B path.py` for the [finite tests](path.py). The checks exercise 512 binary and 8,748 ternary short path samples, 76 observation patterns for each alphabet, 630 and 945 run restrictions, a four-trajectory isolation example and 128 halving budgets. [Path.lean](Path.lean) checks the error subtraction (2), the halving step and its iterated stopping bound. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for the three declarations. The array construction, readout reduction and generator are author arguments. The established circuit bounds cited above are external inputs, outside the formal checks. Priority and independent review remain open.
