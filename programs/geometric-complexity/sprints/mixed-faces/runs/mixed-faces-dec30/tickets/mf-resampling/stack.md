# Joint rank of changes on shared physical directions

**INTERSECT · vertical concatenation.** Use [fixed spaces (1)–(5)](fixed.md) at `0ddacd13a310e9980dbc96c3a2fb8ea841e20469` and [the horizontal comparison (6)](independent.md) at `09bbdfb8f9f561d14afcb47abbfc5470b8b8ec5c`. Write $`d=m^2`$, $`n=pm^{3/2}`$, $`p=m`$, $`b\le C_0 n`$. Keep their exact section model. Use $`0\lt\epsilon\le1/100`$ and a fixed allowed $`\rho\gt0`$.

## The change bound

Prescribe a label $`f\in J_0`$ and its side and word arbitrarily. There are an anchor $o$ with $`f\in J`$, the fixed maps $`Z_j,D`$ of (3), and a set $`R\subseteq J\setminus\{f\}`$ of $`O(\sqrt m)`$ labels. Put $`E_j=\mathrm{im}\, Z_j`$. The input of the following experiment is the **one physical space**

```math
 H_0=\left(\sum_{j\in R} E_j\right)\cap
             \left(\sum_{a\in J\setminus(R\cup\{f\})} E_a\right).          \qquad (9)
```

Keep the choices at $`R\cup\{f\}`$ fixed. Allow any assignment of a minimal joint decoder to every completion, with full knowledge of the anchor, the spaces, the fixed choices and each other. Then there is a path $`t_0=o,t_1,\ldots,t_s`$, $`s=\lfloor p/4\rfloor`$, each step refreshing just one previously untouched foreign label. There is one cut $`A\subseteq U`$ such that

```math
 \mathrm{rank}\left(
      x\ \longmapsto\ \left(D(V_A^{t_{i-1}}-V_A^{t_i})x\right)_{i=1}^s
                         \ \bigg|\ H_0\right)=\Omega(n).                  \qquad (10)
```

A refresh is allowed to redraw the old choice. Such steps can be suppressed. The witness uses actual directions shared by two disjoint sets of labels. **Every input in (10) can be presented entirely by labels whose choices never change.** It also has a presentation using only the second sum. The sum in (9) is inside the original $b$ slots, with neither presentation charged separately. The same cut works for the anchor identities (24), and can at the same time serve (6) for the subfamily there with $`j_*=f`$ if decoders are also supplied on that pool. The latter completions fix $f$ alone.

Equivalently the vertical stack of differences from the anchor at these same tests has the same rank, by taking partial sums. The rows of the uncut differences vanish on every slack column at the fixed labels. On $`H_0`$ the partial readings on complementary sides are opposite. Consequently the same rank is necessary on each side. Unlike filling a matrix with new columns for every resampling, this computation can never price more than $b$ dimensions.

## Sampling the fixed labels

Draw $o$ uniformly with the one prescription at $f$. Independently take a uniform sample $`R'`$ of $`l=\lceil K\sqrt m\rceil`$ labels without replacement outside $f$, with $K$ a large constant. For good anchors take $`R=R'\cap J`$. We may keep all of $`R'`$ fixed during the path. Set $`E_j=0`$ off $J$ for this paragraph and let $`H=\sum_{j\in R'}E_j`$.

Conditional on the anchor and its fixed spaces, the expected dimension added by the next uniformly sampled label is at most $`b/(l+1)`$. Indeed the increments along a random ordering are nonincreasing **in expectation**. For two consecutive labels, compare the dimension added by the second to what it would have added before the first. Exchangeability identifies the expectation of that earlier contribution with the first increment. The sum of all increments is at most $b$. Thus the expected fraction among remaining labels satisfying

```math
              \dim E_a-\dim(E_a\cap H)\gt r/4
```

is at most $`4b/((l+1)r)\le\epsilon`$ for sufficiently large fixed $K$. This step samples a small set of the **chosen** spaces, without enlarging them to the full residual spaces.

Independently order the labels outside $`R'\cup\{f\}`$ uniformly. Refresh the first $s$ in this order with independent fresh choices at each step. Call a step eligible if its next label $a$ belongs to $J$, loses at most $`r/4`$ dimensions to the restriction to $H$, and is cheap at the current test. There are fixed $`o,R'`$ as required for which with probability at least half at least $`s/2`$ steps are eligible. Indeed the anchor fails its requirements with probability at most $`2\epsilon^2+\epsilon^3`$. Otherwise there are at most $`\epsilon p`$ missing labels and the expected number failing the dimension condition is at most $`\epsilon p`$. For the price condition, before conditioning on success of the anchor, every hybrid test conditional on the **ordering and label sample alone** is uniform with the one prescription. At any step the probability of the next label being in $`J_0`$ and expensive is at most $`\epsilon^3`$. Apply Markov to the count of these three types of losses, then average over anchors and samples. The failure bound is at most $`2\epsilon^2+\epsilon^3+2(2\epsilon p/s+\epsilon^3)\lt1/2`$ for large $m$. Fix a successful pair of anchor and sample before any decoder choices.

## Two independence checks on the same positions

Now fix the jointly chosen decoder family. Expose the random path successively. Maintain a list $P$ of physical positions, initially empty. Stop adding once $`|P|\ge\alpha n`$, for a sufficiently small constant $`\alpha\gt0`$. Before that threshold, skip ineligible steps and steps with $`|P\cap S_a|\gt r/4`$. Conditional on the past before taking the next label, the latter event has probability at most

```math
         \frac{4\Delta |P|}{r(p-1-l-s)}
          \ \le\ \frac{4\Delta\alpha n}{r(p-1-l-s)}\ \le\ 1/32          \qquad (11)
```

by taking $`\alpha`$ sufficiently small, since $`\Delta=M\sqrt m/\tau`$. This uses the maximum multiplicity on **all** light slots in (4). Bounds on the slots available only at the current test would not suffice to remove the earlier positions. By Markov the chance of more than $`s/4`$ such skips is at most $`1/8`$.

At an eligible unskipped step restrict to

```math
           F_a=E_a\cap H\cap\{x:x_i=0\ \text{for all }i\in P\}.
```

Here $`F_a\subseteq H_0`$ and $`\dim F_a\ge r/2`$. Each coordinate of $P$ outside $`S_a`$ already vanishes on $`E_a`$, since $`P\subseteq U`$. By (2)–(3), on some part the old partial map after $D$ is injective on $`E_a`$. From a minor on $`F_a`$ take $`\lfloor r/2\rfloor`$ positions with independent old decoder vectors after $D$ and independent evaluations on $`F_a`$. They lie in $`I(t_{i-1})\cap S_a`$ and none lie in $P$. The fresh side and word at $a$ make each unavailable with probability $`h_{ia}\ge\tau/\sqrt m`$, where the first index here denotes the position. Append all these newly lost positions. Each stays unavailable for the rest of the path, regardless of the future choices of decoders.

The number $X$ appended in this step is at most $r$ and has conditional mean at least $`\tau r/(3\sqrt m)`$ on such steps, after exposing the label but before its fresh word and bank. Use the exponential estimate from [the proof of (8)](independent.md), with cap $r$ and zero increments on other steps. The probability of failing to reach $`\alpha n`$ while having at least $`s/4`$ eligible unskipped steps is at most

```math
                \exp\left(\alpha n/r-\tau s/(24\sqrt m)\right)
                      =\exp(-\Omega(\sqrt m))                            \qquad (12)
```

after decreasing $`\alpha`$. This follows by multiplying the conditional inequalities even with the labels exposed between steps. Thus with positive probability the list reaches the threshold. This proof allows all decoder choices to be made jointly as a function of the test, before the random ordering and draws. It makes no continuity assumption on that function.

The evaluations of the selected positions on $`H_0`$ are jointly independent. In any relation restrict to $`F_a`$ of the **last** contributing batch, where all earlier evaluations vanish. The selected evaluations of that batch are independent. Conversely take the vertical stack of the padded full differences after $D$ as a matrix on the $b$ physical positions. Its columns indexed by $P$ are independent. In any column relation examine the block of the **last** contributing batch. Earlier positions are unavailable there on both sides of the change. New positions have the independent old vectors after $D$, with their new vectors zero. These are two different uses of independence. On the input side it comes from imposing past zeros on the residuals. On the output side it comes from keeping the changed winning words fixed.

The cut stack on $`H_0`$ is a sum of rank-one terms with precisely these column vectors and evaluation functionals. Apply (5) to the $`|P|`$ positions to obtain (10) with failure probability $`2^{-\Omega(n)}`$ under one fair cut of $U$. This can be intersected with the anchor and horizontal cut requirements by the same union bound.

## Grouping the changes

One can also arrange (10) for a subsequence of just $`O(\sqrt m)`$ changes of blocks of at most $`\lceil\sqrt m\rceil`$ labels each. The order of this number of comparisons is necessary because each contributes at most $`d`$ output dimensions. Here is the modification, including the choice of a new path. A path good for single updates alone need not remain good after discarding intermediate tests.

Group the $s$ steps consecutively in blocks of $`g=\lceil\sqrt m\rceil`$ labels, possibly with a shorter last block. Within a block use the test and decoder at its **start**, committing all drawn changes at its end. The eligibility calculation still holds since each block-start test is uniform with the prescription before conditioning on the anchor and sample. We may choose the anchor and sample anew. For each block, stop appending when its contribution is at least $`r/4`$. Before that, take the old decoder vectors modulo the span of all old vectors already appended in this block, after applying $D$. On $`F_a`$ the partial rank after this quotient is at least $`r/4`$. Choose $`\lfloor r/4\rfloor`$ positions giving independent vectors in this quotient and independent functionals on $`F_a`$. Test only their loss at the new label. Previous draws within this block may already kill some of them at block end, which does not invalidate the loss on a fresh hit. They were available at block start, and earlier appended positions are excluded.

If the final count is below $`\alpha n`$, at most $`4\alpha ng/r`$ steps were skipped due to the block threshold. Take this at most $`s/8`$. In (11) and its Markov bound the next label is still uniform among the remaining ones. On the good event at least $`s/8`$ steps now offer conditional mean at least $`\tau r/(5\sqrt m)`$. Replace 24 by 80 in (12) and decrease $`\alpha`$ again. Output independence within each block follows from the successive quotients. Across blocks the same last-block argument works, as the appended positions stay unavailable. Input independence still uses each individual step. This proves the grouped assertion.

## What stability would exclude this width

In particular, suppose one can select minimal decoders so that for every fixed prescription and every such grouped path the **span of the rows of all decoder differences**, padded in physical coordinates, has dimension $`o(n)`$. The same bound then holds on every common cut by coordinate restriction, after postcomposition and on any input subspace. This contradicts (10). Already a uniform bound $`o(d)`$ on the rank of a decoder change for every change of at most $`\lceil\sqrt m\rceil`$ labels suffices, by adding the ranks of the $`O(\sqrt m)`$ changes. For single updates a uniform $`o(m^{3/2})`$ bound suffices by the first version. Any such stability hypothesis along a family forces $`b=\omega(pm^{3/2})`$ by applying the argument on a hypothetical bounded-ratio subsequence. No such hypothesis was used to force (10).

In (6), individual label outputs can change substantially while the same inputs are reused. In (10) even the independent **input** directions on which changes are visible have order $n$, after quotienting out all presentation redundancies. This still fits in $`O(n)`$ coordinates. A further gain would require more than the existence of high-rank changes in this one physical space.
