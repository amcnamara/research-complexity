# What fails with a common oracle

Relativize [the three assertions](comparison.md#first-separate-existence-from-comparison) by allowing the same oracle $O$ to every machine, including the graph algorithm. Graphs and formulas are unchanged. There is no oracle relation in the syntax. Every query starts on a blank tape, costs at least one step per written symbol, and returns one bit. Every output is written. A cap includes reading, setup, calls and output. Use clocks on all branches and lengths, increasing the exponent to absorb finite exceptions.

* There is a recursive $A$ with $`Q^A`$ true and $`X_2^A`$ false.
* There is a recursive $B$ with $`Q^B`$ and $`X_2^B`$ true and $`M_2^B`$ false. The language witnessing failure can be nonempty at **every** length.

In both cases $`Q^O`$ holds by [the ordinary algorithm](ramsey.md), which ignores $O$. The constructions use a variant of [the previous oracle counting argument](../logic-proof-prescribed/oracle.md#a-common-encoding) at `eaa4402520b36eeb742822d662dc4bb589f2e7fb`. See also [Allender, Theorem 1](https://people.cs.rutgers.edu/~allender/papers/mst.upsep.pdf#page=9) for the method of padded answers and enumeration of possible answer settings.

Use raw addresses
```math
 0\,1^h\,0\,x\,y,\qquad |x|=h,\qquad |y|=2^h.
```
The language $`L^O`$ of $x$ for which some such address is positive is in $`\mathrm{NE}^O`$ by guessing and writing $y$. Length zero is allowed. Write $`\rho(h)=2h+2+2^h`$ for the address length.

## Even length nonemptiness can fail

Enumerate deterministic oracle deciders with integer exponents $`D\ge3`$, each pair infinitely often. At each stage let $b$ be the previous cutoff, starting with the empty string fixed negative. Find a fresh $h$ with
```math
 b\lt\rho(h)\le p=2^{D(h+1)^2}\lt 2^{2^h}.
```
Simulate for $p$ steps on $`1^h`$, keeping the fixed answers through length $b$ and answering zero everywhere else. If the decider says empty, set one unqueried raw address for $`x=0^h`$ positive. Otherwise leave them all zero. Fix the entire extension through length $p$, negative except for any planted address. No transcript changes since the alteration is outside the queries, and no future stage can affect the answer or the slice of $`L^A`$ at length $h$. A timeout or invalid answer already fails. The inequalities hold for all sufficiently large $h$ at each stage, and the resulting prefix construction is effective and unbounded. This defeats $`X_2^A`$ for this one language.

## Making every length test easy

For $B$ reserve some addresses beginning with one. Enumerate all nondeterministic oracle machines together with positive integer exponents, at indices $`e\ge1`$. At length $h$ use the branch clock
```math
 t_e(h)=2^{d_e(h+1)}
```
for exponent $`d_e`$. Put one bit at the string $`1\,1^e0\,1^h0`$ padded with zeros to length
```math
 \lambda(e,h)=2^{(d_e+4^e+2)(h+1)^2}.
```
Set that bit to one exactly when some binary input of length $h$ has some branch accepting by the clock. The header fits and uniquely specifies both parameters. Give all other nonraw strings value zero.

Every question in the definition of a summary bit has length at most $`t_e(h)\lt\lambda(e,h)`$. Thus for arbitrary raw bits through a finite cutoff the remaining bits through that cutoff can be computed in order of increasing length, with finite exhaustive trials at each summary. Given $e$, the deterministic length test on $`1^h`$ computes the address length, writes that address and reads the answer. Even polynomial overhead in its writing fits $`2^{O_e((h+1)^2)}`$. Every language of $`\mathrm{NE}^B`$ has such a fixed index with a large enough clock. This gives $`X_2^B`$ for every completion of the raw bits under this convention.

## A first word is still too much

Diagonalize against every deterministic oracle transducer and every integer exponent $`D\ge3`$, each pair infinitely often. The target language is
```math
 T^B=L^B\cup\{1^h:h\ge0\}.
```
This is in $`\mathrm{NE}^B`$. Use one stage for a **group** of inputs $`1^h`$ for $`n\le h\le 2n`$, with the common upper bounds
```math
 p=2^{D(2n+1)^2},\qquad R=\lceil\sqrt D\rceil(2n+1).
```

At most $R$ summary addresses have length at most $p$, counting even the ones already fixed. Indeed $`\lambda(e,h)\le p`$ requires $`2^e(h+1)\le R`$. For each positive $e$ this gives at most $`R/2^e`$ choices of $h$, and the series sums to $R$. This is the reason for **squaring** the length parameter in the summary exponent. Simply keeping the old linear exponent under the larger time cap would allow a quadratic count of accessible summaries, spoiling this estimate.

With $b$ the last frozen cutoff, choose $`n\ge1`$ large enough that
```math
 b\lt\rho(n),\qquad \rho(2n)\le p,\qquad
 R\lt\sum_{h=n}^{2n}h,\qquad
 2^R(n+1)p\lt 2^{2^n}.
```
This is effective. The third inequality compares linear with quadratic growth, and in the last the binary logarithm of the left side is $`O_D((n+1)^2)`$.

1. Try **every** assignment to the fresh summary bits through $p$, including inconsistent assignments. In a trial the assignment is common to all $n+1$ inputs. Keep old answers, use zero for all fresh raw bits, and simulate the transducer for up to $p$ steps on each input. Mark invalid outputs and timeouts as failures. A trial produces one output tuple.
2. There are at most $`2^R`$ tuples observed. Choose an unobserved tuple $`(x_h)_{n\le h\le2n}`$, where $`|x_h|=h`$. For each $h$ select a raw address for $`x_h`$ not queried in **any** trial on **any** input. This is possible since the number of queries over all trials is at most $`2^R(n+1)p`$, strictly less than even the smallest number of possible $y$ strings per word.
3. Set these selected raw bits positive, all other new raw bits through $p$ zero, and compute the genuine summaries in length order. Freeze through $p$. All those raw lengths are wholly in the fresh range, so $`x_h`$ is the first word of $`T^B`$ at its length, even if it is all ones.
4. The actual new summary values were among the assignments tried. In the corresponding trial each query receives the same answer as in the final oracle. Induct on the transcript, using that no planted address was queried and no query could exceed $p$. Thus the output tuple misses the selected tuple. Some input at this stage fails.

All stages are finite, with effective choices by enumeration, and the cutoffs diverge. This defines a recursive oracle and defeats every proposed transducer with its clock. The strict increase in address lengths prevents later stages from changing old summaries, including summaries of machines that themselves query summaries.

The [finite trial lemma](../logic-proof-prescribed/Diagonal.lean) from the pinned result applies by compiling a fixed assignment into a trial tree over the raw queries, with one leaf value for the tuple. Use cap $`(n+1)p`$ per trial and index candidate raw lists by all pairs $`(h,x)`$ in range. Plant only the entries for the missing tuple. The lemma covers counting and adaptive transcript stability. The lengths, effective construction and machine bounds above are separate arguments.

These examples rule out the corresponding implications **uniformly across oracles**. They leave the ordinary first-word assertion undecided.
