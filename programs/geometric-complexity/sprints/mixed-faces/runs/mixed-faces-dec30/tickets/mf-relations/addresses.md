# Reassigning every value on the same fiber supports can still fail

**INTERSECT · second obstruction.** [Relation test](relations.md) at `c291f0ada24169b6576a95f2fcfc0abb88b35727` · [Parent rank construction](../mf-intersect/rank.md) and [numerical rank tests](../mf-intersect/shared.md) at `4e552f9a5d5b21cef1b8d9a4a370cd471b6cae7a`.

At $`p=m`$ there are fixed sections at width $`O(pm^{3/2})`$ passing the previous subset and shared-space rank tests, including the numerical version, with this stronger failure. **No choice whatsoever of the nonzero values on the same supports preserves all the required dependencies.** The impossibility even allows arbitrary real entries ignoring lift feasibility. In particular rank comparisons with full matching minors can miss a failure inherent in the supports across tests.

We also price a more restrictive task. Suppose auxiliary masks are assigned to abstract word addresses first, and must tolerate *every* bijection from addresses to actual binary words, with the numerical values allowed to adapt to the bijections. The number of slots then has exponential rate $`1/2`$ in $m$, up to polynomial factors. This is a diagnostic. The original designer is free to assign supports directly to the given words.

## A subspace determined by the actual coefficients

Fix a single label, and keep other labels' test choices fixed. Write $`h=m-1`$ and use the $`2^h`$ left words $`x=(x',0)`$, always fixing the left bank to some $`q=(q',0)`$ among these words. Right words remain unrestricted. For a list of $b$ slots let $`S_x\subseteq[b]`$ be the indices nonzero somewhere on the fiber with left word $x$, regardless of the right word. These masks use the section before deleting any slot. Ignore other rows which never contribute on the displayed columns at these tests.

Allow in addition any extra rows with the following property. For each fixed $x$, at most $`m-1`$ of them are nonzero somewhere on its fiber **and** available at least once as $q$ varies. The lists can depend on $x$. This allowance makes the lower bound robust to changing even the base literal values.

Let $`z(x,y)`$ denote the column on the $b$ listed slots before deletion. If (2) of [the relation test](relations.md) holds, each $q$ supplies a single linear map $`V_q`$ on the listed rows, with zeros on $`S_q`$, plus terms on available extra rows. Its full output at $`(x,y)`$ is $`(x-q)y^\top`$. For each $x$, take the $m$ differences of the full columns at $`(x,e_i)`$ and $`(x,0)`$. There exists a nonzero real coefficient vector $`u_x`$ killing the extra rows that can contribute, by the $`m-1`$ bound. Use that same combination at every $q$. On the listed coordinates set

```math
 t_x=\sum_{i=1}^m (u_x)_i\big(z(x,e_i)-z(x,0)\big),\qquad
 V_q t_x=(x-q)u_x^\top,\qquad \mathrm{supp}(t_x)\subseteq S_x .         \qquad (8)
```

The freedom to choose these vectors separately for each $x$ only strengthens the obstruction. The use of the **same** $`t_x`$ for all $q$ is essential.

On $`L=\mathrm{span}\{t_x\}`$ define $`M=V_0`$ and let $U$ be the first row of $`V_0-V_{e_1}`$ as a vector-valued map. Thus $`U t_x=u_x`$ and $`V_q t=M t-q(Ut)^\top`$ for every $`t\in L`$. For the coordinate space $`\mathbb R^{S_q}`$ of vectors supported on $`S_q`$,

```math
 M t=q(Ut)^\top\quad(t\in L\cap\mathbb R^{S_q}),\qquad
 U(L\cap\mathbb R^{S_q})\ne0 .                                        \qquad (9)
```

Indeed $`V_q`$ vanishes on that coordinate space, and $`t_q`$ witnesses the nonzero image. Hence $`q_a=1`$ exactly when row $a$ of $M$ does **not** vanish on the intersection. Only the subspace and $M$ are needed to read the word from its mask. Equal masks cannot encode different words. Equation (9) is a simultaneous constraint on subspaces, beyond estimating their dimensions.

## Counting the address assignments

Fix masks $`S_z`$ on $`2^h`$ abstract addresses $z$. Vary the bijection assigning left words to these addresses. Even when all entries, auxiliary maps and allowed extra rows are chosen after that bijection, at most

```math
                  2^{O((b^2+m^2b)(m+\log_2(b+2)))}                     \qquad (10)
```

bijections can satisfy (8).

Represent $L$ as the kernel of a padded $`b\times b`$ matrix. Extend $M$ linearly to the ambient space. These use at most $`b^2+m^2b`$ real parameters. For each fixed mask restrict the kernel matrix to its columns in the mask. Append, in turn, the $m$ coordinate functionals giving each output row of $M$, restricted to the same columns. The rank rises precisely when that output row does not vanish on $`L\cap\mathbb R^{S_z}`$. For each rank threshold use **one polynomial** equal to the sum of squares of all minors of the threshold size. This works over the reals, including for the empty mask by using rank zero there. The degree is at most $`2b`$ and the number of polynomials at most $`2^h(m+1)b`$. The zero-pattern bound proved in [the first obstruction](relations.md) proves (10).

There are $`(2^h)!`$ assignments, with binary logarithm at least $`(h-1)2^{h-1}`$ by counting the last half of the factors. Thus at polynomial width the fraction of admissible assignments is at most $`2^{-\Omega(m2^m)}`$. Admitting every assignment forces $`b=\Omega(2^{m/2})`$. Indeed for $`b\le2^{m/2}`$ the logarithmic factor in (10) is $`O(m)`$, and $`m^2b=o(2^m)`$. This does not require any count on the precision of the allowed maps.

## Applying the obstruction to the parent without changing its rank tests

Use the grouped construction of [rank.md](../mf-intersect/rank.md) without the optional ten labels, then the independent doubled boxes of [shared.md](../mf-intersect/shared.md). At one label permute the left arguments of the private code and all shared tables together on the last-bit-zero subcube, leaving the other words unchanged. Keep the true projected atoms, price base and test family fixed. The existence proof in the parent supplies one set of tables before this permutation.

Every permutation preserves the distance claim, the incidence of forbidden rows and columns up to renaming the tested arguments, and every losing matching size. The bound on the rank of a star still holds on the actual binary words. Consequently (R) still follows for all subsets at every test. Rechoose the auxiliary values by the simultaneous matching-minor argument. The numerical shared-space tests still hold. This is an assertion about the full family, even when the ranks of particular subsets change.

For (8), list the auxiliary rows with the permuted masks. On one-selector atoms the inactive-piece slacks are zero. The selector weight of the label is positive on some winner and the two free-bank literal slacks at every position are each positive on some winner. Mixed output box slacks are strictly positive on winners. Zero weights and their scaled coordinates on other labels give zero at the label under study. The lower and upper left literals at a bit have only one positive slot per fixed $x$. At the last bit, fixed to zero throughout, that positive slot is never available. Thus at most $`m-1`$ extra rows can contribute on a given fiber, even if their nonzero values are reassigned arbitrarily. This verifies the extra-row premise. The count (10) now excludes almost every permutation. The parent's ranks and available-slack tests alone cannot imply any simultaneous numerical realization on these supports.

## Matching exponential rate for the additional robustness requirement

Here is the precise comparison model. Use the parent's price base and one fixed section on its literal and mixed-box coordinates. Prespecify supports for the extra box rows on the abstract addresses of the two banks at each label. Allow arbitrary independent permutations of each bank's addresses at each label. For each such assignment, choose all auxiliary values on those supports once, then require (2) on all tests and atoms. The preceding lower bound applies by varying only the one permutation already tested. For an upper bound use $`O(N+pm^2 2^{\lceil m/2\rceil})`$ inequalities, where $N$ is the projected coordinate count.

Split each fixed-bank address into two strings $`(u,v)`$ of lengths $`\lfloor m/2\rfloor,\lceil m/2\rceil`$. For one position let $`f(u,v)`$ be its bit after the assignment and let $g$ be the actual opposite-bank bit at another specified position. If the prescribed fixed word has address $`(a,b')`$, the required entry is

```math
 (f(u,v)-f(a,b'))g
 = (f(u,v)-f(a,v))g
     +\sum_{c\ne b'}(f(a,c)-f(a,b'))\,1_{\{v=c\}}g .                   \qquad (11)
```

For each possible $a$, preinstall two rows supported precisely on $`u\ne a`$ at that label, with values one and $`2+(f(u,v)-f(a,v))g`$ there. For each possible $c$, preinstall two rows supported on $`v=c`$ with values one and $`2+g`$ there. Both rows in each pair are zero elsewhere. Use independent boxes $`[0,4]`$, so their upper slacks are always positive. Subtract twice the first row from the second in each used pair. The first selected pair and each used second pair vanish at every winner of the test. All values were fixed before that test. Repeat for every entry, label and orientation, transposing the positions as needed. Use the same inactive-atom boxes as in [the relation model](relations.md). All supports are fixed on the addresses before the permutations. This proves the claimed upper bound and, at balance, rate $`2^{m/2+O(\log m)}`$ for this additional requirement.

The conclusion concerns a support family chosen before learning the binary assignment. In the actual ticket the designer knows all the binary names before choosing the supports. Neither the exponential bound nor the need for any permutation invariance follows for that designer.
