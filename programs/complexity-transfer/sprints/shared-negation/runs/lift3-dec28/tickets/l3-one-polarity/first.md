# Even one joint polarity costs more than single trials

**REDESIGN · compare · candidate.** Freeze [the experiment](../../../../SPRINT.md#one-fixed-comparison) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Use the labelled Lift2 ordered split graph with the original requests, trees, order, matching and singleton first-core charge. Put $`P=16v,\ \ell=\log_2 P,\ L=\log_2\ell`$. Require zero error on all supersets of coherent rows and all subsets of words admitted by the common parity tables. The gap is free. Price every physical binary AND, binary OR and unary NOT once, including input complements and shared producers. Wires, fan-out, inputs, constants and depth are free.

In one deterministic nonuniform decision at size $s\le P^8$, order the $k$ physical NOTs topologically. Choose $r$ disjoint pairs of NOTs. A replacement puts a constant in place of the earlier output at every direct use in the exposed positive input cone of the later NOT alone. No other use is replaced. Every trial uses the same implementation, all its other producers and the same final decoder. Allow arbitrary raw bypasses and positive sharing. Suppose all single changes with both constants pass. For a fixed fraction $`\delta\gt0`$ of unordered pairs of the $r$ supplies, suppose the joint **zero-zero** change also passes.

Under induced simultaneous packing, full Index lifting at $`2^{32784}`$ and connected rational Tseitin degree, we obtain

```math
                  k\ge\ell-L+\tfrac54\log_2(1+r)-O_\delta(1).
                                                                  \qquad (1)
```

In particular no full implementation keeps the single-change price for growing $r\le\ell/3$. This first estimate uses only the lower ends of the squares. No second early polarity enters. In fact it suffices to require the indicated zero singles and zero-zero trials only inside the original residual.

## All pairs first

Use [the common product](../l3-simultaneous-changes/pool.md#one-chain-paid-at-a-fixed-polynomial-price) at `bd683333bca2dc320428bf7e6526285a648eb8ea`, with $`X=U\cap Z,\ Y=V\cap Z`$ for the [reviewed disagreement region](../l3-review-projections/review.md). Keep one actual word of **inputs** to all NOT gates for each version. Copy only the affected positive cones up to raw inputs and NOT outputs for each trial. For $u$ changes the resulting size is at most $`s+u(s-k)`$ with the same $k$. With $`Q\le1+2r+\binom r2`$ versions the auxiliary positive task price $`3sQ+Q+P^8+1`$ suffices, since one guard at the top word of any trial costs at most $3s$. This is a fixed polynomial even for $r\le s/2$. The same placement gives $`m=\Theta(P/\ell)`$ tasks under the three premises. The OR of the guards rejects failures and must miss a success, which decreases every version strictly. Minimizing the honest word among missed successes gives the original disjoint hard intervals at $P^8$ as well. Reverse the steps to get the common increasing raw chain. All tested versions have distinct words there. Put $N=2^k$ and let $S$ be the set of honest words, so $`|S|=m+1`$.

Order the supplies by target. Take half as an early group $H$ and the rest as partners. Collect in $T$ all displayed words from the early zero trials when their target changes. At a fixed word the ordinary producer vectors along the chain are comparable coordinatewise. Their single mismatch changes the same weight by one, hence they agree. The changed place identifies the trial and the displayed word then identifies the chain point. The same injection works when two zero changes are effective. Effectiveness of a second site compares its changed value to its ordinary producer on the *reached* prefix.

Apply [the pooled estimate (3)](../l3-simultaneous-changes/pool.md#pool-all-first-trials) with the late rule complemented. In detail complement each word and reverse the raw order, so predicting zero becomes predicting one. The exposed functions on the reversed chain are dualized, still increasing in the new raw order and in complemented supplies. Intervening with zero becomes intervening with one. This is just a relabeling for counting. The first differing digit at an untouched source orders raw points even across distinct trials. An error of the late rule on the pool forces two effective changes of the tested kind. Thus $`|T|=O(N/r)`$ and early zero incidences have that same bound.

## A dense set of pairs

One can take $`a=\Theta_\delta(r)`$ early pairs with individual lists of $`b=\Theta_\delta(r)`$ partners after a common target cut. Indeed partition target order into $C$ nearly equal consecutive parts with $C\gt 4/\delta$ fixed. Pairs within parts contribute at most $`r^2/(2C)+O_C(r)`$. Some two distinct parts have $`\Omega_\delta(r^2)`$ successful pairs between them. Discard vertices in the earlier part of degree below half their average into the later part. The remaining vertices number $`\Omega_\delta(r)`$. Trim their lists to a common length proportional to $r$.

Apply [the individual-list bound (12)](../l3-simultaneous-changes/partners.md#a-pool-with-individual-partner-lists) to this pool, with both constants zero. It uses the same common chain, the identity of the first trial from its prefix through the cut, a witness from anywhere in the pool, and a union bound on the entire uniform cube before selecting a list. This gives $`|T|=O_\delta(N/r)`$ as well. None of these arguments needs the theorem of that note which takes a minimum over signs.

## The one-sided estimate

Continue with the complemented words, writing $S$ for them. Number the $a$ selected early sites by increasing **source** $i_p$ with respective targets $j_p$. At target $j_p$ predict one if the word $w$ has $w_{i_p}=1$ and some $y\in S$ satisfies

```math
 y_{i_p}=0,\qquad y_{j_p}=1,\qquad
 y_{\lt i_p}=w_{\lt i_p},\qquad y_h\ge w_h\quad(h\lt j_p,\ h\ne i_p).
                                                                  \qquad (2)
```

Otherwise abstain. A prediction error on $S$ forces the corresponding effective early change by positivity. The total error count is at most $`|T|`$. The rule uses only earlier bits, so with $A$ correct and $E$ erroneous predictions on a word, $`(3/2)^A2^{-E}`$ has expectation one on the fair cube. A site is usable at $w$ if its two digits are one and the rule abstains.

Split the source order into halves $I,J$. Outside $`O_\delta(N/r^2)`$ words of $S$ at least $a/64$ sites in each half are usable. Indeed the chance of fewer than $a/32$ double ones in either half on the uniform cube is at most $`2\cdot2^{a/32}(7/8)^{a/3}`$. At most $`256|T|/a`$ words have at least $a/256$ errors. Losing a quota on the remainder costs at least $a/64$ hits, so the conserved quantity is at least $`(3/2)^{a/128}`$.

Use [the earlier variation count](../l3-omitted-arcs/variation.md#removing-two-starts-and-charging-the-variation) at `212b39e6d88f33b26c9d0a94d87458b1cef65727` with this local usability test. Write $e_p$ for the unit at $i_p$. Mark $w-e_p$ by $p$ for each usable $p\in I$. In each subcube varying the $J$ sources, labels decrease weakly under inclusion. If a smaller point had smaller label $p$, the word at the larger point would witness (2) at the former word. This includes uniqueness of the label. Extend to a decreasing function $F$ by taking the largest marked label at or above a point, or zero by default.

For each base $z$ count the choices $p\in I,q\in J$ with $w=z+e_p+e_q$ in $S$ and both sites usable, writing $t(z)$ for the count. These use distinct $q$ by uniqueness and distinct $p$ because a larger $q'$ at fixed $p$ would witness (2) for the smaller $q$. The nonnegative drops to the $t(z)$ neighbors with these distinct labels are distinct integers. Hence

```math
 \mathbb E\binom{t(z)}2
 \le\mathbb E\sum_{q\in J:z_{i_q}=0}(F(z)-F(z+e_q))
 =\mathbb E\!\left[F(z)\sum_{q\in J}(1-2z_{i_q})\right]
 \le |I|\sqrt{|J|}.
```

The equality pairs endpoints. The last bound is Cauchy–Schwarz. By convexity $`\mathbb E t=O(a^{3/4})`$. Each good word contributes at least $`(a/64)^2`$ bases with choices. Consequently $`|S|/N=O_\delta(r^{-5/4})`$ and (1) follows.
