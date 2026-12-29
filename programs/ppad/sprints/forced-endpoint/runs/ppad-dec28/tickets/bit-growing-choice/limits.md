# Where the logarithm matters

The [unrestricted transfer](transfer.md) uses only legal Boolean label replies to form its list of trials, followed by actual word verification. Here is an order-sharp threshold for that **restricted observation method**. It works on a family of explicit locality-two prints. The shared gates of an arbitrary circuit can bypass this lower bound.

## Model

An unknown print in a public family has answer set $E$. A Boolean label query specifies any function of a vertex and receives any bit occurring among its values on $E$. On a nonconstant image either reply is allowed. Repetitions may be required to agree. A word test gives only membership in $E$. Charge at most $Q$ Boolean queries and $L\ge1$ tests including any final guesses, in the worst case. A positive test may end the computation. A further budget $b$ permits arbitrary Boolean questions about the **print itself**, one reply bit at a time. These can be adaptive, including arbitrary joint functions of all printed bits. Set $b=0$ for the pure label comparison. Width-dependent advice and computation are free here, independent of the hidden row. The goal is always to hit a true word. Correctness is deterministic and exact.

For a fixed schedule there is a common stock of at most $Q$ label functions selected before observations. For adaptive schedules labels can also depend on all the previous replies. The observation model is the [Boolean selection model](../bit-selection/observations.md#which-queries-are-free) with a finite price on label calls. Gate counts in the forward comparison charge all work required to realize the observations and use them.

## Many independent choices on a short print

For any power of two $g\ge1$ and $\ell\ge1$ put $d=\log_2 g$. There are prints of width

```math
m_0=(g+1)\ell+d+3g+1
```

with $t=2g+1$ answers drawn independently, one from each of $t$ fixed disjoint classes of size $2^\ell$. Also one can enable just a subset of the $g$ pairs. All answers are red. The short source path is deliberate.

Use colour $c$, tag $a$, phase $p$, a base bank $z$ of $\ell$ bits, a $d$-bit address $i$, a full binary tree with the tag as root and $2g-2$ other bits, $g$ guards, and $g$ banks of $\ell$ bits. Write $u$ for all nonroot tree bits and guards, and $Y_j$ for bank $j$. Use $h_j$ for the old leaf bit at address $j$, where at $g=1$ the sole leaf is the root. The parameters are $\ell$-bit strings $`v_*`$ and $v_{j,0},v_{j,1}$, and fixed enable flags.

Let $G(a,i,u)$ update each child to its old parent AND the literal saying the address takes this branch at this level. At enabled addresses the guard updates to zero. At disabled addresses guard $q_j$ updates to $h_j\land\neg q_j$. Define the two proposals in the displayed coordinate order, with scalar multiplication of a word meaning bitwise masking.

```math
\begin{aligned}
S&=(1,a,1,(\neg a)v_*,i,G(a,i,u),(h_j v_{j,1})_j),\\[0pt]
P&=(a,a,0,0^\ell,ai,au,(h_j v_{j,0})_j).
\end{aligned}
```

All right hand sides use old coordinates. Each component depends on at most two named inputs. In the fixed-width [print](transfer.md#domains-prices-and-the-width-change), the bits of each hidden string set one entry per unary table, with fixed names. Keep the literal argument even for a zero entry. All other fields including padding count in $N_2(m_0)$. The source has $P(s)=s$ and $S(s)$ has just the red bit, phase one and $`v_*`$ in its base bank.

**Edge check.** At a mutual tail $P(S(x))=x$ forces $c=a$, $p=0$, $z=0$. If $a=0$ it forces $i,u$ zero. Then the updated leaves are zero, so every $Y_j$ is also zero. This gives exactly $s$, with head as stated. If $a=1$ it forces $u=G(1,i,u)$. The tree is forced by the address in order of depth, with exactly one active leaf. A disabled active leaf has no consistent guard. An enabled one gives unique all-zero guards, even at all other leaves. Thus the bank at the selected address equals $v_{i,0}$ and all others vanish. This tail maps to the same red address with phase one and bank $v_{i,1}$. These edges are disjoint and account for every incidence. In particular, the parameter string affecting **one** answer is absent from every other answer. With every pair enabled there are $t$ independent choices as claimed. Appending zero output coordinates permits all larger widths without changing them.

**Different counts.** At $g=4,\ell=1$, take these settings. All entries of unmentioned banks are zero.

| Row | Enabled addresses | Base data | Pair at address zero, tail then head | Count |
| --- | --- | --- | --- | --- |
| A | 0 | 0 | 00 | 3 |
| B | 0, 1 | 0 | 11 | 5 |
| C | 0, 2, 3 | 1 | 01 | 7 |

A and B share the base head, A and C share the zero-address tail, and B and C share the zero-address head. No vertex is shared by all three. For every Boolean label take the majority of its values on those three shared vertices. Each row contains two of the three, so this one rule is legal for all rows, even with adaptive questions. This realizes the [pairwise-intersection criterion](../bit-joint-answers/rule.md#which-promise-and-which-functions) with distinct counts on actual tables. It precludes recovering the count or a single guaranteed word from label replies alone. The upper bound uses verification of a list.

## Two finite inequalities

With every pair enabled, choose each hidden string uniformly and independently. Let $p_j$ denote the fraction of ones of a given label in class $j$, now indexing all $t$ classes including the base. The probabilities that the label is forced one and forced zero are $p=\prod_j p_j$ and $z=\prod_j(1-p_j)$. Hence $pz\le4^{-t}$. A fixed word has probability at most $2^{-\ell}$ of occurring.

**Adaptive calls.** Necessarily

```math
2^b\left(Q\,2^{-t}+L\,2^{-\ell}\right)\ge1.
\qquad (3)
```

Reply to each label by a fixed bit with probability of being illegal at most $\min(p,z)\le2^{-t}$, breaking ties consistently. Consider the tree with that rule, only negative word replies, and both branches of each side observation. Truncate impossible histories at the stated budgets. It has at most $2^b$ terminal paths. On each such path, the union bound for an illegal label or a hit gives at most $`Q\,2^{-t}+L\,2^{-\ell}`$ under the original distribution. There is no conditioning on the true side bits. If (3) fails, some print avoids every bad event on every retained path. Following its actual side answers then produces a failure with legal labels. This reasoning includes side bits that are expensive to compute and a fixed choice across repeated labels.

**Fixed stock of labels.** Put $D=2^b L+1$. Necessarily

```math
\binom D2\left(2Q\,4^{-t}+t\,2^{-\ell}\right)\ge1.
\qquad (4)
```

Draw $D$ independent prints. For a fixed pair of them the probability of sharing any actual word is at most $`t\,2^{-\ell}`$. The probability that a given label forces opposite answers is $2pz\le2\cdot4^{-t}$. If (4) fails there exist $D$ disjoint answer sets with no opposite forced replies on any of the labels. Since replies are binary, each label then has a common admissible bit across **all** draws. Fix it. The same negative-test tree has at most $2^bL$ proposals across all paths. Each proposal can hit only one draw, so one draw is missed. This contradicts exactness. The argument allows the order of reading the fixed stock to depend on the transcript.

These bounds use a consistent mixed-reply rule. If a labelled-print realization needs distinct inputs for distinct original rows or labels, one can attach metadata bits $b_i$ by new coordinates with updates $S_i(y)=b_i y_i$, $P_i(y)=0$. Every incident vertex has these coordinates zero. The truth entries distinguish the printouts without changing the answers. On this family the strings and an index into a polynomial fixed stock cost $O(m+\log(Q+1))$ extra coordinates. Thus a single total extension can supply the chosen common replies on those marked calls. A decoder that sees or uses the original metadata directly is outside the label-only hypothesis.

## Scale and limitations

For $b=0$ and polynomial $L$ with $\ell$ growing faster than $\log m$, equations (3) and (4) force respectively $(1-o(1))2^t$ adaptive calls and $\Omega(4^t/(L+1)^2)$ fixed calls. When $r(m)/\log(m+1)$ is unbounded, on an appropriate subsequence take $g$ the largest power of two with $2g+1\le\min(r(m),\lfloor\sqrt m\rfloor)$ and $\ell=\lfloor\sqrt m/4\rfloor$. Then $m_0\le m$ eventually, and $t/\log m$ is unbounded along a further subsequence. Hence no polynomial-size label-and-test comparison of this form works throughout that cap. The same conclusion holds with $b=O(\log m)$. With $t,\ell=\Theta(\sqrt m)$ and polynomial $Q,L$, (3) even requires $\Omega(\sqrt m)$ side bits. Reading the $\ell$ variable base truth entries attains this order on these prints.

The exponential term of (4) has an informational converse up to polynomial factors. For a universe of $m$-bit vertices and cap $R$, a family of $O(mR4^R)$ fixed Boolean labels can separate any two disjoint nonempty sets of size at most $R$ by opposite constants. For one label, first map by a random binary matrix into a power-of-two range of size between $4R^2$ and $8R^2$. The union bound gives probability at least one half that the at most $2R$ specified vertices have distinct images. Then an independent fair truth table separates with conditional probability at least $2^{1-2R}$. Take a union bound over at most $2^{2mR}$ ordered pairs of sets, padding by repetitions. The resulting labels have descriptions of $O(m\log(R+1)+R^2)$ bits each and circuits polynomial in that length. For a received transcript, take any compatible set of size at most $R$. The true set is compatible and cannot be disjoint from this one. Testing its at most $R$ words suffices. **Selecting that compatible set is an unpriced computation here**, potentially involving $2^{mR}$ possibilities. The [circuit proof](transfer.md#the-sign-identity) pays for forming a list, at a larger exponential constant in its copy bound.

At constant three the [earlier linear comparison](../bit-three-prefixes/unrestricted.md) is quantitatively better than using (1). With no cap, [the earlier product example](../bit-selection/observations.md#a-two-local-realization) even forces exponentially many word trials with unlimited Boolean labels and no side bits. The present independent-bank family locates the finite-query obstruction already just above logarithmic caps. On this family an unrestricted circuit can take $S(s)$ from the original tables. It is always an answer and the colour is constant. Arbitrary sharing or redesign can exploit that fact. Neither these label lower bounds nor the failure of the chosen padding on irregular schedules establishes a separation between unrestricted circuit sizes.
