# A linear menu lower bound for rules in short intervals

**ESCAPE · circuit · candidate.** For the canonical total-count transcript, signed decision lists need $`B=\Omega(P)`$ if each rule reads a bounded number of intervals of length $`O(\sqrt P)`$ in one common ordering of the ports. The ordering can be arbitrary, and each rule may choose different intervals, signs and output. Their order in the list is unrestricted. There is no length limit in this bound. In particular every rule can make an arbitrary test within a logarithmic interval, and priority can search for a first match across the whole input. Constants give the matching $`O(P)`$ menu. The unrestricted placement question remains open.

## Physical separator and actual NOT count

Keep [the tuple-first family](https://github.com/amcnamara/research-complexity/blob/4284347349e6bb7496761d6eadb19c0845ddc7ec/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-spread/spread.md#exact-scope) at `4284347349e6bb7496761d6eadb19c0845ddc7ec`, including the fixed cycle completion, labels and singleton charge on the first core vertex, before any budget. Here $`P=16v`$ on the simple four-regular graph of order $v$. On an input of port bits accept any superset of one coherent address assignment and reject every subset of one common Bob word with two data bits on each edge. On each listed tuple of that word the sum of selected bits modulo two is the vertex charge. Error is zero, gap answers are free. Count every physical binary AND and OR and every unary NOT once, including producers and input negations. Inputs, constants, wires, depth and fan-out are free.

For clarity the canonical separator fits this exact model. Use [the total extension](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bounds.md#a-fixed-total-extension-and-a-growing-budget) with column
```math
 \chi_w e_*+\sum_{e\ni w} e_{e,t_e}
```
for tuple $t$ at vertex $w$ with charge $`\chi_w`$, and target $`e_*`$. The sum on a coherent assignment is $`e_*`$ by pair cancellation and odd charge. On a negative word the functional with coefficient one on $`e_*`$ and Bob's table entries elsewhere vanishes on all enabled columns but misses the target. Compute membership by binary elimination, zeroing disabled columns, with $`O(P^4)`$ ordinary Boolean gates. For example scan for a remaining pivot in each column, conditionally swap the pivot row into place and clear its column in all other rows. There are $`O(P)`$ rounds, each allowing a separate scan of $`O(P)`$ rows per matrix entry including the target. Exclusive OR and conditional updates have constant-size Boolean implementations. Keep both signs of each gate by De Morgan once both signs of the inputs are available.

Compute all thresholds of the total weight by the usual prefix recurrence with $`O(P^2)`$ monotone gates. On $`P+1`$ values use the [shared selector](https://github.com/amcnamara/research-complexity/blob/4284347349e6bb7496761d6eadb19c0845ddc7ec/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-spread/spread.md#the-producer-price), padding to a power of two. At each depth OR all middle threshold tests ANDed with their active node flags. Invert that one result. Distribute both signs to form the child flags. Exactly one parent is active, so the **actual NOT inputs**, in depth order, are precisely the binary digits of the weight with leading zeros. The equality flags at the end give both signs of every port bit. In fact
```math
 \bar x_i=\bigvee_{j=0}^P [|x|=j]\land[|x_{-i}|\ge j] .
```
The omitted-coordinate threshold tables cost $`O(P^3)`$ binary gates. There are exactly $`k=\lceil\log_2(P+1)\rceil`$ NOTs, no additional complements, and $`O(P^4)\le P^8`$ total gates eventually. Menus do not feed this circuit.

Fix one coherent row high. All $`n=15v`$ remaining bits are arbitrary, and all these words are positive. The actual transcript codes $v$ plus the residual weight. Restrict every list to this cube, deleting impossible rules and fixed literals. Decode outputs by subtracting $v$, allowing a miss outside $`[0,n]`$. Thus a cover of actual transcripts must cover exact residual weight on the entire cube. This step does not use a hard window or a group experiment.

## Two consecutive block sizes

Let $`1\le h\le m`$ and take $m$ disjoint blocks of length $h$ and $m$ more of length $`h+1`$ among the residual bits. Set any remaining bits low. Within each block tie all positions to one bit. Suppose on this restriction each surviving rule can be tested with at most $r$ distinct block bits in a **common** arrangement. It suffices that the rule be a function of those bits. Its truth table and the positions it reads may be arbitrary. For this canonical transcript,
```math
 B\ \ge\ \frac{mh}{4096(r+1)^2 16^r}.
 \qquad (1)
```
In fact the proof allows a different adaptive way of reading the block bits for every list, with the second moment cost in (3) below. All lists must cover pointwise. We only use a probability law to lower-bound their number.

For the interval claim delete the fixed row entries from the common order and let $`h=\lfloor\sqrt n/3\rfloor`$ and $`m=\lfloor n/(2h+1)\rfloor`$. Use consecutive blocks in that residual ordering. Then $`h\le m`$, $`mh=\Theta(P)`$, and an interval of length $L$ touches at most $`2+\lfloor L/h\rfloor`$ blocks. Deleting fixed coordinates cannot increase its length. Thus boundedly many intervals of length $`O(\sqrt P)`$ give $`r=O(1)`$ and the result follows. More generally (1) excludes $`B=O(P/\log_2 P)`$ even when $`r\le(1/4-\epsilon)\log_2\log_2 P`$ for fixed $`0\lt\epsilon\lt1/4`$, provided $`mh=\Omega(P)`$.

### Why two sizes matter

With equal block sizes this tied cube would have only $`2m+1`$ weights. Instead, write $`a,b`$ for the two counts of enabled blocks. The weight is
```math
 s=h(a+b)+b .
```
For given $s$, the remainder modulo $h$ fixes $b$ modulo $h$. Each possible $b$ then fixes $a$. Hence at most $`1+\lfloor m/h\rfloor\le 2m/h`$ pairs can realize any prescribed weight. The sharper maximum is $`1+\lfloor m/(h+1)\rfloor`$, since distinct pairs differ by multiples of $`(h+1,-h)`$. Starting at $`(0,h\lfloor m/(h+1)\rfloor)`$ attains it. The weaker bound suffices.

Choose two independent real biases uniformly on $`[1/4,3/4]`$. Conditional on them, all block bits are independent, using the first bias for length $h$ and the second for length $`h+1`$. Consider a deterministic adaptive observation of block bits, ending with a guessed value of $s$. At a particular leaf which has read $D$ distinct bits, the conditional hit probability is at most
```math
 \frac{2048(D+1)^2}{mh}.
 \qquad (2)
```
The same inequality holds at any reached transcript of such queries if one guesses there.

To prove this, fix the path all the way to the leaf. Its event specifies just the observed bits. For either bias $p$, if $d$ bits of that type with $u$ ones were seen, its conditional density is proportional to $`L(p)=p^u(1-p)^{d-u}`$ on the original interval. The two densities remain independent. Take a point maximizing $L$. On one side of it there is an interval of length $`1/(8(d+1))`$ inside the allowed range. On that interval every factor retains at least $`1-1/(2(d+1))`$ of its maximum-point value. Their product retains at least half by Bernoulli's inequality, so the normalized density is bounded by $`16(d+1)`$. Adaptive choice and stopping add no likelihood factor.

If $`D\le m/2`$, for each type there are $`l=m-d\ge m/2`$ remaining bits. The conditional probability of any one remaining count $j$ is at most
```math
 16(d+1)\int_0^1 \binom lj p^j(1-p)^{l-j}\,dp
 =\frac{16(d+1)}{l+1}\le\frac{32(D+1)}m .
```
The identity follows by integration by parts, or by averaging a binomial law over a uniform bias. Multiply the bounds and sum over at most $`2m/h`$ pairs to get (2). If $`D\gt m/2`$, (2) exceeds one since $`h\le m`$. Thus arbitrary guesses from adaptive reads at a random stopping time obey
```math
 \Pr[\text{hit}]\le\frac{2048}{mh}\,\mathbb E (D+1)^2 .
 \qquad (3)
```

### Pay only for the first applicable rule

Start with no block bits read. Find the first rule compatible with the known answers. Inspect **all** its remaining bits. Stop with the prescribed output if it holds, otherwise repeat. Every preceding incompatible rule remains impossible. This procedure is exact for signed tests with arbitrary overlaps. An always-true final rule ensures termination.

Let $N$ count rounds, including the final one even when no new bit is needed. At each reached round there is at least one assignment of the at most $r$ remaining bits making the current rule true. Conditional on any allowed biases and the observations, that assignment has probability at least $`4^{-r}`$. Hence with $`c=4^r`$ the tails $`H_i=\Pr[N\gt i]`$ satisfy $`c H_{i+1}+H_i\le c H_i`$ and $`H_0=1`$. Summing the tails gives
```math
 \mathbb E N^2 = \sum_{i\ge0}(2i+1)H_i\le 2c^2.
```
Indeed the term is bounded by $`c(2i+2c)H_i-c(2(i+1)+2c)H_{i+1}`$. Since $`D\le rN`$, (3) bounds one list's success by $`4096(r+1)^2 16^r/(mh)`$. Sum over lists to prove (1). Neither independence of different lists nor a common priority order is required.

## Checks and limits

[Bundles.lean](Bundles.lean) verifies the count via the remainder and the second-moment sum by a finite potential after clearing denominators. [The replay](bundles.py) checks 3,485 selector weights, 29,260 attainable weight cells, 164 conditional count laws by exact rational integration, 114,624 ordered evaluations and 4,802 reached leaves. It checks against literal first-match semantics, including rules made incompatible by earlier answers. The analytic density estimate, realization of the physical circuit and asymptotic application are hand arguments.

This lower bound is about a diagnostic for a supplied transcript. A rule with a few widely separated positions can touch many more blocks than a long interval. The proof needs one common arrangement, and does not cover arbitrary short dispersed tests. The canonical implementation saves no growing number of actual NOTs. Even a small menu would supply neither a circuit to pick a correct entry nor a decision after changing its NOTs.
