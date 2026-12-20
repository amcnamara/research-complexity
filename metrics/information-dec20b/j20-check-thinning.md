# Independent test of coded erasure replacement

CHECK · `j20-check-thinning` · 20 December 2026 · start `5f4153ee4`

**Confirmed** for [COINS](j20-coins-thinning.md) at `329a562a2`. With fair iid input bits and independent fair reveals, some initial feedback of worst length $`o(n)`$ precludes one-way joint replacement of feedback and observation at any fixed positive overlap. For the second construction, each proper subset of sites of each report row is exactly product. Yet feedback and one response bit attain zero TV, and every one-way redesign with $`o(n)`$ worst forward bits has limiting lower TV at least $`1/2`$, attainable. The joint **whole** row has one global parity restriction. This leaves fixed iid product report costs open.

Prior exposure was the assignment synopsis, [bounded-information positive case](j20-check-pilots.md) and earlier feedback and seed reviews. I froze graph coverage, conditioning on the coded message, selection after thinning, incorrect posterior odds and dependence on the decoder before reading the pin. The [previous obstruction](../information-dec20/i20-coins-subfeedback-mask.md) at `9f1465225` restricts pilot disclosure and guesses. The following proof permits arbitrary coding. It uses a fixed thinning parameter and a different family of hidden-bit tables.

## Choose the graphs before the simulator

Use $`k=\lceil(\log_2 n)/2\rceil`$, $`m=\lceil n^{4/3}\rceil`$ and $`a=\lfloor n/2-n^{2/3}\rfloor`$. An independent graph of $m$ iid uniform $k$-edges misses the requirement that every set of size at least $`3n/4`$ contain an edge with probability at most $`2^n\exp(-m(0.7)^k)`$. Indeed each sampling step within one edge succeeds conditionally with probability at least $`3/4-k/n`$. The exponent power $`4/3+(\log_2 0.7)/2`$ exceeds $`1.05`$. For every fixed mask of size at least $a$, one edge avoids it with probability at most
```math
(1-a/n)^k\le 2^{-k}\exp(O(kn^{-1/3}))=O(n^{-1/2}).
```
Hence that mask meets every edge with probability at least $`p=\exp(-C n^{5/6})`$ for a suitable constant $C$. Sample $`N=\lceil 2n/p\rceil`$ independent graphs. Union bounds for the two failures cost at most $`N2^n\exp(-m(0.7)^k)+2^n e^{-2n}=o(1)`$. To require distinct edges within each graph, condition each graph on this property. Conditioned on all edges meeting a fixed mask, the draws are uniform on at least half of the $`\binom nk`$ possibilities, so collisions have probability at most $`2m^2/\binom nk=o(1)`$. Conditioning on distinctness therefore preserves the lower bound with increased $C$ and at most doubles the first failure probability. Fix this list. Use the first index $`J(A)`$ whose edges are met by mask $A$, or zero on failure. The index costs $`O(n^{5/6})`$ bits. The zero case under fair reveals has vanishing probability by concentration.

## A single disclosure probability works for every code

Write $X$ for the fair input word, $U$ for independent shared randomness and $M$ for the message, of at most $`s=o(n)`$ bits. Alice may use private coins and hidden data. All these variables are independent of the true reveal mask. Include in $U$ any common prearranged randomness. Bob's remaining private tape is independent. Work with conditional probabilities of finite alphabets, ignoring null records.

For fixed $S$ let $`h(S)=H(X_S\mid U,M)`$ in bits. Draw independent Bernoulli reveals $B$ at probability $t$ and set $`D(t)=nt-\mathbb E h(B)`$. In the expectation polynomial one inclusion parameter at a time has slope $`h(S\cup\{i\})-h(S)`$ for the other realized sites $S$. Consequently
```math
D'(t)=\sum_i \mathbb E_{S\subseteq[n]\setminus\{i\}}\big[1-H(X_i\mid U,M,X_S)\big],\qquad D(1)=I(X;M\mid U)\le s+1.
```
Here each other site independently enters $S$ at rate $t$. The formula follows directly for randomized messages and arbitrary posterior support. Compare [Méasson et al., v1, sections II and IV](https://arxiv.org/pdf/cs/0410028v1#page=2) on the binary erasure area relation and channel derivatives. No code ensemble hypothesis is needed. A coupling by common uniform thresholds shows that $`D'`$ is nonnegative and nondecreasing since conditioning reduces averaged entropy. Thus
```math
D'(4/5)\le 5(D(1)-D(4/5))\le 5(s+1).
```
Fix $`t=4/5`$. Call a site in $B$ balanced if its posterior given $`U,M,B`$ and every other bit of $B$ is in $`[1/4,3/4]`$. The expected number of unbalanced members is at most $`tD'(t)/(1-h_2(1/4))=o(n)`$ by binary entropy. With high probability there are at least $`0.78n`$ balanced sites.

Retain sites of $B$ independently with probability $`5/8`$ to get precisely the true fair mask $A$. Before this thinning fix the data determining balance and a test list of at most $`n^2`$ nonzero indices given $`X,U,M`$. For each listed graph, greedily select $`\lfloor0.02n/k\rfloor`$ disjoint edges inside the balanced sites. More than $`0.75n`$ sites remain before each selection. Each edge survives entirely outside $A$ with probability $`(3/8)^k`$ independently within this packing. The expected count grows at least as a positive constant times
```math
n^{1+(\log_2(3/8))/2}/\log n,\qquad 1+(\log_2(3/8))/2\gt 1/4.
```
A binomial lower-tail estimate beats the list size with threshold $`d=\lfloor n^{1/5}\rfloor`$. Thus except with probability $`o(1)`$, reporting a mask with index in the list requires at least $d$ guesses on distinct balanced sites of $`B\setminus A`$. This union bound is conditional on the pre-thinning list. There is no claim that all $N$ graphs have many missed edges.

## Drop the list before scoring guesses

Now condition only on $`U,M,B,A,X_A`$ and Bob's private coins. All requested labels on $`B\setminus A`$ are fixed. Let $G$ be the event all of those guesses are correct and at least $d$ of them balanced. For each guessed site $i$ let $`E_i`$ denote a sole error there among those guesses. Conditional on all other bits of $B$, balance at $i$ is measurable and the remaining odds are exactly those defining balance. The masks are independent of the code and $`X_A`$ is already fixed by these other bits. If the other guesses are correct, a balanced site has probability of a correct guess at most three times its error probability. Summing back gives
```math
d\Pr(G)\le\sum_i\Pr(G,\ i\text{ balanced})\le 3\sum_i\Pr(E_i)\le 3(1-\Pr(G)).
```
This argument needs no balance condition at any other site on an erroneous word. Consequently success with all labels correct and an index in the list is at most $`3/(d+3)+o(1)`$, uniformly for message length bound $s$. The large packing event and the list condition were dropped before this calculation.

For a sharp finite example take four sites with $B$ full and $A$ empty. A message accepts zero surely, each singleton with probability $`1/3`$ and no other word. Given acceptance, all-zero guesses have success probability $`3/7`$ and all four bits are balanced at the successful word. Equality holds for $`d=4`$. If membership of the output index in the list is equivalent to $`X=0`$, conditioning on membership changes the probability to one. This would invalidate the odds argument.

For joint replacement append Alice's synthetic feedback to $M$ and take the singleton list for its nonzero value. This still uses $`o(n)`$ bits. The true law has a matching nonzero reported index and correct labels with probability tending to one. The simulation has vanishing probability of this same event. The resulting TV tends to one.

## A separate proof for the global report bit

Give Alice an additional independent fair word $W$ hidden from Bob. One may take $`g_j(W)=v_j\cdot W`$ over the binary field for nonzero indices, with $`g_0=0`$. Fix the rows $`v_j`$ so every $n$ distinct indices have rank at least $`n/2`$. Indeed for $`r=\lfloor n/2\rfloor`$, any $n$ rows of rank at most $r$ are spanned by some $r$ of those rows. For iid uniform rows, condition on any such candidate spanning subset. The probability all others belong to its span is at most $`2^{-(n-r)^2}`$. A union bound costs
```math
N^n 2^n 2^{-(n-r)^2}=o(1)
```
since $`n\log_2 N=O(n^{11/6})`$. This fixes a single sequence of tables before any codes are chosen.

For fixed $`0\lt\epsilon\lt1/2`$, list the indices whose best prediction given $`X,U,M`$ succeeds with probability above $`1/2+\epsilon`$. In a record with at least $n$ such indices, choose at least $`n/2`$ independent rows and extend them to a basis. By invertibility and entropy subadditivity the posterior law $`\mu`$ of $W$ there satisfies
```math
n-H(\mu)\ge(n/2)(1-h_2(1/2+\epsilon)).
```
The mean deficit is $`I(W;M\mid X,U)\le s+1`$. Thus those records are negligible. Empty the list there. Further conditioning on Bob's true mask and private tape fixes his output and leaves this posterior unchanged since the true labels are determined by $X$ and the mask. On the list correct labels already have vanishing probability. Off the list at ordinary records the reported parity matches the corresponding nonzero index bit with probability at most $`1/2+\epsilon`$. This argument is pointwise in the selected report and allows arbitrary seed size. Let length grow before sending $`\epsilon`$ to zero.

I also checked the pin's original unconstrained tables. For each proposed list of $n$ distinct indices with predictions, the binomial failure bound there has log at most $`(1-\epsilon^2 n)\lceil 2^n\exp(-\epsilon^2 n)\rceil`$. It dominates the log list count $`O(n^{11/6})`$ uniformly in the given grid. Given $`X,U`$, messages below probability $`\exp(-\epsilon^2n/2)`$ cost at most $`2^{s+1}\exp(-\epsilon^2n/2)`$ total probability. Otherwise posterior inflation is at most $`\exp(\epsilon^2 n/2)`$ even for a randomized encoder. This proves the same short-list conclusion with bias threshold $`2\epsilon`$ for those tables.

In the target, the reported erasure word is fair with correct labels, and the extra word is uniform given the parity required by its reported index and $W$. Hence correct labels, nonzero index and parity hold with probability tending to one. The preceding comparison gives the TV lower bound $`1/2-o(1)`$. Copying the true observation and appending uniform independent bits attains exactly $`1/2`$. Initial feedback of the index lets Alice respond with just the required bit, giving exact simulation without seed. Deleting even one extra bit erases the constraint, so every proper site projection of every row agrees with the product control. The full-row density is zero or two relative to that control and divergence is one bit. Reopen any application requiring full product rows, or joint scoring of actual observations. Neither follows here.

## Reproduction

[Python](j20-check-thinning.py) checks 700 conditional decoder cases with four equality cases, the derivative against information, and all 65,535 nonempty flat posteriors on four bits with 2,824 long lists and 36,960 individual threshold ties. Only entropies and the derivative use floating point. [Lean](j20-check-thinning.lean) checks the sole-error summation and independent-row entropy budget from explicit inequalities with standard axioms at trust zero. I replayed the parent checks including 31,592 weighted flips. The probabilistic and asymptotic steps remain hand proofs. No efficient construction or priority claim.

```sh
python3.13 -B metrics/information-dec20b/j20-check-thinning.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-thinning.lean)
```
