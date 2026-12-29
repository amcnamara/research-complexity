# Two helpers force a multiplicative logarithm

**No uniform $`d+O(g+\log d)`$ controller exists.** For every sequence of admissible power-of-two lengths with $`g\to\infty`$ and $`g=o(d)`$, any successful strategy requires

```math
q-d\ \ge\ (2-o(1))g\log_2(d/g).
\qquad (1)
```

In particular, take $`g=\lceil\log_2 d\rceil`$. The proposed excess would be logarithmic whereas (1) is quadratic in the logarithm. This lower bound allows arbitrary redesign, unlimited computation and storage, interleaved reads and trials and any pattern of sharing.

The adversary will switch from one role to **one helper at a time**. It chooses a rank among the disagreements in a segment, before knowing what functions will be asked. Different choices can alter all later functions and probes. We count the risk that the strategy hits a helper, then price the switch ranks on hits of the first role. No step asks that both helpers witness a switch.

## Model and earlier inputs

Use the [compact prints](https://github.com/amcnamara/research-complexity/blob/d757f281e79486b7ba673a3d9b5316c8f6c2b38c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-printed-ambiguity/compact.md) or [signed clocks](https://github.com/amcnamara/research-complexity/blob/d757f281e79486b7ba673a3d9b5316c8f6c2b38c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-printed-ambiguity/colour.md) on the agreement promise with the common colour supplied. Besides the public source there are exactly three tagged endpoints. Each entire vertex depends only on its own private word and public data. The words are independent and arbitrary of dimension $`a=n`$ or $`a=n-1`$ respectively. On a clock the last raw digit is determined by the parity condition. Put

```math
L=n^2,\qquad d=a-\lfloor\log_2 L\rfloor,\qquad
L=2^{a-d},\qquad p=d+1-g .
```

A deterministic controller must hit one genuine full name in at most $L$ ideal trials including outputs. Each call supplies one Boolean function on a vertex, with one bit returned that is attained at some endpoint. Witnesses can vary on fresh functions. Identical functions agree. Success is required for every agreeing print and every such total reply rule. Charge setup, label formation, decoding and every other print dependency within $`\ell p`$ reads per execution and $`2\ell p`$ available physical positions in the union over all branches.

Follow the [adverse digit simulation](https://github.com/amcnamara/research-complexity/blob/097b89491e4bc8ceb201ee816b1190a35d31e37a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-bank-excess/proof.md#experiment-and-budgets). The first $`\ell-1`$ distinct reads in a variable address suffix give zero and the final one gives the required raw digit. Cache repeats. Finish unused positions at the end. The other positions are public. The simulation handles duplicated numerical addresses in different physical positions and arbitrary fragments. Let $`h_i`$ be the number of entire variable suffixes available in role $i$, capped at $p$. At most $`h_i`$ direct binary digits of that role are needed on a path, and $`\sum_i h_i\le2p`$.

We may restrict to $`q=d+s`$ with $`0\le s=o(d)`$. The [majority bound](https://github.com/amcnamara/research-complexity/blob/097b89491e4bc8ceb201ee816b1190a35d31e37a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-bank-excess/proof.md#experiment-and-budgets) gives $`q\ge d+2g-4`$, and any violation of (1) along a subsequence has $`s=o(d)`$ since $`g\log(d/g)=o(d)`$. Name a least available role $A$ and write $`h=h_A`$. For the other roles $B,C$ set $`\delta_i=d-h_i`$. We use

```math
g-1\le\delta_i=o(d),\qquad
h\le\delta_B+\delta_C-2(g-1)=o(d).
\qquad (2)
```

The small deficits follow from the [role distribution estimate](https://github.com/amcnamara/research-complexity/blob/097b89491e4bc8ceb201ee816b1190a35d31e37a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-bank-excess/proof.md#arbitrary-layouts) with $`\rho=1-2^{1-g}\ge1/2`$. In that proof the second largest deficit is at most $`30(1+s+9\log_2(3/\rho))`$. The inequality for $h$ is the union cap.

Since $`h\le 2p/3\lt p`$, this minimum counts all available complete suffixes of $A$. Fix their raw digits to a compatible vector with a largest preimage. Draw the word $X$ of $A$ uniformly on that slice of size $`M\ge2^{a-h}`$. Draw the helper words $`U_B,U_C`$ independently and uniformly on their full spaces, independently of $X$. This is the [same freezing step](https://github.com/amcnamara/research-complexity/blob/097b89491e4bc8ceb201ee816b1190a35d31e37a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-bank-excess/proof.md#freeze-the-least-accessible-role) as in the single-change bound. It makes all direct reads in $A$ predictable from the read history.

Follow the continuation that provisionally rejects each trial and record all guesses. Stop at termination, an undefined continuation or a resource boundary. Index **only fresh functions** as slots, replaying all other answers. Pad the fresh slots to $q$ with formal zero replies and zero values in every role. Include trailing probes and guesses in the record. A simultaneous miss would realize the provisional rejections on a completed print with the recorded partial rule extended arbitrarily by witnessed values on other functions. Even if caps apply only to legal executions, such a miss would realize the prefix through truncation, contradicting correctness or the caps. Thus the probability of a hit in at least one role is one. The randomness below is only a counting device for this universal guarantee.

## Which replies change

Write $H$ for binary entropy in bits, with endpoint values zero. Choose constants $`0\lt\theta,\eta\lt1/2`$ and $`0\lt\alpha\lt1`$ satisfying

```math
\alpha\big(H(\eta)+\log_2(1/\theta)\big)\lt1 .
\qquad (3)
```

For $`i=B,C`$ put

```math
k_i=\lfloor\alpha\delta_i\rfloor,\quad
b_i=\lfloor q/(2k_i)\rfloor,\quad
m_i=\lfloor\theta b_i\rfloor,\quad
f_i=\lfloor\eta k_i\rfloor .
```

These are positive for sufficiently large lengths by (2) and $`g\to\infty`$. Assign the first $`k_B b_B`$ slots to $B$, the next $`k_C b_C`$ to $C$, in segments of $`b_i`$ slots each. Use $A$ elsewhere. Independently choose one uniform rank in $`\{1,\ldots,m_i\}`$ per segment, even if it will be unused. Call the vector for a helper its seed.

In an attempted segment, count the slots where the actual function values on $X$ and $`U_i`$ differ. At the chosen rank use the helper instead of $A$. All other fresh replies come from $A$. The switched bit is exactly the opposite of the $A$ value. If the chosen rank is never reached, call the segment missed. Once $`f_i`$ segments have been missed by that helper, stop attempting its remaining segments and use $A$ there. This stop affects only that helper. A repeated function always keeps its recorded answer, including a switched answer. No decisions or ranks are revealed to the controller.

For use below, the number of binary words of length $b$ with at most $`\lambda b`$ ones is at most $`2^{bH(\lambda)}`$ for $`0\le\lambda\le1/2`$. Under independent Bernoulli draws of parameter $\lambda$ each such word has probability at least $`2^{-bH(\lambda)}`$, with the zero case immediate.

## A hit of a helper

Let $`T_i`$ denote a hit of role $i$. Fix $X$, the other helper word and the other seed. Abbreviate this helper's parameters to $`k,b,m,f`$. Count all pairs of its word and seed giving $`T_i`$. Use the following code.

1. Store the set of missed segments. It has size at most $f$. This set determines all attempted segments, including the stop if its size is $f$. Hence it also determines which segments switched.
2. Store the direct digit replies of this helper padded to $`h_i`$ bits and the index of a successful trial in the list.
3. Store one symbol from $`\{1,\ldots,b\}`$ for each segment. At a switch store its **slot position within the segment**. At a miss or after stopping store the original unused rank, which fits since $`m\le b`$.

The code recovers the pair. Replay direct reads with the stored bits and the two fixed words. In this helper's segments flip the $A$ bit precisely at the indicated positions. No access to the unknown helper word is needed for this step. For the other helper follow its fixed seed on the reconstructed history. Every repeat and provisional trial is determined. The indicated successful guess gives the entire missing word by injectivity. With that word known, count disagreements up to each switch in its actual segment to recover its rank. Thus

```math
\Pr(T_i)
\le \frac{2^{k_i H(\eta)}2^{h_i}L\,b_i^{k_i}}{2^a m_i^{k_i}}
=2^{-\delta_i+k_i(H(\eta)+\log_2(b_i/m_i))}=o(1).
\qquad (4)
```

Here $`m_i/b_i\to\theta`$ and (3) gives strict slack. The estimate is uniform in the fixed values. The stop prevents an arbitrary set of late misses from requiring another bit per segment.

## Hits of the first role

Fix the two helper words. A string of $q$ replies now determines the entire traversal and list. In particular, at each slot the value the current helper would give is a deterministic prediction from the earlier replies. Its earlier probes, the function itself and which functions are repeats are all reconstructed this way.

**A stop is rare on a hit of $A$.** On each missed segment of helper $i$ the replies differ from that helper's predictions in fewer than $`m_i`$ slots. There was no switch, and reaching the chosen rank would have forced one. For any specified $`f_i`$ disjoint missed segments, encode the path by the prediction error bits on those segments and the ordinary replies elsewhere. Decode in order. The prediction may depend on the whole past, so long as it is known before the next bit. There are at most $`2^{b_i H(\theta)}`$ possible error strings per such segment. Each full string can hit at most $L$ first words. Taking a union over at most $`2^{k_i}`$ choices gives

```math
\Pr(T_A\ \text{and helper }i\text{ stops})
 \le 2^{s+h+k_i-f_i b_i(1-H(\theta))}=o(1).
\qquad (5)
```

Indeed $`s+h+k_i=o(d)`$ while $`f_i b_i/d\to\eta/2`$. This bound even allows every possible seed for each counted word.

**Without stops the ranks cost information.** On a hit of $A$ with neither helper stopped, store the $q$ replies and a successful trial index. These give $X$. In each segment any deviation of the fresh reply from the $A$ value is exactly a switch. Its rank is now known from the three words and the reconstructed questions. This also identifies the missed segments, since all were attempted. Store their ranks in order, padded to $`f_i`$ symbols for each helper. The code is injective on triples of the first word and the two seeds. Consequently

```math
\Pr(T_A\ \text{and neither stops})
 \le \frac{2^q L\,m_B^{f_B}m_C^{f_C}}{M m_B^{k_B}m_C^{k_C}}
 \le 2^{s+h-\sum_{i=B,C}(k_i-f_i)\log_2 m_i}.
\qquad (6)
```

The [two counting lemmas](Ranks.lean) for (4) and (6) recover different data. The helper code first recovers the hidden word from a trial using absolute switch positions. The first-role code uses the observed replies to identify those positions after recovering the first word. Neither step assumes that the controller knows which roles or positions switched.

## Taking the limit

By (4), (5) and guaranteed success, the event in (6) has probability $`1-o(1)`$. In particular

```math
s+h\ge\sum_{i=B,C}(k_i-f_i)\log_2 m_i-1.
```

Put $`W=\sum_{i=B,C}\delta_i\log_2(d/\delta_i)`$. For each helper $`\log_2 m_i=\log_2(d/\delta_i)+O(1)`$ and $`(k_i-f_i)/\delta_i\to\alpha(1-\eta)`$. By (2), both logarithms diverge and $`h\le\delta_B+\delta_C=o(W)`$. Hence

```math
\liminf\frac{s}{W}\ge\alpha(1-\eta).
```

First choose $\theta$ arbitrarily close to $`1/2`$ from below and $\eta$ arbitrarily close to zero from above. Condition (3) allows $\alpha$ arbitrarily close to one in this limit. The bound holds for each fixed admissible choice. Finally $`x\log_2(d/x)`$ is increasing up to $`d/e`$, and both deficits lie between $`g-1`$ and $`o(d)`$. Thus $`W\ge 2(g-1)\log_2(d/(g-1))`$, proving (1).

For bounded $`g\ge2`$, the [single-change proof](https://github.com/amcnamara/research-complexity/blob/097b89491e4bc8ceb201ee816b1190a35d31e37a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-bank-excess/proof.md#arbitrary-layouts) gives $`\Omega(\log d)`$ directly on these lengths. Equivalently one may relax both budgets to the case $`g=2`$. Together the bounds give a uniform $`\Omega(g\log(d/g))`$ excess for $`2\le g=o(d)`$. A sequence violating this order would have a subsequence on which $g$ stays bounded or tends to infinity.
