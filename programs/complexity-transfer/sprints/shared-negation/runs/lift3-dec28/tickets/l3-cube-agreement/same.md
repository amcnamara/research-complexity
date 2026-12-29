# Use the available ordered gaps without an extra NOT

CERT · circuit · candidate under ordered and physical slack

The [one-extra construction](interval.md) always has sufficient range for the old record and the weight offset. For its **full array test**, one extra digit is optimal. A code strictly increasing on both axes of an $`N\times M`$ integer array needs $`N+M-1`$ distinct levels along one staircase. Already $`M=2`$ exceeds $`N=2^t`$ levels. This test requires more than the decision. In fact ordered sign slack allows the same NOT count or even a decrease, while retaining the logarithmic copying cost.

## Statement

Keep [the same host, order, promises and gate price](chains.md). Use $`1\le t\le k`$ and $`N=2^t=O(P)`$. Sort the required signs at the old $t$-bit prefix values, negative before positive at a tie. Put $F$ equal to one plus the number of falls from positive to negative. This is [CERT's ordered count](../l3-cert/shift.md#the-ordered-segments-and-the-price) as of `6b215e7386dd6cc2b8730e9df485eb579194f08b`. Partition all integers from zero to $`N-1`$ into $F$ consecutive nonempty segments by cutting before every fall and allocating gaps contiguously. In each segment take the first positive label as pivot, or the last integer if no positive occurs. All required negatives in it are at or below its pivot, all positives at or above. Denote the zero-based segment number by $`I(x)`$.

Take **any** $`1\le h\le t`$ with $`R=2^h\gt F`$. Set

```math
 g=R-F,\qquad d=\lceil\log_2(16tN/g)\rceil,\qquad D=2^d .
 \qquad (17)
```

There is a correct separator with $`k-t+h`$ NOTs. Fixing any nonempty subset of these $h$ transformed NOT outputs to constants breaks correctness. If $`g\ge\eta R`$ for fixed $`\eta\gt0`$, the same face and first-fault conclusions as [in the one-extra version](interval.md) hold. Absent this relative slack, the construction still works with a weight offset of range $`\Omega(g)`$.

Each eligible gate needs at most $`2d`$ extra copies. Use [price (10)](interval.md#gate-price) with the new $`h,R,d`$ and schedules below, **adding** the following allowance for the last comparison,

```math
 V(t)+4t+6RN .
 \qquad (18)
```

Thus the price beyond original gates and copies is $`O(P^2)`$. Assume the sum fits $`P^8`$ for the literal comparison.

* For $`F\le(1-\eta)N`$ take $`h=t`$. This preserves the NOT count with at most $`2\lceil\log_2(16t/\eta)\rceil`$ extra copies per intervening gate. If the source attains $`K_8(P)`$ and the cap test holds, the new implementation is itself optimal for the NOT budget. For all-order and scattered-bit conclusions use $`t=k`$.
* For $`F\lt N/2`$ take $`h=t-1`$ when positive. With the cap test, this contradicts NOT minimality of the source. For $`F\le(1-\eta)N/2`$ the copying factor is still logarithmic in $t$ at fixed $`\eta`$. A single missing level at this shorter budget need not give a logarithmic factor.

Neither slack condition follows from a growing saving alone in this argument.

## Flat portions of the score

Use the clamped prefix $z$, endpoints $`A_0,B`$ and calibrated weight test from (7). Make the following replacements,

```math
 A(x)=I(x)+\sum_{i=1}^t\left\lfloor 2^{t-i}/D\right\rfloor
                 \left\lfloor x/2^{t-i}\right\rfloor,\qquad
 W_0=R-\lceil g/2\rceil,\qquad Q=W_0-A(B)+A(A_0).
 \qquad (19)
```

This $A$ may have flat portions. Its extra summands total at most $`tN/D\le g/16`$. Thus $`Q\ge7g/16`$, using $`I(B)-I(A_0)\le F-1`$. The truncation error remains less than $`2^{t-a+1}`$ since each unit step advances $I$ at most once.

Use (8) only for $`0\le j\lt h`$. The scaled errors total less than $`4tN/D\le g/4`$ when nonzero. Thus $`2^jW_j\lt R`$, $`W_h=0`$, and $`W_j\ge R/2^{j+1}`$ for $`j\lt h`$ by $`W_0\ge R/2`$. All increments are positive. Both extremizers still force the entire word. Monotonicity, correctness of the round comparisons and the fine-chain argument use only the nondecrease of $A$. Equality of complete histories at fixed offset forces equality of $A$, hence equality of segment.

Retain the same permanent schedule **before** each search round, then set $`b_h=b_{h-1}`$. There is no final permanent recovery of the remaining bits. For $`j_i=i+d+1\lt h`$ the jump at digit $i$ is at least $`2^{t-i}/D`$, an integer as $`i+d\lt t`$. It exceeds $`W_{j_i}`$ since $`2^{t-i}/D=2N/2^{j_i}`$. This is the only jump needed. Requiring recovery of every old bit after the last search answer would fail on a flat portion.

## The last comparison

For $`A_0\le x\le B`$ let $`c(x)`$ be its segment pivot clamped to $`[A_0,B]`$. For a history $r$ at depth $h$ and a tag bit $e$ put

```math
 \begin{aligned}
 H(x,e)&=[x\gt c(x)]\lor([x=c(x)]\land e),\\[0pt]
 T_r(x,e)&=[G_h(x,q)\gt r]\lor
        ([G_h(x,q)\ge r]\land H(x,e)).
 \end{aligned}\qquad (20)
```

Extend $`T_r`$ by zero below $`A_0`$ and one above $B$. For fixed $x$ it is nondecreasing in $q$ and $e$. At a fixed offset it is nondecreasing in the ordered tag $`2x+e`$. Indeed different histories are ordered. On a tie the segment and pivot agree, making the comparison within that segment a single threshold of the tag. In particular $`T_r(x,1)\le T_r(y,0)`$ when $`x\lt y`$. [Pivot.lean](Pivot.lean) checks this implication on the interior.

Let $`T(x,e)`$ be the OR of (20) over live paths, gating every term by its path. On a true path, at $`x=z`$ the desired tag $e$ is the value of the old cut suffix folded with the raw pairs as in [the clamp rule](interval.md#clamped-digits-and-the-required-output). If $`p=z`$, the original decision is used at the pivot and strict comparisons give the required answer otherwise. Clamping the pivot preserves the weak sign inequalities for $p$ within range. If $`p\lt A_0`$, the raw fold returns zero and $`z=A_0\le c(z)`$. If $`p\gt B`$, it returns one and $`z=B\ge c(z)`$. Thus all promised answers still hold, including at a singleton clamp.

Perform one comparison through all $t$ virtual digits. Use the [temporary comparison](interval.md#temporary-comparison) with supply $`T(x,1)`$ at the last lower word $x$ of the current split. Through $`b_h`$ use the existing permanent producers and their actual permanent supplies inside the old circuit. For the remaining producers use the new tentative supplies. At the end run the cut suffix once and take the raw fold on these supplied values. Use that folded bit in the terminal $`T(y,e)`$ selected by the final tentative prefix $y$. Fold all $t$ comparison pairs backwards. This uses only positive gates after the suffix, with no dependency of the comparison supplies on the suffix.

Up to a first equal pair the virtual prefix is correct. Two ones give $`z\gt x`$ and $`T(x,1)=1`$, forcing acceptance regardless of the true tag. Two zeros give $`z\le x`$ and $`T(x,1)=0`$, forcing rejection. If all pairs are opposite the terminal gets its correct tag. This is the second lemma of [Pivot.lean](Pivot.lean) at each split, given the induction hypothesis for the tail. For each fixed path and word the tag comparison in (20) uses just constants and the tail bit, besides the two offset thresholds.

Dead paths still give zero. A lower live history still forces one. For the latter test reduce to that path and genuine permanent wires as in [the first-fault proof](interval.md#what-a-first-fault-does), and lower the raw folded tag to zero. This can only decrease the answer by positivity, even with arbitrary changes in suffix responses. At $z$ the strict history comparison already gives one. The same constant-substitution and pruning tests therefore apply.

## Physical budget and replay

The final traversal uses the base copy of each old binary gate without an earlier permanent copy. All temporary copies in ordinary rounds obey (10). The $`V(t)`$ in (10) pays for the permanent virtual prefix, its $`4t`$ pays for the raw fold, and its $`6RN`$ pays for the terminal table. Each term of that table uses at most six gates including the history and prefix flags' conjunction, the two threshold choices with either the tail or a constant for $H$, selection and OR. In (18) pay for a fresh virtual tree, the outer fold and the extra supplies. Those supplies use at most $`3R\sum_{i=1}^t2^{i-1}`$ gates since $`T_r(x,1)`$ at fixed arguments is a single weight threshold or a constant. Keeping (10)'s unused permanent lookup charges is safe.

[same.py](same.py) uses [the shared replay](interval.py) up through the last search bit. It tests 99,072 small evaluations with all constant edit patterns including 11,072 ordinary runs. In 1,868 ordinary cases with the shared input disabled the result differs from the bare tail bit. It then checks 144 ordinary and 432 faulty evaluations with longer words, including 48 ordinary runs using settled controls before the final comparison. The shorter-budget cases add 60 ordinary and 60 faulty runs, including layouts with just one level of spare range. The script checks logical behavior against the ordered pivot rule on arbitrary inputs. Promise correctness uses the hand argument about the required signs.
