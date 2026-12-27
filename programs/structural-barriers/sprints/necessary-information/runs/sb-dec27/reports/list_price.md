# The price of keeping the original vertical list

**Candidate for [reuse](../../../../../OBLIGATIONS.md).** Two short reads have sharp report rate $0.662388$ on the following test of the [three-strip construction](https://github.com/amcnamara/research-complexity/blob/aec596f3a3c602438d35ee9b69e6816ac5f9db4c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-beat-planes/proof.md). Freeze the report for a triple intersection. Give the reader a fresh independent sample from the original vertical list. Ask for the table values there. Three reads achieve $0.55199$. The reader can use the entire sample jointly in both cases.

The previous [two-read obstruction](https://github.com/amcnamara/research-complexity/blob/5d68fea7c02b801f1c61a7293b1bbaf4212007c8/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/strip_reads.md) required recovery of the three strip names. Here the report can be any binary string. This rules out keeping the original list guarantee while changing how the observer or reader works. It leaves open a protocol that only has to answer on the actual word.

## Test and claim

Use choice A. For primes $D$ tending to infinity put $`h=D^3`$. Draw the word uniformly in $`[h]^h`$ and draw an independent uniform binary table $V$ on $`[h]`$. Use the original public arrays independently of both. Translate the base uniformly, take all heights above it and choose a uniform point $v$ with all three labels
```math
 y-x,\quad -2(y-2x),\quad y-3x
```
in $`[-M,M]`$, where $`M=\lfloor 0.05822D/2\rfloor`$. Each label together with its direction names a strip.

Use $`d=0.55199`$, $`s=5/6`$. The original list $L$ at $v$ contains exactly the letters passing four tests.

* Each of its three strip candidates permits the letter. Candidates permit each letter independently with probability $s$. Take the first candidate for each strip permitting all letters of the word on that strip.
* Its vertical candidate accepts the letter. This independent array uses probability $`d/s^3`$ for each letter. Take the first candidate on the permitted alphabet covering the actual vertical.

As in the construction the index widths are $`\lceil D^2\log_2(1/s)+3\log_2 h\rceil`$ for a strip and $`\lceil D\log_2(s^3/d)+3\log_2 h\rceil`$ for the vertical. Use index zero on failure. The original searches fail with probability $`o(1)`$. The list is defined by the word and public tape even if the new encoding never constructs it.

Allow an arbitrary joint encoding of the word into $`O(h)`$ bits before demand, independent of the table. The observer knows $v$, the public tape and $V$, and may read two contiguous intervals of length $`o(h)`$ each, the second adaptively. It sends $q$ bits including all control. Fix the tape, word, table, request and report. Draw $D$ letters independently and uniformly from $L$ with replacement. The reader sees only those letters, the report, $v$ and the tape. Its **score** is the probability over that draw of at most $`b=o(D)`$ wrong table bits. Score an empty list zero. All coins may be put on the tape before this fresh draw. Local work and descriptions are free.

1. If $`\limsup q/h\lt d/s`$, then for some constant $`c\gt 0`$ the probability of a score at least $`\exp(-cD)`$ tends to zero. In particular the mean score tends to zero.
2. With $`q/h\to d/s=0.662388`$ two reads suffice for score one with probability tending to one, even with $b=0$ and the original $h$ bits of storage. With three reads the original construction does this at $`q/h\to d`$.

## Many possible names force a large union

Fix a constant $`R\lt d/s`$ eventually bounding $`q/h`$. Choose an integer $K$ and $`\rho\gt 0`$ such that
```math
  R+3\rho \lt  (1-(1-s)^K)d/s .
  \qquad (1)
```
Before selecting any names, consider **all** candidate lists from the four public arrays at each triple point. With probability tending to one, every list has size at least $`dh/2`$ and the union of any $K$ lists with distinct indices in one common strip coordinate has size at least $`(R+2\rho)h`$.

Indeed, for a fixed letter inspect only the $K$ distinct strip candidates in that coordinate. If any permits it, choose the first permitting one in this enumeration. The corresponding two other strip entries and vertical entry are independent of what was inspected. They pass with probability $`s^2d/s^3=d/s`$. This proves the lower bound on union density in (1), allowing arbitrary repetitions among the other indices. Equality in the density bound holds when all three other indices are common. Letter indicators are independent across the alphabet for each fixed tuple of indices. Apply Hoeffding and a union bound over $`2^{O_K(D^2)}`$ possibilities including the points. This is done on the public arrays before the word can bias the names.

## One report cannot fit many tables on a single list

Fix a point, tape, report and nonempty candidate list $A$. Call a binary restriction to $A$ good if it gives score at least $`\eta=\exp(-\delta D/32)`$ on independent samples from $A$. Choose $`0\lt \delta\lt 1/2`$ with $`K H_2(\delta)\lt \rho`$, where $`H_2`$ is binary entropy. Eventually $`2b\le\delta D/2`$.

Take a maximal family of good restrictions separated by relative Hamming distance greater than $`\delta`$. For two of these restrictions to succeed on the same sample, they must disagree on at most $`2b`$ of its positions. The sample and report are identical for the reader. Even with repeated letters, the disagreement count under independent sampling is binomial with mean greater than $`\delta D`$. The lower tail bound gives probability at most $`\exp(-\delta D/8)=\eta^4`$.

If the family has size $t$ and $Z$ counts its successes on one sample, then for $`\mu=\mathbb E Z`$,
```math
 t\eta\le\mu,\qquad
 \mu^2\le\mathbb E Z^2\le\mu+t^2\eta^4\le\mu+\eta^2\mu^2 .
```
Thus $`t\le2/\eta`$ for large $D$. Maximality and the binary Hamming ball bound leave at most
```math
 (2/\eta)2^{H_2(\delta)|A|}
 \qquad (2)
```
good restrictions. The argument allows the reader to change the answer at one position with every other letter in the sample.

## Recovering names from the report and the table

On the simultaneous array event take any $K$ candidate lists as in (1). For any fixed report use (2) independently as a count on each list. Inconsistent restrictions contribute nothing. Since $V$ is uniform, the probability that the report scores at least $`\eta`$ on all of them is bounded by
```math
 (2/\eta)^K 2^{K H_2(\delta)h-(R+2\rho)h}.
```
Even after summing over $`2^q`$ reports and $`2^{O_K(D^2)}`$ choices of point and lists, this tends to zero. Fixing the report for this count does not require the observer to choose addresses or messages independently of the table.

Consequently, except with vanishing probability, for each given point and report the observer can use $V$ and the public arrays to enumerate all candidates with score at least $`\eta`$. Fewer than $K$ indices appear in each strip coordinate. When the true list scores that well, guessing among the resulting strip triples returns all three names with probability at least $`K^{-3}`$. Enumeration needs no additional access to the word or storage. The [name theorem](strip_reads.md) applies with the table fixed independently of the word, uniformly in that table. Averaging over $V$ rules out a positive probability of this score. This proves the first claim with $`c=\delta/32`$.

## A matching two-read procedure

Retain the original fields. Read the first and second incident strip fields in their fixed order. The first also stores this vertical's index. Ignore the third strip and use the letters permitted by the first two candidates and accepted by the same vertical priority test. This superset of the original list has expected density $`s^2d/s^3=d/s`$ for fixed indices. Hoeffding and the same union bound, now with deviation $`hD^{-1/4}`$, give a simultaneous size cap
```math
 a=\lceil (d/s+D^{-1/4})h\rceil
```
except with probability tending to zero. Indeed the exponent has order $`D^{5/2}`$ against $`O(D^2)`$ index bits.

A fixed family of $`2^q`$ binary tables with $`q=a+\lceil\log_2(1+h\ln 3)\rceil`$ covers all partial assignments of size at most $a$. Independent tables miss some assignment with probability at most $`3^h\exp(-2^{q-a})\lt 1`$. Send an extending table's index, defaulting on overflow. The reader answers every position in the original list correctly. The same count with all three fields gives density $d$.

## Checks and decision

[Lean](ListPrice.lean) checks the disagreement inequality on lists with repetitions and the second moment implication given the moment bounds. [Exact finite controls](list_price.py) check 3,509 sharing patterns through four lists and 512 pairs of joint readers and error budgets on two letters. Concentration, packing into balls, the reduction and the underlying name theorem retain hand arguments. Independent review and priority remain open.

Keep the direct two-read question. The actual vertical is selected together with the stored data and is generally not a fresh sample from the original list. Success on it alone need not imply the score tested here. No unrestricted or class consequence follows.
