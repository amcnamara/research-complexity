# One missed state can defeat the amplified decision

**STRESS · gadget · adverse construction.** Use [the pinned supplier](https://github.com/amcnamara/research-complexity/blob/bef9da7ab8d39e91a80e31a690f671b8fd67a8e5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/supplier.md) and [the exact test (1)](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement). This is a test of weakening the former. Its actual hypothesis includes the exceptional state below.

Fix $`P=16v`$, $`\ell=\log_2 P`$, $`16\le g\le\ell`$ integral, $`M=16P`$, $`m=M+2g`$, $`n=2M`$ and $`A=M+g-1`$. A promised mask $T$ has $`M\le |T|\le A`$ and enabled nullity from $g$ through $`7g`$. All three conditions on the augmented matrix apply. All arithmetic on column vectors is binary.

There are legal matrices and fixed banks of the stated sizes with the following behavior.

* Every promised mask has a strict majority of trials satisfying all the coverage conditions after **one exception** for one negative $T$. It is at the last prefix $`i=n`$ and lowest count $`w=M`$. There the rank and auxiliary tests still hold. Only separation of labels on the full enabled kernel is in question. All other pairs on $T$ work in every trial. Even the two exact lower masks used below work in every trial.
* At this one pair, take just $`(p+1)/2`$ colliding maps out of $p$ in just $`n+1`$ trials out of $`2n+1`$. Every remaining map there can be injective on the required kernel for **every** auxiliary list. The output is wrong on $T$ and correct on every other promised mask. Reducing either bad count by one restores correctness under the same other guarantees.
* The attack works even if a test of each individual original equation is supplemented with arbitrary fixed blocks of linear consequences, each checked jointly on its own choice of a vector consistent with the coordinate flags. With block ranks $`k_j`$ it suffices that $`\sum_j(2^{k_j}-1)\lt 2^{P/4}`$ including the original equations. Count the union of blocks over all labels and trials. Fix these blocks after the matrix and before choosing the bad bank. This excludes a guarantee from exact-layer coverage plus **any** such family of local checks. It does not say that every choice of constants fails.

## A saturated member

The first order with this width range is $`P=65536`$, $`g=16`$. Take $`983040`$ unit columns. After contracting them, use $`16384`$ binary choices, $`113`$ blocks of length $`289`$ and $`16510`$ spare directions. A high mask uses $`1048591`$ columns with nullity $`112`$. Even after deleting any $`15`$ spares it still has nullity $`112`$. The numbers of auxiliary lists and label maps are both $`353`$. Only $`177`$ maps have to merge the two witnesses at the exceptional pair. Below is one specification including the choice of lifts, so the example need not assume any short dependence in the original columns.

In general set
```math
 K=15P,\quad R=P/4,\quad c=7g+1,\quad
 l=\lfloor P/(2c)\rfloor,\quad W=A-K-R-cl .
```
Enable the $K$ units in the top summand. In the remaining $`P+2g`$ dimensions use independent directions $f$, $`f'`$, $`e_1,\ldots,e_R`$, $W$ spares and $`l-1`$ private directions for each of the $c$ blocks. The total needed is $`2+A-K-c`$. Give the mark $t$ bottom $f$. Take the following ordinary columns by their bottom parts.

1. In switch $j$ supply $`e_j`$ and $`e_j+f`$. Enable exactly the choice with coefficient $`\beta_j`$ of $f$.
2. In each block enable all its private directions. If $b$ is their sum, supply three closers $b$, $`b+f`$, $`b+f'`$. Enable $b$ except in one distinguished block, where the choice is $`b+f`$ for a positive and $`b+f'`$ for a negative.
3. Enable all spares at the top weight, omitting any required number for a lower weight. Put a private direction of the first block in column $n$. Order the rest by the construction, with all extra disabled columns before column $n$.

The high masks have size $A$. Contracting the units frees every top entry. The chosen switch columns are independent by their private coordinates and cannot help represent $f$. The distinguished block contributes one extra independent direction. Each other block contributes exactly one dependence. This proves the claimed nullity and both signs at every weight, for every switch word and every choice of distinguished block. Deleting any one member of the distinguished block destroys its entire contribution of $f$ or $`f'`$. Deleting a member elsewhere can consume one nullity without changing the answer. The two signs become identical on deleting the contents of the distinguished block. **Any fixed choice of block to discard can hide the only difference**, even with the weight and nullity supplied. Components here refer to the private groups after contraction, with the mark included when testing dependence. No decomposition of the lifted matrix is assumed.

Give every nonunit, including the mark, an independent uniform top. Fill the remaining $`F=2M-A-R-2c`$ ordinary slots with independent uniform full columns. Use the lexicographically first assignment of the free bits, read by column with the mark last, satisfying the three global conditions. Take directions in their displayed order and the first private direction for column $n$. This defines a fixed member, albeit nonconstructively. No effectiveness of the choice is charged or assumed.

Here is existence including the first order. There are fewer than $`2^{M/4}`$ supports through weight $`M/32`$ among $`2M+1`$ columns by the binomial bound with $`e(2M+1)/(M/32)\lt256`$. The probability of a short nonempty dependence is at most $`2^{M/4-K}`$ by the tops. For a nonzero functional count its pattern on the units and the $F$ full columns. The prescribed unit pattern leaves $`2^{m-K}`$ possibilities and the $F$ values are uniform, costing at most $`2^{m-K-F+M/4}`$ in total. This also ensures full row rank. For a subset with $j$ units and $k$ other columns, the remaining top rectangle has $`K-j`$ rows and $k$ columns. Loss of $z$ from the smaller dimension costs at most $`4\cdot2^{-z^2}`$ by union over $z$-spaces in the smaller kernel. In dimension $a$ there are at most $`4\cdot2^{z(a-z)}`$ such spaces by counting ordered bases, since $`\prod_{j=1}^z(1-2^{-j})\ge1/4`$. Take $`z=\lceil3\sqrt M\rceil`$ and sum over $`2^{2M+1}`$ subsets. The three errors sum to less than one already at the displayed order and decrease under the bounds $`g\le\ell`$, $`K=15P`$, $`F\ge 14P`$. Rank is at least $`\min(K,j+k)-z`$, sufficient since $`m-K=P+2g`$.

## What the last check can observe

Use a negative with the first block distinguished. If a functional annihilates all its enabled columns and takes value one on $t$, it vanishes on the entire top and has bottom values one on $f$ and $`\beta_j`$ on $`e_j`$. Thus **one functional covers at most one switch word**. Conversely, setting the other bottom values to zero gives such a functional for each word.

Consider a block of equations $`Y Bx=Yt`$. A vector supported in $T$ satisfies this block unless some functional in the row space of $Y$ separates the mark from $`B_T`$. Indeed a vector outside the image can be separated from that image by extending a basis. At most $`2^{\mathrm{rank}(Y)}-1`$ nonzero functionals are available. Under the budget above choose a switch word avoiding all of them. For singleton blocks the exact threshold on this family of negative masks is $`2^R`$ distinct separating forms to cover all words. This counts forms, irrespective of their evaluation costs.

There is a stronger count for blocks. Normalizing to one on the mark cuts each eligible space of rank $k$ to $`2^{k-1}`$ possibilities. Thus even
```math
                  \sum_{j:\ k_j\ge 1}2^{k_j-1}\lt 2^R
```
suffices for evasion. This count is sharp for coverage of these switch words. For a subcube of dimension $h$ take one separating form and the $h$ individual switch-coordinate functionals for its free coordinates in a single block of rank $`h+1`$. Their span covers the subcube. Partition the words into such subcubes. This last observation only concerns the specified negative family.

## Two exact lower paths

Write $`\delta=1_T`$. Its last position is enabled. Also $`B\delta\ne0`$ by a spare coordinate. Pick disjoint sets of $`g-1`$ spares $U,V$ and let
```math
 T_0=T\setminus U,\qquad T_1=T\setminus V,\qquad
 x_0=1_{T_0},\qquad x_1=1_U .
```
Both masks have size $M$ and nullity $`7g`$. The vectors lie on the respective masks and sum to $`\delta`$. Draw the first $M$ rows of the supplier compression $C$ uniformly killing $`B\delta`$ and $`t+Bx_0`$. These directions are independent because $t$ is outside the enabled span. Draw row $`M+1`$ uniformly with value one on $`B\delta`$, and leave later rows uniform. Draw all rows independently subject to these conditions. For each of the designated bad maps require $`H(\delta,0)=0`$, drawing independently uniformly subject to this. Use the original law for all remaining choices.

Both $`(x_0,0)`$ and $`(x_1,0)`$ solve the projected problem through row $M$ for the target name, for any auxiliary list. Each is a **whole** vector on its own exact layer. With the ordinary coverage conditions on those two masks, the supplier must deliver both to their final labels before the original equations are checked. This uses completeness on the projected fibers, including on negative inputs. With fixed constants every gate is positive, so both complete records persist on their union $T$. For a designated bad map the two labels coincide. The resulting record allows every sign on every enabled coordinate and zero on every disabled and auxiliary coordinate. Every original equation test passes since its own witnessing vector is available coordinate by coordinate. The same holds for any of the stronger blocks just described. This also defeats any positive block test which accepts every complete singleton satisfying that block, since the joined flags dominate each such singleton. No invalid sign or premature presence at an earlier step is needed.

Consequently this trial accepts at anchor $M$ once a strict majority of maps are designated bad. A strict majority of such trials defeats the outer vote. Changing lists, validating zero auxiliary coordinates, retaining all branch guards, adding counts for individual masks and repeating the trial with fresh choices under these same constraints cannot fix it. A test requiring one joint witness across blocks, or choosing new tests after seeing the bank, lies outside the stated exclusion.

## Simultaneous choices

Use the pinned $`u=\lceil\log_2(n+2)\rceil`$, $`r=\lceil\sqrt{20u}\rceil`$, $`b=7g+r`$, $`d=b+6`$, $`q=g+b+d+6`$, $`p=16u+1`$. All statements below are per fixed mask until the last union. They justify the **existence of one bank** with the stated behavior. A malicious draw by itself would prove much less.

For any enabled prefix of size $s$, its original rank is at least $`s-7g`$. On intersecting its span with a fixed complement of the two special directions we lose at most two more. On that intersection the rows of $C$ are still uniform independent. At each pair with $`w\le s\le w+g-1`$ the chance of real rank below $`w-b`$ is at most $`4\cdot2^{-(r-2)^2}`$ by the rectangle count. Given sufficient rank, all auxiliary lists missing surjectivity costs at most $`2^{-6p}`$ by union over the nonzero functionals of the quotient for each list and independence between lists.

A conditioned map still has its ordinary law on any kernel missing $`(\delta,0)`$. A prefix containing its support must have the entire set $T$, hence must be that mask at $`i=n`$. Its admissible $w$ start at $`A-g+1=M`$. As soon as $`w\ge M+1`$ the extra row sees the difference. This proves uniqueness of the exceptional pair even for the supplier's wider range of pairs. For all other pairs the kernel dimension is at most $`s+d-w+b\le q-7`$. One map misses injectivity with probability below $`2^{-7}`$ by union over nonzero vectors. For each list the chance of losing the strict majority is bounded by $`2^p2^{-7p/2}\le2^{-2p}`$. Thus the probability of violating the remaining conditions is bounded per fixed mask by
```math
 \epsilon=2^{2u}\left(4\cdot2^{-(r-2)^2}+2^{-6p}+p2^{-2p}\right).
```

At the exceptional pair require every undesignated map to be injective for all lists. Put $`a_0=\lfloor r/2\rfloor`$. The same rectangle estimate gives real rank at least $`M-6g-3-a_0`$ except with probability $`4\cdot2^{-a_0^2}`$. Hence $q$ exceeds the kernel dimension by at least $`g+r+4-a_0`$. The extra error is at most
```math
             \eta=4\cdot2^{-a_0^2}+p^2 2^{-(g+r+4-a_0)}.
```
At the first order $`u=22`$, $`r=21`$, $`p=353`$ and this gap is 31. Throughout the range $`\epsilon\lt1/128`$ and $`\eta\lt1/16`$. For instance $`r\ge\sqrt{20u}`$, $`p\le17u`$ and $`u^2 2^{-\sqrt{20u}/2}`$ decreases from $`u=22`$ onward.

In every trial condition further on the remaining requirements at $`T,T_0,T_1`$ and the extra injectivities. This has probability at least $`1-3\epsilon-\eta\gt1/2`$. For a fixed other promised mask, the failure probability is then below $`2\epsilon\lt1/16`$. Choose the stipulated numbers of designated maps and trials in advance. The other trials can use zero designated maps with the same conditions on $C$. Draw trials independently with their respective conditional laws. For each other mask a majority failure costs at most $`2^{2n+1}(1/16)^{(2n+1)/2}=2^{-2n-1}`$. Union over $`2^n`$ masks fixes the bank. Its only weakened guarantee is as claimed. Good maps at the last pair reject by the ordinary upper invariant, as do good trials. This proves both integer cutoffs. For an AND instead of a strict majority at the last map vote, designate all maps in each poisoned trial. The one-state warning remains.

Run `python3 -B extreme.py` [here](extreme.py) for numerical parameters, deficit ranges and finite tests of the counting arguments. The large matrix and the bank are defined by existence proofs. These checks do not enumerate either. No independent verdict or change of graph is involved.
