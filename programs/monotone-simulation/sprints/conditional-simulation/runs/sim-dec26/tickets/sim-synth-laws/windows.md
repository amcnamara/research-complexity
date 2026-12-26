# Moving weight windows for alternating laws

**Claim.** Let $F$ be any nonconstant bit on $n$ inputs. In the alternating-law criterion for its scalar rank, one can restrict each law to a moving interval of $`O(n/\log n)`$ weights. One keeps any prescribed constant fraction of the pairs and any inverse-polynomial accuracy at a requested polynomial test price, given hardness at a sufficiently large fixed polynomial price. The implied exponents do not depend on the input length or the list. No ordinary size bound is needed. On native HALF-CLIQUE the laws can also be invariant under vertex permutations.

There is a circuit version. It suffices to give the rank implications separately for each of a polynomial number of schedules, with uniform polynomial cost. The choices need not agree between schedules. A direct combination gives a single global rank, with the loss in the number of pairs going in the other direction. The proof handles **one shared law per interior position**, even if it must use a subset of a previously supplied support.

## Positive tests and implications

Use nonuniform binary AND and OR with unrestricted sharing and depth, free wires and constants. Size counts gates. Positive means zero NOTs. Whenever a signed circuit is discussed, count every unary NOT, even on an input. The final scalar answer is one bit.

Write $`m=2K`$ with $`K\ge1`$. The positions are $`0,\ldots,m-1`$. Let $`X_i`$ be arbitrary allowed sets of words. In the application they consist of yes words at even positions and no words at odd positions. A list $P$ consists of one probability law $`P_i`$ supported on each $`X_i`$. Its gap at price $s$ is

```math
d_s(P)=\max_{\substack{1\le i\lt m\\ G\text{ positive},\ |G|\le s}}
\left(\mathbb E_{P_{i-1}}G-\mathbb E_{P_i}G\right).
\qquad (1)
```

An implication chain consists of positive tests $`C_0,\ldots,C_m`$ with constant endpoints and the following property.

```math
C_0=1,\qquad C_m=0,\qquad C_i(x)\le C_{i+1}(x)\quad(x\in X_i).
\qquad (2)
```

Here the price of a chain is the largest individual circuit size. Multiplication by $`m-1`$ suffices for the joint price. Two facts extend the [alternation argument at 01c32161b](https://github.com/amcnamara/research-complexity/blob/01c32161baa7157015daa8db9f5464d6f91a59ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md) to arbitrary position domains.

1. A chain at price $s$ forces $`d_s(P)\ge1/(m-1)`$ for every list. Sum the drops of $`C_i`$ on link $i$. The sum is one plus the sum over positions of $`\mathbb E_{P_i}(C_{i+1}-C_i)`$. The two expectations at a position use the same law.
2. If every list has $`d_s(P)\ge1/b`$, $`b\ge1`$, there is a chain at price at most

```math
R=\lceil 8(nm+1)b^2\rceil,\qquad U=Rs+2R^2 .
\qquad (3)
```

For an empty domain one can switch directly from constant one to constant zero at that position. Otherwise apply finite minimax to rows in $`\prod_i X_i`$ and columns $`(i,G)`$ evaluated by the drop on link $i$. Payoffs use only the marginals, and all lists are realized by product laws. A column mixture gets payoff at least $`1/b`$ on every row. For $R$ independent samples the probability of nonpositive total on some row is at most $`2^{nm}\exp(-R/(2b^2))\lt1`$ by Hoeffding for payoffs in $`[-1,1]`$. Fix one list. Let $`H_i`$ count accepting votes assigned to link $i$, with $`H_0=H_m=0`$. Let $`a_i`$ be the minimum of $`H_{i+1}-H_i`$ on $`X_i`$. Since positions can be chosen independently, $`\sum_i a_i\gt0`$. Set $`C_j=[H_j\ge\sum_{i\lt j}a_i]`$. These have the desired endpoints and implications. Counting $l$ positive votes by all prefix thresholds costs at most $`2l^2`$ gates. Thresholds outside the count range are constants. All votes and counts together fit (3).

On the full alternating domains, (2) recovers a scalar rank. For each word let $`j(x)`$ be the index just before the first zero test. Failure at position $j$ is forbidden on $`X_j`$, so $`j=2r+F`$ for $`0\le r=\lfloor j/2\rfloor\lt K`$. Every comparison $`[j\ge i]`$ is the AND of the prefix through $i$. This costs at most $m$ further gates and gives all comparisons of one rank even if the original tests are not nested. Conversely such comparisons themselves satisfy (2).

## Gluing at a shared position

Split $`X_j`$ into several options covering it, keeping **all other domains identical**. Suppose each child $u$ supplies a chain $`C^u`$. Use

```math
C_i=\bigwedge_u C^u_i\quad(i\le j),\qquad
C_i=\bigvee_u C^u_i\quad(i\gt j).
\qquad (4)
```

Strictly before the split use the implications of all children. Strictly afterward an accepting child keeps accepting. At $j$ each word belongs to at least one child and the incoming AND guarantees that child's acceptance. This proves (2). In a tree of $L$ leaves, each combined test costs at most the sum of its leaf costs plus $`L-1`$ gates. The same physical position sees both judgements. No split of the underlying law on just one of its links has been assumed.

Two more operations will be useful.

* If all words at position $i$ have weight at least $a$ and all at a later position $j$ have weight below $a$, use the threshold at $a$ for $`C_{i+1},\ldots,C_j`$, constant one before and zero after. The price is at most $`2n^2`$.
* Omit arbitrary positions and solve the remaining domains in order. A chain on them extends to the original sequence by repeating the current test across each omitted position. Formally use $`C_{p(i)}`$ at boundary $i$, with $`p(i)`$ the number of retained positions strictly before $i$. No additional gates are needed. Omitting whole consecutive yes/no pairs preserves the alternation.

## A polynomial number of schedules

Partition weights $`0,\ldots,n`$ into $B$ consecutive bins as evenly as possible. Let $`0\lt\rho\lt1`$, and put

```math
q=\max(1,\lceil 2(B-1)/\rho\rceil).
```

For $`K\ge q`$ split the $K$ consecutive pairs into $q$ consecutive chunks of sizes differing by at most one. Anchor the first position of every chunk and the last position of the entire list. Thus $`a=q+1`$ positions are anchors. For $`K\lt q`$ anchor **every** position, $`a=2K`$.

Split the anchors one at a time, in order. At each one split by bin, grouping all bins strictly below the preceding anchor bin into one immediate threshold failure. The remaining anchor labels are nondecreasing. Thus there are at most $`M=\binom{B+a-1}a`$ complete schedules, and at most $`aM`$ immediately failing leaves since every nondecreasing prefix has a nondecreasing extension. One can use formal labels even for empty domains.

For long lists, between each pair of consecutive anchors restrict every interior position to bins between the two anchor labels inclusive. Split off values below and above this range separately. Each rejected option has a threshold failure with one of the anchors. Only the in-range branch continues, giving at most $`2m`$ additional leaves per schedule. Now omit chunks whose successive anchor labels differ. Every retained pair lies in a **single common bin for the entire chunk**. The number of omitted pairs is at most

```math
(B-1)\lceil K/q\rceil\le 2(B-1)K/q\le\rho K .
```

Short lists have no omissions, and their two members of a pair may have different bins. The remaining bin labels in either case are nondecreasing. The bound for the entire tree is

```math
L=(a+1+2m)\binom{B+a-1}a .
\qquad (5)
```

**Finite transfer.** If there is a list on the original domains at price $S$ with $`d_S\lt1/(m-1)`$, where

```math
S\ge L\left(1+\max(2n^2,U)\right),
\qquad (6)
```

then some retained schedule admits a list with $`d_s\lt1/b`$, supported on the original domains at the retained positions and with at most $`\lceil(n+1)/B\rceil`$ weights per position. Otherwise use (3) in every retained schedule, reinsert the omitted positions, solve the threshold failures and glue by (4). The resulting chain contradicts (1)–(2). This replaces the laws. It does not assert that individually conditioning the original laws works.

**Quantifiers.** Let $`B=\lceil c\log_2 n\rceil`$ for any fixed $`c\gt0`$ and fix $`\rho`$. If $`m\le n^d`$, $`s\le n^A`$, $`b\le n^J`$ for fixed positive exponents, then $`a\le2q`$ and $`\binom{B+a-1}a\le2^{B+2q}`$. The right side of (6) is at most

```math
O_{c,\rho}\left(
 n^{d+c(1+4/\rho)+\max\{2,\ A+1+d+2J,\ 2+2d+4J\}}
\right).
\qquad (7)
```

Round the exponent up and add one to absorb the prefactor eventually. For $`b=\lceil n^J\rceil`$ only the prefactor changes. Thus we fix the input price exponent **before** asking for a hard list. Its length and a possible lower-bound coefficient may depend on that exponent. Asking for hardness at the same unadjusted price would go beyond (6). The constants can make the width coefficient arbitrarily small, separately for each requested exponent. One may also retain a $`1-o(1)`$ fraction by taking $`\rho=1/\log_2 n`$ and $`B=\lceil \log_2 n/\log_2\log_2 n\rceil`$. The sharper binomial in (5) is polynomial by $`\binom{B+a-1}{B-1}\le(\mathrm e(B+a-1)/(B-1))^{B-1}`$, giving width $`O(n\log\log n/\log n)`$.

For native HALF-CLIQUE take $`n=\binom v2`$. Under invariant domains, average each law over vertex permutations. A relabelled test has the same price, so (1) cannot increase. This preserves bins and labels. Invariance by itself allows arbitrary mixing across weights.

## The receiver can depend on the schedule

Here is a sufficient hypothesis for RANK that avoids the game conversion altogether. Use full alternating domains as the starting point. For **each** surviving schedule of $p$ retained pairs, suppose there are positive cuts $`E_0=1\ge E_1\ge\cdots\ge E_p=0`$ and guards with the following property at index $j$, $`0\le j\lt p`$. Only on $`E_j=1,E_{j+1}=0`$ require some enabled name at most the weight of each yes in position $`2j`$, and every enabled name at least the weight of each no in position $`2j+1`$. Use the retained numbering. The same cuts and guards must serve the schedule, but may change at a different leaf.

Assume ordinary size at most $`n^A`$ for this $F$ at the tested lengths. By [RANK pricing (4)](https://github.com/amcnamara/research-complexity/blob/cb736ab5cc9200e17e66eda2d403d9d80becb609/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-live/pricing.md#a-weight-is-enough), take $`D_l`$ equal to $F$ at weight $l$, zero below and one above. All these positive tests together cost $`2(n+1)n^A+O(n^3)`$. Indeed at equality the threshold for $l$ other ones gives an input's complement, and one can propagate both signs through the source. Clip using two full weight thresholds. Given enabled bits $`Z_{j,l}`$, form

```math
G_j=\bigvee_l(Z_{j,l}\land D_l),\qquad
C_{2j}=E_j,\qquad
C_{2j+1}=E_{j+1}\lor(E_j\land G_j),\qquad C_{2p}=0.
\qquad (8)
```

At the active rank $`G_j`$ is correct on these two promises, with ties paid by $`D_l`$. Outside it the even cuts agree and determine the odd cut. This gives (2) on that leaf. For $M'$ entries and joint gate price $T$ including the guards and even cuts, the whole leaf costs at most $`T+2M'+2p+2(n+1)n^A+O(n^3)`$. Repeated names may be used directly, paying each individual term. For conjunction guards include the sum of their lengths in $T$ as in [the cover model](https://github.com/amcnamara/research-complexity/blob/1473e916fc734dd69f5936e64c87bceb15641e0e/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/diagonal.md#model-and-same-length-price).

Write $U'$ for the uniform leaf bound. By (4)–(6) and prefix conjunction the price for all global comparisons is at most $`m L(1+\max(2n^2,U'))+m`$. This is a single global **scalar** rank with at most $K$ levels. Read out its answer by balanced bisection of the levels with one NOT per depth, masking the current node thresholds with their flags, then selecting the odd cut. This costs $`O(K)`$ binary gates and $`\lceil\log_2 K\rceil`$ unary NOTs. A common polynomial across schedules with $`K=o(n)`$ would give a growing saving. The construction transfers implication chains. It need not preserve the original guard identities. No such schedule-specific covers are deduced from ordinary size alone.

## Checks

From this directory run

```sh
python3 -B windows.py
~/.elan/bin/lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Windows.lean
```

[Lean](Windows.lean) checks binary gluing, extension by repeated tests across omitted positions and recovery of every prefix cut from the first failure. The three axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. [Finite replay](windows.py) checks 137,480 local rows. Reversing the roles of AND and OR fails 68,740 times. Using only one of them fails 21,554 times each. The code checks 36,093 schedules for 378 parameter choices, then three entire trees with 201, 1,835 and 6,329 leaves, recovering the correct parity and nondecreasing score on all five-bit words. Price, sampling, asymptotics, the positive realizations and the interpretation of the abstract chains are hand arguments.
