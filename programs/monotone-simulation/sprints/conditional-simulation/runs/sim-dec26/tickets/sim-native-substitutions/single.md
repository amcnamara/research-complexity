# One promised weight with overlapping local tests

Use the [global two-copy map](groups.md#assumptions) with $`a\le Cv`$ at fixed $`C\gt0`$ and the [distributed supports](robust.md). Write $`f=\sqrt{\ln v/\ln\ln v}`$. A **zero certificate** for a low output at a word is a set of currently absent input labels whose absence forces the output low. For an increasing function it suffices to test with all other labels high. Consider either of these additional hypotheses.

1. Every low output has a zero certificate of size at most $`z=o(v/f)`$.
2. The labels can be partitioned into blocks of at most $`C_2v`$ labels, for a fixed $`C_2\gt0`$. Every low output has a zero certificate meeting at most $`h=o(\ln v/f)`$ blocks. The output can use different blocks at different words. All outputs use the same partition.

Then even at **one** central old weight $b$ the worst support requires

```math
V=\Omega(v f). \qquad (10)
```

For the weaker conclusion excluding $`V=O(v)`$, it suffices to take $`z=o(v)`$ or $`h=o(\ln v)`$. These statements allow arbitrary reuse of labels and positive preprocessing of any size. The first condition includes every OR of a bounded number of conjunctions, in particular each [displayed proxy](groups.md#exact-star-proxies) with two missing literals as its zero certificate. It must hold for the other outputs too. The second includes arbitrary interactions within blocks and functions reading a bounded number of blocks. It allows, for example, every threshold of a linear-sized block, which can require linearly many absent bits.

## Leave a common reservoir

Use [the sparse construction](thin.md#randomize-which-pairs-are-variable) now with $`d=\lfloor\sqrt v\rfloor`$, independent of $w$. Retain its notation $`q,m,r_0,p_0,u,J,b',a'`$. Write $X$ for its set of free labels. Fix a successful thinning. In the contradiction range

```math
V/v\le (2^{18}q)^{-1}\sqrt{\ln d/\ln\ln v}
```

the estimate (6) on $J$ and the arity estimates hold together, as in [the proof of (9)](thin.md#pay-for-a-different-choice-using-only-marked-links). We can vary the count of **fixed** high core-spare links there by a constant times $`v^2`$ in either direction if we temporarily ignore the weight requirement. In fact the count needed to reach $b$ is bounded below by $`n/3-\binom{k+mq}2`$, and the unused capacity by $`r_0p_0-|J|-(2n/3-\binom k2)`$. Both have positive quadratic leading coefficients.

So reserve an even number $`P=\Theta(v^2)`$ of additional core-spare labels, disjoint from $X$. Fix all remaining labels as before with the count adjusted to leave exactly $`P/2`$ high in this reservoir. For every $T$ use its prescribed $`b'`$ free ones (fix a tie rule for fillers), and any reservoir set $Y$ of size $`P/2`$. These are positive graphs at $b$. Every $T$ will use the **same** $Y$. Each condition on the reservoir refers to its own fixed word on $X$.

For fixed $T$ and a physical $K$-set $W$, consider the condition on reservoir bits that all links of $W$ are high. Call a present reservoir label *pivotal* at a satisfying word if its removal breaks that condition. We will find one $Y$ with the following property for

```math
t=\lfloor a'/2\rfloor,\qquad A=a'+t,\qquad s=2A-1 .
```

For every $T,W$ and every subset of $Y$ obtained by deleting at most $s$ labels, if the condition holds then fewer than $`P/8`$ present reservoir labels are pivotal. The two proofs below bound the number of exceptional words among **all** reservoir subsets, before conditioning their size.

## Counting many pivotal labels

For fixed $T,W$ let $`\mathcal B`$ be the family of satisfying reservoir words with at least $`P/8`$ pivotal labels. Each pivotal deletion makes at least one required output low. Intersect its zero certificate with the reservoir, since all other inputs are already fixed. This remains a certificate relative to these constants. It contains the deleted label.

### Short certificates in labels

For $`z\ge1`$,

```math
|\mathcal B|\le 2^{P-P/(8z)}. \qquad (11)
```

Take a uniform member of a nonempty family $`\mathcal B`$, and an independent random revealing order on the labels. For each pivotal deletion choose one certificate as above before drawing the order. With probability at least $`1/z`$ the deleted label comes last in its certificate. Then the actual earlier prefix forces this label high in **every** satisfying extension. The expected number of such forced coordinates is at least $`P/(8z)`$. For each fixed order the entropy chain rule bounds the entropy by one bit per position except that a prefix forcing the next value has zero conditional entropy there. Average over orders to obtain (11). This is the random-order argument of the satisfiability coding lemma, applied only as a counting inequality.

### Short certificates in blocks

Intersect the blocks with the reservoir. Merge consecutive nonempty pieces in any order until reaching size at least $v$, then begin a new group. Join the last short remainder to the preceding group. This produces $`B=\Theta(v)`$ groups of sizes $`v\le n_i\le (C_2+2)v`$. No old block was split.

Give each group an independent uniform permutation of its labels. Realize its ones as the prefix of a random length $`L_i\sim\mathrm{Bin}(n_i,1/2)`$, independently across groups and of the permutations. This produces uniform reservoir bits. Conditional on a particular word, the last present label of each nonempty group is uniform among its present labels. For a word of $`\mathcal B`$ the expected number of groups where that label is pivotal is at least

```math
P/(8(C_2+2)v)\ge B/(8(C_2+2)).
```

Reveal group lengths in an independent random order, making all permutations public at the start. For each such pivotal last label take a zero certificate for the deletion. With probability at least $`1/h`$ its group comes last among the groups in the certificate. Then the true length is **the least length** in this group permitting satisfaction with some completion of the previous lengths. Indeed one step shorter forces a low output whatever the unseen lengths, and every shorter prefix also fails. This prediction depends only on the permutations, the order and the earlier lengths.

Put $`j=\lfloor B/(16(C_2+2)h)\rfloor`$. Conditional on any word of $`\mathcal B`$, the expected number of exact predictions is at least $`2j`$. As their number is bounded by $B$, at least $j$ are exact with probability at least $`j/B`$. Conversely, before conditioning on the word, the chance of an exact prediction at a specified step given the preceding lengths is at most $`2/\sqrt v`$ by the central binomial coefficient bound. If no completion exists count no success. Multiply these bounds along any specified $j$ steps and sum over choices. Thus for $`j\ge1`$

```math
\frac{|\mathcal B|}{2^P}
\le \frac B j \binom B j (2/\sqrt v)^j
\le\exp(-\Omega(v\ln v/h)). \qquad (12)
```

Here $`h\ge1`$ and $`h=o(\ln v)`$, so $`j=\Theta(v/h)`$ and $`\ln(\mathrm e B/j)=O(\ln\ln v)`$. The proof uses independence only in the **unconditional** distribution of lengths. It permits many constraints to touch the same groups.

### All choices together

There are at most $`2^{m+V}`$ choices of $T,W$. Each exceptional word spoils at most $`(P+1)^s`$ candidate sets $Y$ by upward extensions of up to $s$ labels. Also $`\binom P{P/2}\ge2^P/(P+1)`$. Thus a sufficient finite inequality for a common $Y$ is

```math
2^{m+V}(P+1)^{s+1}\max_{T,W}\frac{|\mathcal B|}{2^P}\lt 1 . \qquad (13)
```

Since $`s\ln(P+1)=O_C(\sqrt v\ln v)=o(v)`$, either of (11) and (12) gives (13) in its stated range. In fact, the argument excludes a linear enlargement under either weaker condition by using $`m+V=O(v)`$ in (13).

## Recover the same lists on one layer

Fix that $Y$. For each $T$ choose any physical witness $W$ at the corresponding graph at $b$. Delete $s$ reservoir labels successively, keeping $W$ high. At each step at least $`P/2-s-P/8\ge P/4`$ choices are available by the property of $Y$. We can choose a deletion set $H$ such that **every output sees at most** $t$ of its labels. Indeed choose uniformly among the available labels each time. For any one output the conditional probability of hitting its essential inputs is at most $`4Cv/P`$. For at least $t$ hits, a union bound over specified steps gives at most

```math
\binom s t (4Cv/P)^t\le (36\mathrm e Cv/P)^t.
```

Here $`s/t\le9`$ eventually. This tends to zero even summed over the $`2n`$ nonconstant outputs. Make this choice separately for each $T,W$.

Now unfreeze $H$ for the restoration argument along with $X$, keeping $`Y\setminus H`$ high. There are at most $`a'+t=A`$ essential free labels per output. Although $H$ may vary, the top old word is **identical** across all choices. It contains the common fixed ones, all of $X$ and all of $Y$. The top with any tested label deleted is also common. In this cube the old promise at $b$ is at free weight $`b'+s`$. The witness is already high at free weight $`b'`$, and

```math
b'-1+2A=b'+s,\quad |X|+s-1=2b'+s-1\ge b'+s,\quad qu\gt 2A .
```

The last inequality holds eventually since $`q\ge64(C+1)`$, $`u=\lfloor d/4\rfloor`$ and $`2A\le12(C+1)d`$.

Apply [the restricted restoration lemma](groups.md#a-common-restricted-set-of-links) to every internal tested edge. We obtain one simultaneous physical witness per word with the same two-link lists and no false positives. This contradicts (6) and proves (10).

## What an unrestricted one-weight escape would need

Even without either zero-certificate bound, the preceding calculation gives a necessary condition. Include $`|J|\le\pi m^2`$ among the thinning events. This holds with probability tending to one since $`|J|`$ has mean $`\pi\binom m2\to\infty`$ and variance at most its mean. Set $`\theta=2^{-14}\rho^{r^2}`$.

For **every** half-full $Y$, at least fraction $`\theta`$ of the words $T$ must have a witness $W$ whose reservoir condition is in $`\mathcal B`$ after at most $s$ deletions from $Y$. Otherwise use the preceding repair on all words without such a witness and take the empty pattern on the exceptional words. These patterns have no false positives and $`L\lt\theta |J|\le\theta\pi m^2`$, contradicting (6). In fact on at least this fraction *every* accepting witness at the original word must encounter the exceptional family, since one repairable witness suffices.

Averaging over $T$ and counting upward extensions and witnesses gives

```math
\max_{T,W}|\mathcal B|/2^P
\ \ge\ \theta\,2^{-V}(P+1)^{-s-1}. \qquad (14)
```

In particular, at linear enlargement a single conjunction of required outputs must accept a fraction at least $`\exp(-O(v))`$ of reservoir words with a positive fraction of all reservoir labels pivotal. These outputs belong to one shared increasing vector with total weight exactly an offset plus twice the reservoir weight. The elementary estimate (11) with $`z=Cv`$ has the same order in the exponent, leaving this case undecided.

### Two distinct proxies on one layer

There is also a direct application to [the shared star test](groups.md#exact-star-proxies) even without a forbidden support. For $`V=O(v f)`$ and either of the original short-certificate hypotheses, two distinct targets at the same center contradict correctness on $b$ alone. Use the filler edges of the star test as the source of a reservoir, with the rest fixed to reach $b$ at half capacity. Both margins there are quadratic. Apply (13) with a single choice, $`s=0`$, and all physical witnesses. Some half-full reservoir word has no accepting witness with $`P/8`$ pivotal labels. Choose an accepting witness and remove one nonpivotal present filler. The full star and both absent targets are unchanged. Now delete the common spoke and add both targets. The witness survives by exact conservation as before and the final negative graph has weight $b$.

## Checks

Run `python3 -B counts.py` here. [The finite checks](counts.py) compare forced bits and least-length predictions for all 168 increasing four-bit conditions and their 1,344 high words, using two overlapping-test groups of two labels and all consistent permutations. They also test 94,900 integer cases at the ends of square-root intervals for five arity coefficients, including the strict repair margin and reservoir size $`2\lfloor v^2/1000\rfloor`$. The entropy, random support and asymptotic claims are hand proofs. The final local repair uses [the formal lemma](Groups.lean).
