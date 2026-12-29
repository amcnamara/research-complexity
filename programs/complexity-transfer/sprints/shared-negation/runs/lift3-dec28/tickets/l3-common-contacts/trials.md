# Allowing skipped tasks and all fresh trials

**Candidate strengthening of the same obstruction.** A successful chain can be enlarged to include every assignment tried in every fresh task. On each of many orders a different physical NOT can be replaced by a particular earlier wire on this entire set, including both signs. There is a second bound for arbitrary choices outside minimization.

Use the [placement, ranks, tie rule, cost and positive decision](selector.md#one-placement-all-choices) already specified. The following variant fixes **one** implementation for all traversals at any prescribed integer allowance $0\le d=o(m)$ for skipped tasks. A skipped task stays at top. Keep $k,w,q,e,a,D$ of that construction. Thin $m$ by a further fixed factor if needed so

```math
 R=2^{k-3},\qquad Q=R/16,\qquad D+Q\le R.
```

This is possible since $\lfloor P/w\rfloor\le8R/9$ and $m=\Theta(R)$ with a freely small constant. Choose the least power of two $N\ge\max(k+1,4d+4)$. Thus $N=O(k+d)=o(m)$. Designate $N$ tasks as controls. Let $B$ be an upper bound on the rank change from varying **any** $N+d$ tasks. For example take $N+d$ plus the ceiling of the sum of the $N+d$ largest task port counts divided by $w$. Thus $B=\Theta(k+d)$ uniformly. Fix an integer $t$ with

```math
 2B\lt 2^t,\qquad t\le k-9,\qquad
 c=k-1-t,\qquad I=\{7,\ldots,c-1\},\qquad J=\{c+2,\ldots,k\}.
```

The smallest possible $t$ gives $`|I|=k-8-t=\log_2(m/(k+d))+O(1)`$, tending to infinity. Taking $t$ at least $\lceil k/2\rceil$ as well, as small as the two conditions permit, still gives $`|I|=\Theta(\log_2(m/(k+d)))`$ and $`|J|\ge |I|`$. All parameters are fixed before testing any order or any choices of points.

## Control subsets

For every $i\in I$ choose a set $A_i$ of controls with $`|A_i\setminus A_j|\gt d`$ whenever $j\ne i$. Index the controls by binary vectors of length $\log_2 N$. Use the one sets of distinct nonzero binary linear forms. Every pair has all four value pairs equally often by linear independence, so the directed difference is $N/4$.

Let $U_i$ be the positive test that **every** control outside $A_i$ has its marker on, meaning its entire permission block is at top. Use the tags $00,01,11$ for zero, one, at least two true tests $U_i$, respectively. In the middle case for $i$, insert **one** at physical digit $i$ into the $k-3$ digits for $a$. The low and high cases below have separate increasing encodings of $a$.

For order $i$ move $A_i$ first, then the ordinary tasks, then the remaining controls. During the first segment $U_i$ holds. Once that segment is complete, every $U_j$ for $j\ne i$ fails. At least one control in $A_i\setminus A_j$ left top and remains fixed. Therefore during the second segment only $U_i$ holds. During the last only $U_i$ can hold. This remains true when at any step the current task ranges over **all** its settings from the original cube, before freezing a success or skipping the step. It follows that

* any middle input in these trials uses $i$,
* high is possible only with the ordinary tasks all at top,
* low is possible only with the ordinary tasks at their final settings.

We allow trials even on steps subsequently skipped. The only constraint on frozen choices used so far is that at most $d$ tasks stay at top. No assumption of independence among choices or of a fixed tie-breaking policy is needed.

## Two translated ranges

Write $u$ for the rank at full top, $a_0$ for the rank with every task at a minimum-weight success, and $l=\max(0,a_0-B)$. Use the least nonnegative residues

```math
 b_- = (-l)\bmod Q,\qquad b_+=(-1-u)\bmod Q.
```

On low use $a+b_-$, on high use $a+b_+$. Each integer fits $k-3$ digits. In each case write the binary integer and insert the **complement of its digit at position $c$** immediately after that digit, counting the leading tag in position numbers. Equivalently write the coarse quotient by $2^t$, the opposite of its parity, then the $t$-digit remainder. This is a fixed increasing list of words. A difference in the inserted digit requires a difference in the earlier quotient. There is no extra physical inverter here. As in [the first construction](selector.md#one-physical-circuit), use the positive thresholds of the word, allowing the low proposal always, each middle proposal under $U_i$ and high under at least two true tests. Use one NOT per depth and invert each list at the leaves, gating just the middle inverses by $U_i$. The selectors and additional tests cost $O(P^2+k2^k+kN)$ gates beyond the positive supplier. The full decision, exact mask and physical NOT order follow as before.

Freeze **minimizing** successes at all unskipped steps. They are again exactly the minimum-weight successes. The markers are constant on proper successes in a fresh task, and the max of the live proposals is increasing in the marker set and strictly increasing in the rank at fixed markers. The endpoint argument for hard intervals still supplies $m-d$ or more disjoint intervals. A skip leaves the current word unchanged.

Even if all these trials are **pooled over all choices** of the at most $d$ skips, all ties, and all within-segment permutations for the same $i$, on high we have $u-B\le a\le u$. On low we have $l\le a\le a_0+B$, because only the controls and at most $d$ ordinary tasks can differ in weight from a minimum. This includes any failure in the active control. Thus

```math
 (a+b_-)\bmod Q \lt 2^t\quad\text{on low},\qquad
 (a+b_+)\bmod Q \ge Q-2^t\quad\text{on high}.
```

After the first four data bits the coarse digits up to and including $c$ are all zero on low and all one on high. In particular on every trial input of this union, including the middle ones,

```math
                       p_i=p_2 .
```

Replace the output of NOT $i$ by the output of NOT two. This preserves every downstream evaluation throughout the union. On every comparable pair there digit $i$ cannot drop, and if it gains then digit two also gains. It is isolated in the witness graph. The comparison need not be from one run of the order. Distinct $i$ can require distinct orders.

Thus even if an analyst discards arbitrary earlier coordinates **before counting gains**, at least $`|I|-1`$ deletions are needed for a common complete witnessed set. Given any two retained digits of $I$, the later one cannot drop on its own trial union. With the original list of gains no pair incident to any of these isolated vertices survives the intersection. This is a local substitution on trial inputs for one traversal at a time. The physical decision for the original experiment is fixed throughout.

## Arbitrary successes outside the minimum rule

Let the analyst select any successful proper settings on unskipped tasks. Keep all trials, including failures. Within each execution, high points differ only on controls, and the same holds among low points. In either range the rank changes by at most $B$. We no longer assume common low alignment across executions.

For any $i\in I$ and $j\in J$ no comparison in the trials of order $i$ witnesses $i$ to $j$. Different tags give a gain before $i$. In middle the digit $i$ is fixed. Within high or within low, a gain at $i$ requires the coarse quotient to change. It must increase by exactly one since the translated integers differ by less than $2^t$. The parity digit at $c$ and the inserted digit at $c+1$ exchange values. One of them gains, before $j$ and after $i$.

This argument takes the union of witness sets over all executions, allowing the best execution **separately for each pair**. Within an execution any comparable trial points can be used, even from different steps. Pooling low points from different arbitrary final ordinary weights before forming comparisons would lose the short-range premise. For the minimizing rule above such pooling is already covered.

Taking the larger choice of $t$ gives a matching of $`|I|`$ missing pairs in the common graph, even under this second rule. For $d\le m^{1-\epsilon}$ with fixed $0\lt\epsilon\le1$ this is $\Omega_\epsilon(k)$. For $d=o(m)$ it always diverges, at the same fixed exponent and the same count $k$ as before. A gain of order $`\log_2 |I|`$ by charging these omissions as if they were simultaneous on one chain is therefore impossible. The distinction between a union of missing pairs and a matching on **one** chain persists with trial access, and with arbitrarily many skips of any prescribed sublinear order.

## Verification

[Trials.lean](Trials.lean) checks suppression of other markers, existence of offsets, translated interval containment, the wire test and the extra gain from a short change. [trials.py](trials.py) checks 456,812 short crossings including a control showing why the extra digit matters. In tests with eight control tasks, five ordinary tasks, at most one skipped task and seven possible weights per task it checks 206,388 trial points, 181,902 pooled word pairs and 83,406 gains accompanied by a tag gain. These are finite coding tests. The realization on the hard installation and the asymptotic claims are hand arguments.
