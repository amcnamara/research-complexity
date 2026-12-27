# Effective inspection on empty sources can be strictly easier

**Yes.** At one recursive oracle $A$ there is a single deterministic inspector correct on every pair with a computable polynomial bound at every horizon for every globally empty source. No correct deterministic inspector at $A$ has a computable polynomial bound on all pairs. In fact $A$ has **at most one member per length**, and linear time plus computable setup suffices in the first assertion.

[Auxiliary descriptions](auxiliary.md) · [Comparison with Chen and Flum](scope.md) · [Proof coverage and replay](verification.md)

## Precise statement

A source $M$ is a blank nondeterministic machine with a finite transition list and finitely many one-sided tapes. Each head starts at zero and moves at most one cell per step. Writing a query costs at least one step per bit. The separate reply step branches on membership in $A$, clears the query tape and resets its head. All machines, including the deterministic inspectors, use this same interface and oracle. There is no space test, advice or free preprocessing.

Let $`t_M`$ be the minimum time of first acceptance over all branches, with infinity for a globally empty source. A rejecting halt is not an acceptance. The input is $`(M,1^n)`$ with $`n\ge 0`$. Use the yes sign for $`t_M\le n`$. Complementing this sign gives the absence convention in [Chen and Flum, Lemma 2.14](https://www.logic.univie.ac.at/~dsyfriedman/papers/jtf.proceedings.final.pdf#page=174). Put $`b(M,n)=n+2+|M|`$.

**Theorem.** There is a recursive $A$ as above with the following properties.

1. One inspector decides the predicate on all inputs. For an absolute constant $c$ and total computable $g$, its time is at most $`c(n+1)+g(M)`$ everywhere except possibly in **one dyadic interval** $`[B,2B)`$ per source. Such an interval requires $`B\lt t_M\le 2B`$. Thus empty sources have no exceptions. Every source has an eventual linear bound.
2. For **every** correct inspector $I$ and **every** total computable $f$, there are infinitely many distinct sources $C$ with finite first time $t$ tending to infinity, for which $I$ exceeds $`b(C,n)^{f(C)}`$ on **every integer** $`t-w\le n\le t+w`$. Here $`w\ge t/2^{O((\log\log t)^2)}`$. In particular the negative pair at $t-1$ and the positive pair at $t$ are both expensive.

The first bound gives the requested exponent, for example $`1+\lceil\log_2(c+g(M)+1)\rceil`$ after taking integer constants. Taking maxima over the finitely many codes of each size gives computable dependence on description length. The second bound allows a different inspector and exponent. The difficult sources vary. No failure of eventual linear time on a fixed description is asserted.

## The oracle format

List all binary strings by length and then lexicographically, starting at index zero. Let $`M_i`$ be the corresponding machine, interpreting invalid descriptions as rejecting. Use an effective explicit encoding. For a raw set $R$ of words starting with zero at lengths divisible by four, define a completion $`A_R`$. Its other members can only be all-ones words with the following meaning.

```math
k\ge 1,\qquad 2^i\le k,\qquad
q(k,i)=4(2^k+i)+1,\qquad
1^{q(k,i)}\in A_R\ \Longleftrightarrow\ t_{M_i}^{A_R}\le 2^k .
```

All unspecified words are absent. Since $`0\le i\lt 2^k`$, the leading power of two of $`(q-1)/4`$ recovers $`2^k`$ and hence $i$. These addresses are disjoint from raw lengths. A computation through $`2^k`$ can query words of length at most $`2^k\lt q(k,i)`$. Thus induction on word length defines a unique completion. Each answer requires only a finite computation tree and smaller replies. Agreement of raw sets through length $T$ implies agreement of the completions through $T$, even for adaptive calls to other summaries.

## A correct inspector with a computable clock on empty sources

Compute the index $i$ and set $`B_i=2^{2^i}`$. If $`n\lt B_i`$, search the finite tree through $n$ directly. Otherwise let $`B=2^k\le n\lt 2^{k+1}`$. Both endpoint summaries at $B$ and $2B$ are available.

* Acceptance already at or before $B$ gives yes.
* Absence through $2B$ gives no.
* In the remaining case $`B\lt t_M\le 2B`$. Search the tree through $n$ to give the exact answer.

Only one interval can require that last search. At a power of two the lower endpoint alone also suffices. The inspector needs no information about which interval, if any, is exceptional.

The two addresses have total length $`O(n+1)`$ with an absolute constant. A little-endian binary counter counts unary input in linear time including head returns, by summing the geometric carry counts. Binary arithmetic on $`O(\log(n+2))`$ bits finds the two lengths when $`n\ge B_i`$. Printing by decrementing counters costs linear time by the same borrow estimate. Constructing and comparing the description-dependent threshold adds at most a computable cost in $M$ plus linear input time. For $`n\lt B_i`$ the entire direct computation is computably bounded from $M$, even by exploring both possible replies at every query in the finite search. This gives the claimed additive bound without any oracle-dependent advice.

## How many summary patterns can an inspector see?

Consider an integer $r$ sufficiently large and put

```math
m=2^{2^r},\qquad K=2^{2r},\qquad
T=2^K=m^{2^r},\qquad D=2^{(2r+1)^2}.
```

A $T$-step computation can reach only addresses with $`k\le K`$, so $`2^i\le K`$ entails $`0\le i\le 2r`$. For each of these sources the bits at the eligible levels through $K$ form a monotone sequence in the **same completed oracle**. Its first one, or absence of any one, fixes all of them. There are at most $K+1$ possibilities per source and hence at most

```math
(K+1)^{2r+1}\le D
```

possible complete patterns. Here $`\log_2 D=(2r+1)^2=o(\log_2 m)`$. We can enumerate the product of all the monotone sequences, including inconsistent ones, independently of $R$.

This count includes machines with a trial horizon encoded into their source, machines that read other summaries, and machines attempting to predict the construction. A new index either contributes its entire row to this count or has no accessible address. The inspector can still try direct raw queries, which we handle next.

## Diagonal stages

Enumerate all pairs $`(I_e,f_e)`$ of partial deterministic oracle inspectors and partial ordinary computable natural-valued functions on descriptions, repeating each pair infinitely often. At index $e$ use a distinct fixed source $`C_e`$. It writes $`0\,1^e0`$, then guesses a nonempty binary payload one bit per step, deciding at each write whether to finish. It queries once and accepts exactly on yes. Its column of length $l$ has $`2^{l-e-2}`$ words for $`l\ge e+3`$. A unique marker of length $l$ in this column gives first acceptance at $l+1$. We fix distinct explicit codes for the column machines. No other column or summary can supply a yes to this source.

At stage $`s=1,2,\ldots`$, process in order every $`e\le s`$ not previously processed for which $`f_e(C_e)`$ has returned within $s$ ordinary simulation steps. These tests are bounded computations on program codes. Each such $e$ gets one trial. Write $`C=C_e`$ and $`d=f_e(C)`$.

Choose the first integer $`r\ge 10`$ for which the preceding $m,K,T,D$ satisfy the following conditions. Let $`T_{\rm old}`$ be the last cap used, initially zero.

```math
\begin{aligned}
m&\gt\max\{s,T_{\rm old},|C|+4,e+3\}, & 2^r&\ge 2(d+1),\\[0pt]
w&=m/(16D)\ \text{is a positive integer}, & w&\ge d+1,\\[0pt]
2^{m-e-2}&\gt mDT .
\end{aligned}
```

These effective tests eventually pass. The base-two logarithm of $mDT$ is $`2^r+(2r+1)^2+2^{2r}`$, far below $m-e-2$ for fixed $e$. Also $w$ is eventually a growing power of two. Throughout $`m\le n\lt 2m`$ we have $`b(C,n)\le m^2`$ and $`b(C,n)^d\le T`$.

### Hide the raw words before choosing the summaries

For **each** enumerated monotone pattern and **each** of the $m$ input bounds $`n\in[m,2m)`$, simulate $`I_e(C,1^n)`$ for $T$ steps. Answer summary queries by the pattern, retain all old raw words and answer no on other words. These simulations need not be runs against consistent completions. Collect all directly queried words. There are at most $mDT$ of them in total.

For each multiple of four $`l\in[m,2m)`$, choose the first word $`x_l`$ of length $l$ in column $e$ outside this collection. The displayed payload inequality guarantees one at **every** such length. Consider separately the $`m/4=4Dw`$ possible completions that retain the old raw words and add exactly one of these $`x_l`$, with no future markers yet. Compute their summary patterns through level $K$ by finite evaluation. The pattern may include addresses beyond $T$ to simplify counting. Only replies through length $T$ must remain fixed.

At least $4w$ candidates share a pattern. For each bound $n$ in the block all the corresponding capped transcripts coincide. Indeed in the simulation with this pattern the new raw word was never asked. All summary replies on the path already match the actual completion, including any effect of the marker on inner computations. Induction on the deterministic steps gives exactly the simulated queries and outcome. This is why adaptive choice of raw probes based on summary replies cannot defeat the counting argument.

### Force a whole interval of expensive answers

Choose $2w+1$ distinct candidates from one such group, breaking ties in increasing length order. Write their strictly increasing first times as

```math
a_0\lt a_1\lt\cdots\lt a_{2w}.
```

Every bound in $`[a_0,a_{2w})`$ gives different correct answers in the two extreme completions. Inspect the common capped transcripts on this interval.

* If any transcript terminates, retain a marker from an extreme making the result incorrect. Use the first such bound, with a fixed tie rule for invalid results.
* Otherwise retain the median marker with first time $`t=a_w`$.

Finalize this single raw choice through length $T$. All later markers are longer than $T$, so no reply on a capped transcript can change. In particular an erroneous result cannot be repaired later. In the second case consecutive times differ by at least four. Thus $`[t-w,t+w]\subseteq[a_0,a_{2w})`$, and the entire former interval takes more than $T$ steps. Even the endpoints are strictly inside the trial block. Both extreme worlds and the median world have nonempty sources.

## Recursiveness and quantifiers

Every stage finishes. The inspector simulations are bounded and the test for a proposed exponent never waits on unbounded convergence. To decide membership of a word of length $q$, run the first $q$ stages and compute the finite completion at this word. In every later stage a new marker would have length greater than $q$. The length induction therefore proves that this computes the final oracle. Each trial inserts one raw word in its own disjoint range of lengths. This plus the address residues gives the one-member bound.

Now let $I$ be correct at the resulting oracle and $f$ total computable. Even an exponent computable relative to this recursive oracle has an ordinary computable representative. Every occurrence of the pair in the enumeration is eventually processed. The first outcome at a trial would make $I$ incorrect at the final oracle. Hence each such trial keeps its median and yields time greater than $`T\ge b(C,n)^{f(C)}`$ throughout the indicated interval. The columns are distinct, their first times increase in trial order and $`m\lt t\lt 2m`$. Since $`w=m/(16D)`$ and $`r=\log_2\log_2 m`$, this proves the width bound.

One can also defeat any proposed computable bound $h(C)$ on the **number** of exceptions to a proposed exponent $f(C)$. Apply the construction to the exponent $`f+h`$. The chosen width is at least $`f(C)+h(C)+1`$. Counting just the negative horizons below the first acceptance already exceeds $h(C)$.

This resolves the clock comparison at a common recursive oracle. It does not decide the ordinary halting comparison or assume a transfer of proof-system or logic equivalences.
