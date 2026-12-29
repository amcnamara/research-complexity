# Changing projections for many joint replies together

This is a separate strengthening of [the scalar construction (17)](blocks.md#claim). It uses [the change of equations](../l3-shared-amplification/change.md) and [the affine addition and address changes](../l3-shared-amplification/labels.md) at `29430da2b56417c05437786e7d5366bf33cabd8d`. Those later ingredients already give $`n^{15/4}2^{g+O(u/\log_2 u)}`$ with a single decoded coordinate and a separate short calculation for every ordered pair of versions. They ask whether the quadratic charge in the boundary length can be reduced. We keep that charge on each change. We **group simultaneous replies from different versions** on a common affine fiber and use far fewer changes per block. The resulting total for the same arbitrary-nullity conclusion as (17) is

```math
                        n^{7/2}2^{g+O(u/\log_2 u)} .                   \qquad (27)
```

The difficulty is that absence or contradiction in one reply can destroy the other replies if the calculation uses them jointly to certify completeness. We isolate that risk algebraically here, then control it [across many transfers](network.md). The [physical count](width.md) includes all the additional changes and choices. Equations (14)–(17) and (25)–(26) hold independently of this strengthening.

## Interface for a common calculation

Keep the parameters in [the block proof](blocks.md#fixed-data-and-good-events) except for
```math
 d=2f+6,\qquad q_0=g+d+2f+6,\qquad
 q=q_0+\lceil\log_2(4q_0)\rceil .
```
Use $p$ versions of the same common $C$, with $s$ near $`\sqrt n`$. At a fixed prefix, count and rank, put $`Z=CY`$. The systems of equations are of the form
```math
                    T(Z+Ez+R)=0,\qquad Y\in W_i .
```
At a version $T$ consists of its first $r$ transformed rows. Write $`J=J_r`$ for its boundary from (15). Keep the old lists, label maps and zero and unit names. Only require correctness at individual maps that are injective on the current kernel, called good maps. There must be a strict majority in each list.

A short table contains the following two kinds of information.

* The **common data** are presence, both value flags for the boundary $`Z_J`$ and the auxiliary vector $z$, addressed by the label on these same data. Index and activation flags govern the entire table.
* A **separate bit** is any fixed linear functional of $Z$ carried with two value flags at each label. We transport a bundle of such bits. The functional is fixed at the given rank. In particular it can be the encoded coordinate of any original sender in either of the two groups requested this block. There can be arbitrary faulty bits in this bundle.

At good maps the common flags must be bounded above by the actual flags and exact at the true indices. For each reliable separate bit the same two conditions hold, including an upper bound on either value flag by existence of the full pair **with the designated label and value**. Silence on that bit is allowed away from the true indices. The condition on a bit is independent of which other bits are reliable. A missing table at an incorrect slot supplies only silence. Exactness at the true slot includes every pair of every list at its good maps.

A complete common row at a good map specifies just one actual pair by injectivity on the kernel. We can freely attach separate bit flags **from different computations on that same system**, gating each by complete common presence. Each reliable asserted flag describes the same pair. This works even when different computations supplied disjoint subsets of labels. It requires equality of system, list, map, indices, name and label. At the true indices all common rows and all reliable flags are supplied in full. No complete-row check reads any of the separate bits.

## Transport lemma

One protected change of projection between two versions can carry the common data and $l$ separate bits in
```math
                u^{O(1)} n s(s+l)\,2^{q+d}                           \qquad (28)
```
positive binary gates. On a good change with reliable common input, the common output and each individually reliable bit satisfy the interface, regardless of faults on the other bits. Here and in (28) the cost counts all slots at the fixed physical prefix. We give the proof because treating the additional bits as ordinary complete rows would violate the assertion.

Use [the fixed-prefix equation path](../l3-shared-amplification/change.md#intermediate-equations). Write $`e=\max(0,r-\Lambda)`$. By inverse bandwidth each endpoint row space contains the first $e$ base units. Choose the rest of its basis on $J$ by eliminating the early parts. Replace the $`r-e`$ remaining rows one at a time by independent random rows on the actual coordinates of $J$, then change them to the destination basis one by one. Pad to $`2\Lambda`$ steps. All stages use independent lists and labels except for the prescribed endpoints. Require the rank, onto and label conditions there, and the routing conditions described below. Each directed edge uses independent interior choices conditional on the fixed endpoint data. Nothing at a stage needs an actual scan of that stage's projection.

### Additions and observations

At a fixed old map add two tables in its system for a joint right side. Gate by complete common data separately at each input row. Use the [affine sum transform](../l3-dual-images/fast.md#a-sum-operation-with-smaller-intermediate-tables) separately on the set of labels for presence and on each set of label and bit for every data coordinate. For every linear form on these words, OR to obtain its attainable values on the input sets, then add those value sets by parity. Accept an output word if each form admits the prescribed value. This is the affine hull of the binary sumset, empty if either input is empty. The true sum fiber on any one observation is affine or empty, so every output flag is bounded above by the true flag, even with incomplete input sets. For an onto old list at true indices the usual subtraction of an arbitrary first preimage gives all pairs of the sum fiber. Hence equality holds there. The same two claims apply along an addition chain with a leading zero name.

On a good map, gating on common data is safe after each addition. All reliable bits at a complete common label still refer to one pair, regardless of the intermediate witnesses. In particular a separate bit need not be present at every complete common label. A faulty bit has its own transform and never enters the transform or gates of another. Both transforms on $k$ bits cost $`O((k+1)2^k)`$ by splitting off the last bit, shifting the required parity and combining by OR in the forward direction and AND in the reverse direction, as in [the linear price](../l3-shared-amplification/labels.md#affine-addition-with-short-observations). Thus the cost per sum is $`u^{O(1)}(s+l)2^q`$.

### One change and one route

Let $D$ now denote the rows retained in a step, $a$ the dropped row and $`b'`$ the replacement. Fix a boundary vector $U$ with $`DU=0`$, $`aU=1`$, possible by row independence on the boundary. For new list $`E'`$, auxiliary value $c$ and bit $`\lambda`$, make the joint sum for
```math
                      R+E'c+\lambda U .
```
Use the old list $E$ and a single old map throughout. Require complete common data, old auxiliary value zero and $`b'(Z+E'c+R)=0`$. Keep $Y$, install $c$, and carry all separate values unchanged. This satisfies the new equations. Conversely any desired new pair at the true indices is obtained from $`(Y,0)`$ in the sum with $`\lambda=a(Z+E'c+R)`$ on an onto old list. In an unchanged step omit the new test and take $`U=0`$. All tests and address calculations use the common data alone.

Redistribute before combining branches. For fixed lists, maps and coefficients the difference of any two genuine survivors has auxiliary part zero and satisfies both homogeneous systems. Its space has dimension at most $`q_0-7`$ under the rank conditions. The old and new good labels are injective on these differences. Use [the mixed digit routing](../l3-shared-amplification/labels.md#protect-the-route-between-two-labels). Independently mix the old and new addresses by uniform invertible maps. Replace one old digit by a new digit at a time, carrying all data and the new address and ORing incoming flags. At each step for each nonzero difference collision probability is at most $`2^{-q}`$, so a whole route fails with probability at most $`q2^{q_0-7-q}\lt1/64`$. This bound concerns the mathematical space of differences, independent of any separate bits. Vote per flag over $t$ independent routes, then OR branches of the fixed list pair at one source map, vote per flag over old maps, then OR old lists. Only good destination maps are relied upon. Each first vote precedes any merger of different guessed coefficients.

On a good route no two different surviving pairs collide. Correctness of a reliable bit at the destination follows from the same argument as common correctness, even when the other bits have both answers set everywhere. At the true state good old maps of an onto list give every required flag of the new tables. Repeating the step proves transport. The differing logical roles of common and separate flags are maintained even at intermediate systems.

### Work and probability

For each stage use $`O(n)`$ additions for the one common correction per fixed branch and $`O(n)`$ further additions to cover all names. Select $`b',U`$ at the slot's rank for $`O(ns+n)`$ gates, using the bounded interval of ranks where each absolute coordinate of $U$ can be nonzero and the shared strict ranges for both signs. Dense list columns independent of rank and unit names use [the same shifted selectors](price.md#one-physical-step-without-renewal). Digit routing, complete common tests, all flags and voting per name cost $`u^{O(1)}(s+l)2^q`$ per branch. There are at most $`2^{d+1}`$ coefficient choices and $`O(s)`$ stages. This proves (28). In particular the charge for a boundary test is paid once for a bundle.

For a fixed mask and good common $C$, use [the two-stage mixing estimates](blocks.md#fixed-data-and-good-events) with these $`d,q`$. At each version also impose majority routing success for its own input increments as in [the linear price](../l3-shared-amplification/labels.md#the-common-difference-space-for-each-move). Failure of any version condition costs at most $`n^{-10}`$ per version eventually, independently given $C$.

For good endpoints, at a path stage with $j$ random rows the retained rows have rank $`l_0\ge\min(r,\rho_i)-f-j`$ on $`W_i`$. Their kernel there is seen injectively by the boundary for $`\rho_i\le r+g-1`$, by the early units and the common injectivity through $`r+\Lambda`$. Thus the new rectangle on this kernel is uniform with $j$ rows, giving rank at least $`\min(l_0+j,\rho_i)-f`$ in total except with probability $`4\cdot 2^{-f^2}`$. Ambient row independence fails with probability at most $`2^{-\Lambda}`$ by the extra boundary columns. Each required rank loss is therefore at most $`2f`$ except for these events. At a true rank the chance of no onto list is then at most $`2^{-6t}`$. For each relevant list the kernel has dimension at most $`g-1+d+2f=q_0-7`$, with label majority failure at most $`2^{-2t}`$. Each majority of independent routes fails with probability at most $`2^{-2t}`$ as well. These bounds use the mathematical differences before any guesses or actual records are considered. After union over all prefixes, ranks, $`O(s)`$ stages, lists and maps, failure for an edge between good endpoints costs at most $`n^{-10}`$ eventually. The same estimate holds when either endpoint is used many times. Different edge occurrences use independent choices given all versions. We need no conditional independence between answers.
