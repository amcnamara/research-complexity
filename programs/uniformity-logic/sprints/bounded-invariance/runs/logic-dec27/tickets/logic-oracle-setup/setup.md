# The single-exponential setup bound is sharp at recursive oracles

**Yes for every prescribed growth function in the question.** Fix any nondecreasing unbounded integer function $g$, computable in polynomial time on unary inputs, with $`1\le g(L)\le L`$ for positive $L$. There is a recursive membership oracle $`A_g`$ with at most one member of each length that has both properties below. The oracle is common to all machines and inspectors in the statement.

* One deterministic inspector is correct on every pair and takes $`O_g(2^{L g(L)}+(n+1)^2)`$ time on every globally empty source at **every** bound. In fact the estimate holds outside at most one dyadic interval per source.
* No deterministic inspector correct on all pairs has an everywhere bound $`(n+L)^{f(M)}`$ for any total computable exponent $f$. Even on negative instances from sources which later accept, no such clock suffices.

Here $`L=|M|+2`$. In particular the construction works with $`g(L)=\lceil\log_2 L\rceil`$ on the relevant lengths $L\ge 2$. The argument is relativized. It gives no ordinary lower bound.

The [linear variant](linear.md) strengthens the first estimate to $`O_{g,\varepsilon}(2^{Lg(L)}+(n+1)^{1+\varepsilon})`$ for every fixed $`\varepsilon\gt 0`$ simultaneously, with linear time in $n$ on each fixed empty source. [Quantifier order](quantifiers.md) shows that **one fixed recursive oracle cannot do this for every admissible growth function**, even allowing the inspector to vary. A bounded factor always permits the single-exponential conversion.

[Prior results](prior.md) · [Proof coverage and replay](verification.md)

## Model

Use the [binary state lists of the auxiliary construction](https://github.com/amcnamara/research-complexity/blob/aaba142e6bd5d70ffab28385f9f78297d4e56960/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-empty/auxiliary.md#one-short-auxiliary-with-explicit-accounting). A list with $S$ states uses state names of width $`\lceil\log_2(S+1)\rceil`$, a fixed tape alphabet and a unary tape count. Interpret malformed sources as rejecting. A source $M$ is blank and nondeterministic with one-sided tapes, each head initially at zero and moving at most one cell per step. Write at most one query bit per step. A separate membership step takes the reply branch, clears the question and resets the query head. There is no space test. Inspectors get $M$ and unary $n\ge 0$ and pay for their entire computations, including oracle writes. They have no advice.

Let $`t_M`$ be the minimum first accepting time of a branch, infinity if no branch ever accepts. An empty source means $`t_M=\infty`$, regardless of rejecting halts. The required answer is yes exactly when $`t_M\le n`$. All bounds include the endpoint. All logarithms below are to base two.

## One summary per description and scale

For each binary string $M$ and integer $`k\ge 0`$ the summary is the truth of acceptance through $`2^k`$. Let $i$ be the binary integer with digits $1M$, including the initial one. Define

```math
\begin{aligned}
a(L)&=L\max(2,g(L)), & h&=\max(a(L),2k), & b&=\lfloor h/2\rfloor,\\[0pt]
q(M,k)&=4(2^h+k\,2^b+i)+1 .
\end{aligned}
```

Given a set $R$ of raw words beginning with zero at lengths divisible by four, complete it to $`A_R`$ by the rule

```math
1^{q(M,k)}\in A_R\quad\Longleftrightarrow\quad t_M^{A_R}\le 2^k.
```

These and the words of $R$ are the only members. To see uniqueness of the address, $`L\le b`$, $`i\lt 2^{L-1}`$ and $`k\le b`$. Thus $`k\,2^b+i\lt (b+1)2^b\le 2^{2b}\le 2^h`$. The leading bit of $`(q-1)/4`$ recovers $h$. Division of the remaining offset by $`2^b`$ recovers $k$ and $i$. Recompute the parameters to check validity. Also

```math
4(2^k)^2\lt q(M,k)\lt 8\cdot 2^h.
```

Evaluating a summary uses a finite computation tree with every query of length at most $`2^k`$, strictly shorter than its address. Induction on length defines a unique completion, including for nested adaptive queries. Agreement of raw sets through length $T$ implies agreement of completions through length $T$. The summary lengths have residue one modulo four, so the desired sparsity holds whenever it holds for $R$.

## All horizons, including small ones

Check time zero directly. For $n\ge 1$ take $`B=2^k\le n\lt 2^{k+1}`$. Ask the summary for $B$. If it is true answer yes. If $n=B$ and it is false answer no. Otherwise ask the summary for $2B$. A false reply gives no. Only if the two endpoints disagree is a finite search through $n$ needed. In this case $`B\lt t_M\le 2B`$, restricting this last search to one dyadic block. Empty sources never need it.

The combined query length is $`O(2^{a(L)}+(n+1)^2)`$. Counting the unary input, finding $k$, computing $g(L)$, forming binary addresses and emitting unary strings all fit this bound. Arithmetic takes polynomial time in $`L+\log(n+2)`$, absorbed into the displayed sum. A low-end binary counter with head returns costs linear total time for printing by countdown, by the geometric sum of borrow lengths. All preprocessing is charged. Since $g$ is nondecreasing and unbounded, $`a(L)=L g(L)`$ except at finitely many lengths. This proves the announced time estimate with a constant depending on $g$. In particular, the inspector can use the summaries even at $n=1$ with very large $L$. Brute force up to a description-dependent initial cutoff is unnecessary.

## How many summaries are affordable?

Fix a positive integer $d$. At length scale $`m=2^r`$ use the trial budget $`T=m^{2d}=2^K`$, so $K=2dr$. Write

```math
s(K)=\max\bigl(\{0\}\cup\{L\ge 2:a(L)\le K\}\bigr),
\qquad H=(K+1)2^{s(K)+1}.
```

There are at most $H$ summary addresses of length at most $T$. Indeed such an address requires $`a(L)\le K`$ and $`k\le K`$. This counts **all** binary descriptions fitting the length bound, including descriptions encoding some of a proposed horizon, whether the inspector can generate them easily or not.

For the logarithmic test case, $`L\log L\le K`$ implies either $`L\lt\sqrt K`$ or $`L\le 2K/\log K`$. Hence $`\log(H+1)=O(K/\log K)`$ for large $K$. For general $g$ we still have $`s(K)=o(K)`$. For each fixed integer $u$, eventually $`g(L)\ge u`$, so the eligible lengths are either below that threshold or at most $K/u$. Letting $u$ grow proves the assertion. Consequently, at each fixed $d$,

```math
H=m^{o(1)},\qquad
p=\lceil\log(2d)\rceil,\qquad D=(H+1)^p=m^{o(1)}.
```

Counting all possible bit patterns by $`2^H`$ would lose the comparison. Instead we construct a sequence of possible raw sets on which the visible summary vector is constant on at most $D$ consecutive pieces. The argument uses the square in the address bound.

## A chain of possible first times

Use disjoint columns of raw words. A blank machine $`C_e`$ writes $`0\,1^e0`$, guesses a nonempty binary payload one bit per step, chooses at each payload write whether to finish, and queries once. It accepts exactly on a positive reply. Thus a marker of length $l$ in this column gives an accepting branch at $l+1$. Other columns and summaries do not provide an accepting query. Fix distinct effective descriptions.

At a trial for column $e$, suppose that column is still empty and all previous markers have lengths below $m$. Fix a deterministic inspector program $I$, possibly partial. Assume $m$ is divisible by four, $`m\gt e+3`$ and

```math
2^{m-e-2}\gt (m+H)T .
```

Start from the previous raw words, with no later markers yet. Consider the multiples of four in $`[m,2m)`$ in **decreasing** order. At each length $l$ add a marker of that length in column $e$ as follows, recomputing the completion after each addition.

1. In the current completion run $I$ on $`(C_e,1^n)`$ for at most $T$ steps for **every** $`m\le n\lt 2m`$. Collect the directly queried words.
2. For every currently true summary with address length at most $T$, choose one accepting run through its stated horizon. Collect all directly queried words on these runs too, regardless of reply.
3. Select the lexicographically first word of length $l$ in column $e$ outside the collection. There are $`2^{l-e-2}`$ candidates. Each of the $m$ transcripts and at most $H$ selected runs makes at most $T$ queries. The inequality ensures a choice.

All tests are finite by length recursion. No need arises to preserve an entire nondeterministic tree. Only the chosen run for a currently true bit needs protection at the next addition.

### The count that increases

Split the visible summary addresses into layers according to length. The boundaries are

```math
M_j=\min(T,m^{2^j})\qquad (0\le j\le p).
```

Below or at $`M_0=m`$ all summaries remain unchanged. Their computations cannot ask a new raw word of length at least $m$. Layer $j$, for $`1\le j\le p`$, contains lengths in $`(M_{j-1},M_j]`$. The largest boundary is $T$.

At any single addition, consider a true bit in layer $j$. Its chosen run asks only words of length at most $`M_{j-1}`$ by the address inequality. Its direct raw queries avoid the new word. If all earlier summary layers agree before and after this addition, every answer on that run is unchanged. Repeating its nondeterministic choices still gives acceptance. Thus a true bit can fall only if **some earlier layer changes in that same step**. This accounts for nested use of negative replies as well as positive ones.

For each completion list the numbers of true bits in layers $`1,\ldots,p`$, in that order. If the summary vector changes, look at the first layer where it changes. All changes there are from false to true. Its count strictly increases and the earlier counts agree. Later counts may fall arbitrarily. The list therefore increases lexicographically. As an integer in base $H+1$ with the first layer most significant, it is below $D$. This proves the promised bound on consecutive pieces with constant summary vector.

For any step without a summary change, the previous capped inspector transcripts are also preserved. Raw probes on their paths missed the new marker, every summary reply of length at most $T$ agrees and other words are fixed. Induction on deterministic steps proves equality of paths and outcomes for all $m$ inputs. No assumption of nonadaptive access was made. Transitivity gives equality throughout each constant piece.

### A long interval of forced timeouts

Discard the initial empty completion. The remaining $m/4$ completions all have a finite first time in the trial block. Each addition moves the first time earlier by four. Some constant piece contains at least $`m/(4D)`$ completions. Put $`w=\lfloor m/(16D)\rfloor`$ and suppose $w\ge 1$. Take $2w+1$ consecutive completions there, writing their first times in **increasing** order as $`t_0,\ldots,t_{2w}`$.

At every bound $`t_0\le n\lt t_{2w}`$ the two extremes require opposite answers. If any common capped transcript there terminates, retain an extreme making its answer wrong, using the first such bound and a fixed rule on malformed outputs. Otherwise retain the middle completion. Its first time $`t=t_w`$ satisfies

```math
[t-w,t+w]\subseteq[t_0,t_{2w}) .
```

The inspector then takes more than $T$ steps at every integer in the smaller interval. Retaining a completion keeps exactly its chain prefix of markers. The other alternatives were finite simulations. Future stages will leave everything through length $T$ fixed.

## A recursive choice of the oracle

Enumerate all pairs $`(I_e,f_e)`$ of partial deterministic oracle programs and partial ordinary computable natural-valued functions on descriptions. Repeat each pair infinitely often at distinct indices. At stage $`s=1,2,\ldots`$, process in increasing order each previously unprocessed $`e\le s`$ whose computation $`f_e(C_e)`$ has returned within $s$ ordinary simulation steps. Each index gets just one trial.

For such an index put $`d=f_e(C_e)+1`$. Compute the least $`r\ge 2`$ giving the parameters above with the following properties, where $`T_{\rm old}`$ is the previous cap or zero initially.

```math
\begin{aligned}
m&\gt\max\{s,T_{\rm old},|C_e|+4,e+3\},\\[0pt]
2^{m-e-2}&\gt (m+H)T,\qquad D^{e+2}\le m,\qquad w\ge e+d.
\end{aligned}
```

These tests are effective and eventually pass. In this search $e,d$ are fixed, $T$ is polynomial in $m$, and $H,D$ grow as $`m^{o(1)}`$. No growth rate or bound on the first successful $r$ is supplied to an inspector. Carry out the trial and fix the selected raw set through $T$. Use first choices in finite enumerations throughout.

Each stage terminates. The ordinary function simulations are step bounded, even for programs attempting to compute the oracle under construction. To determine membership of a word of length $q$, perform the first $q$ stages and evaluate it in the completion so far. Any subsequent new length exceeds $q$, so length induction guarantees the final answer. The resulting oracle $`A_g`$ is recursive. Each raw length is used at most once, and the summaries are disjoint from it. The construction is effective from an algorithm for $g$ under the stated hypotheses.

Finally fix any correct $I$ at this oracle and any total computable $f$. Every occurrence of their pair eventually runs a trial. Even an exponent computed with this recursive oracle has an ordinary computable representative. An incorrect answer in a retained extreme would be permanent, since all queries within the trial budget have length at most $T$. Correctness therefore forces the middle outcome. On its full interval,

```math
\mathrm{time}_I(C_e,n)\gt T=m^{2d}\gt (n+2+|C_e|)^{f(C_e)} ,
```

where the base on the right is at most $`m^2`$. The interval includes both $t-1$ and $t$. It even has radius $`w=t^{1-o(1)}`$ along the repeated pair, since $`D^{e+2}\le m`$ and $`m\lt t\lt 2m`$. The sources vary with the trials. This is consistent with the first inspector's eventual quadratic bound on each fixed source.
