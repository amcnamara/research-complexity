# Two banks force a growing excess

**A uniform $`d+O(g)`$ bound fails already at $`g=2`$.** At power-of-two lengths, every successful strategy on either of the two printed families requires

```math
q\ \ge\ d+\Omega(g+\log_2 d).
```

This holds even for unlimited control computation. No fixed choice of two roles, advance choice of bank or restriction on persistence of partial information after failed transfers is needed. The result rules out the proposed additive cost. The order between this lower bound and the [known upper bound](https://github.com/amcnamara/research-complexity/blob/ebaafd5fbf727b0c1826ffba69b981c18f443b1a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-union-budget/refinement.md#calls-and-shared-implementation) remains open.

## Experiment and budgets

Use the [compact prints](https://github.com/amcnamara/research-complexity/blob/d757f281e79486b7ba673a3d9b5316c8f6c2b38c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-printed-ambiguity/compact.md) or [signed clocks](https://github.com/amcnamara/research-complexity/blob/d757f281e79486b7ba673a3d9b5316c8f6c2b38c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-printed-ambiguity/colour.md). Each has a public internal first successor of the source and exactly three other endpoints. Their tags distinguish the roles. Supply a common colour. Conditional on it the three private words are independent and arbitrary, each determining its entire endpoint including auxiliary fields. Put

```math
L=n^2,\qquad
a=\begin{cases}n&\text{compact},\\[0pt]n-1&\text{signed clocks},\end{cases}
\qquad d=a-\lfloor\log_2 L\rfloor,\qquad
p=d+1-g,\qquad 2\le g=o(d).
```

Each private word has $a$ free bits. The clock has $n$ raw digits with prescribed parity. Take sufficiently large admissible lengths. Charge a union of at most $`2\ell p`$ available print positions and at most $`\ell p`$ inspected on each execution, counting setup, control, every print dependency of a label, decoding and output. Allow arbitrary interleaving and reuse. Each of at most $q$ calls specifies a Boolean function of one full endpoint. A reply must hold at some endpoint, which can change on every fresh function. Identical functions receive the same answer. The deterministic strategy must hit a true endpoint within $L$ ideal name trials including outputs, on every print and every legal total rule.

As in [the arbitrary-subset bound](https://github.com/amcnamara/research-complexity/blob/ebaafd5fbf727b0c1826ffba69b981c18f443b1a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-union-budget/banks.md#lower-bound-for-arbitrary-subsets), answer the first $`\ell-1`$ distinct probes in each separate variable address suffix by zeros. At the final new probe give its raw digit, so parity is correct. Replay physical reads and fill unfinished suffixes at the end. All other positions are public. This simulation needs at most $p$ raw digits per execution. Let $`h_i`$ count entire suffixes for role $i$ in the union, capped at $p$. Then $`\sum_i h_i\le 2p`$. The majority argument there gives

```math
q\ge 3d-2-\sum_i h_i\ge d+2g-4.
\qquad (1)
```

Indeed if $q$ were smaller, allocate at most $`d-1-h_i`$ fresh answers to each role. Keep a larger half of its remaining words per assigned reply or direct digit and replay repeats. Each role retains more than $L$ words, allowing all attempts to miss.

Throughout, follow the continuation that rejects each attempt, recording every candidate. Truncate at termination, undefined behavior, a budget limit or departure from the available positions. Even if the budgets are only promised on legal executions, a completion missing every recorded trial and supporting every recorded answer would realize this prefix. Termination would then be incorrect, or the strategy could not continue legally. A legal prefix rule extends by assigning any witnessed value on other functions. Thus artificial paths and empty slots after stopping are safe for the lower bound.

## Freeze the least accessible role

Write $`s=q-d\ge0`$, $`h=\min_i h_i`$ and $`\rho=1-L2^{p-a}\gt0`$. Call a role of minimum cap $A$ and the other roles $B,C$. Since $`h\le 2p/3\lt p`$, the cap for $A$ counts **every** complete suffix in its union. Fix all their raw digits to a compatible vector with a largest preimage. This leaves a set of $`M\ge2^{a-h}`$ possible words. Every direct probe of $A$ is now predictable from the read history. This includes clock digits dependent through parity. In either remaining role, prescribing $u$ observed digits consistently leaves at least $`2^{a-u}`$ words, since all the constraints are affine.

Draw $X$ uniformly from the remaining set for $A$, and draw $U,V$ independently and uniformly from the two full helper word sets for $B,C$. On a baseline traversal let $A$ witness every fresh reply. Use only **first occurrences** as answer slots. Repeats replay the original reply even if they occur later in another phase. Pad to $q$ slots with formal zeros that impose no constraint. Use the initial state as boundary zero and the instant just after slot $k$ as boundary $k$. Reads and trials before the next fresh answer can be included in that next slot. Finish any trailing computation as well.

Two conditional counts will be used.

1. Fix $U,V$. For each $k$ the first $k$ replies determine the history to that boundary, since all direct reads are then determined. With probability at least $`3/4`$, the set of possible $A$ words giving that baseline prefix has size at least $`M2^{-k-2}`$. At most $`2^k`$ prefixes each having fewer words could be small.
2. Fix $X$ and the history up to any instant on this traversal. Then $U,V$ are independent and uniform on their respective sets compatible with the direct digits, called their fibers below. The labels and rejected trials impose no further tests on them. This follows inductively even when the indices and roles of the next probes depend on earlier reads.

## Every interval must allow changes

Just before real slot $j$ is answered, condition as in count 2. Let $`r_{Bj},r_{Cj}`$ be the fractions of the two fibers giving the **opposite** of the impending baseline answer on the current function. Put $`m_j=\min(r_{Bj},r_{Cj})`$. Assign the slot to a minimizing helper, breaking ties deterministically. This chooses the helper most likely to support the baseline bit. Use zero fractions for padding. Let $J$ consist of the real slots where the two actual helpers both give the opposite bit. By conditional independence,

```math
\mathbb E |J|=\sum_j\mathbb E[r_{Bj}r_{Cj}]
                 \ge\sum_j\mathbb E[m_j^2].
\qquad (2)
```

Take any $t$ consecutive slots after a fixed boundary $k$, where

```math
t=s+h+4\le q.
```

The inequality holds for large $d$ by $`h\le2p/3`$. For each assigned slot in this interval measure the fraction of its chosen helper **at the end of the interval** that fails to support that same baseline answer. Call this $`\widehat m_j`$ and put it equal to zero for padding. The choice and function are fixed before the reply at $j$. Both fractions are conditional probabilities of the same event on the actual chosen helper, using first the earlier and then the later history with $X$ fixed. Hence $`\mathbb E\widehat m_j=\mathbb E m_j`$. Taking the minimum again at the end would invalidate this reasoning.

Suppose the large prefix event of count 1 holds at $k$ and $`\sum_{j=k+1}^{k+t}\widehat m_j\lt\rho`$. Rebuild the path as follows.

* Keep the large prefix set for $A$. Impose **none** of the fresh answers in the interval on this set. In each helper's end fiber keep the words supporting every interval reply assigned to that helper. By the union bound more than a $`1-\rho`$ fraction of each fiber survives. Every earlier label can still be witnessed by $A$. These choices reproduce all observed digits, hence the precise functions, replies and provisional rejections through the interval.
* Continue adversarially. Each remaining fresh reply keeps a larger half in $A$. Each new direct helper digit keeps a larger half in its own set. The $A$ digits are fixed. All repeats keep their previous witnesses, including repeats of the interval functions.

At the end the number of available words in $A$ is at least

```math
M2^{-k-2-(q-k-t)}
  \ge 2^{a-h-q+t-2}=2^{a-d+2}\gt L.
```

Each helper retains more than $`(1-\rho)2^{a-p}=L`$ words, counting its digits both before and after the interval. Pick an untried word in each role and complete the print. This realizes a failure. In particular, a correct strategy cannot have the assumed small sum on the large prefix event.

Thus each interval has $`\sum_j\mathbb E m_j\ge3\rho/4`$. Cauchy–Schwarz gives $`\sum_j\mathbb E m_j^2\ge9\rho^2/(16t)`$ within it. Use $`\lfloor q/t\rfloor\ge q/(2t)`$ disjoint intervals in (2) to obtain

```math
\mathbb E |J|\ge\frac{9\rho^2 q}{32t^2}.
\qquad (3)
```

## Count paths with one changed reply

For $`j\in J`$ reverse the fresh answer at $j$. Replay it on every repetition. Use $X$ again for all subsequent fresh functions, however much the actual questions, probes and lists change. The path agrees with the baseline up to the change. Both actual helpers support the reversed answer.

**Either the list hits $X$ or it hits both $U,V$.** Otherwise keep a missed helper as witness of the change and replace the other by an untried word from its final direct fiber. This is possible since $`2^{a-p}\gt L`$. The unchanged fresh replies are all supported by $X$. The resulting print and rule realize a failure. This is the reason for requiring two possible witnesses at the changed slot.

For fixed $U,V$ each padded string of $q$ replies determines a unique traversal and list. Charge every pair $`(X,j)`$ hitting $X$ to its changed string and listed word $X$. This is injective. Given $X$ and the string, $j$ is the first position differing from the baseline for $X$. There are at most $`2^q L`$ places. After averaging, the expected number of such changes is at most $`2^q L/M`$.

For fixed $X,j$, run the changed simulation **without checking eligibility**. Force the reversal if the slot is real. Replies are still determined by $X$ and the past alone. Conditioned on a leaf including read results, the two helper fibers are therefore independent as in count 2. If $u,v$ digits were seen in the two roles, the probability the list hits both is at most $`L^2 2^{u+v-2a}\le L^2 2^{p-2a}`$. Dropping the eligibility event before this estimate avoids conditioning the helpers on the change. Summing gives

```math
\frac{9\rho^2 q}{32(s+h+4)^2}
 \le \mathbb E |J|
 \le \frac{2^q L}{M}+q L^2 2^{p-2a}
 \le 2^{s+h+1}+q2^{1-d}.
\qquad (4)
```

Here $`L\lt2^{a-d+1}`$ and $`p\le d-1`$. The simultaneous hit term uses the **total** execution cap even when the strategy defers the choice of which role to read until after the change.

## Arbitrary layouts

If $`\rho\ge1/2`$, (4) implies

```math
s+h\ge\log_2 d-2\log_2\log_2 d-O(1).
\qquad (5)
```

Indeed if $`s+h\lt\log_2 d`$, substitute $`t\le\log_2 d+4`$ and $`d\le q\le d+\log_2 d`$ into (4). Otherwise (5) already holds. With no complete suffix in the third role this gives the leading logarithmic coefficient one directly.

For an unrestricted union use the [role distribution estimate](https://github.com/amcnamara/research-complexity/blob/ebaafd5fbf727b0c1826ffba69b981c18f443b1a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-union-budget/rigidity.md#bounding-a-moment-instead-of-a-typical-path). Here are the details of its application with the tighter path cap. Order $`\delta_i=d-h_i`$ decreasingly, so $`h=h_1`$. Draw the witnessing role independently at each fresh function with weights $`w_i`$, replaying repeats. If $`H_i`$ is a hit in role $i$, the cited moment estimate gives

```math
\Pr(H_i)\le\big(L2^{h_i-a+qK(w_i)}\big)^{1/9},
\qquad K(w)=w-\tfrac15\min(w,1-w).
```

It counts one likelihood factor two per new observed target digit, at most $`h_i`$ here. For weight zero the direct estimate is $`\Pr(H_i)\le L2^{h_i-a}\le1-\rho`$. These estimates use the full independent word sets before freezing $A$. They are a separate experiment on the same strategy.

Keep the largest two deficits and also the third if $`6\delta_3\ge\delta_2`$. Give the kept ones weights proportional to their deficits. Write $D$ for the kept sum and $E$ for the omitted deficit or zero. Then $`D+E\ge d`$ by the union cap. For each kept role,

```math
qK(w_i)
 \le \delta_i-\tfrac15\min(\delta_i,D-\delta_i)+s+E
 \le \delta_i-\delta_2/30+s .
```

With three roles the minimum is at least $`\delta_2/6`$. With two it is $`\delta_2`$ and $`E\lt\delta_2/6`$. If $`\delta_2\gt30(1+s+9\log_2(3/\rho))`$, each kept role has hit probability less than $`\rho/3`$. Even including the possible omitted role the sum is below one, contradicting success. Since $`h_2+h_3\ge2d-2\delta_2`$, we conclude

```math
h\le 2\delta_2-2(g-1)\le60(1+s+9\log_2(3/\rho)).
\qquad (6)
```

Combining (5) and (6) yields $`61s\ge\log_2 d-2\log_2\log_2 d-O(1)`$ for $`\rho\ge1/2`$. Together with (1) this proves the assertion. All signed clocks and compact powers of two have $`L=2^{a-d}`$ and $`\rho\ge1/2`$. For $`g\ge3`$ even the remaining compact lengths satisfy that slack condition. For $`g=2`$ at other compact lengths (4) and (6) retain their dependence on $`\rho`$. The power-of-two subsequence alone precludes a uniform additive constant.
