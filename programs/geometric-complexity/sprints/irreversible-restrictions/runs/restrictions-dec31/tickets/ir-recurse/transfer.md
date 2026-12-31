# The instability can be added within the two budgets

**RECURSE · conditional transfer in the real matrix relaxation.** Suppose the cheap dictionaries necessary in [equation (19)](subspaces.md) exist along some sequence. Then ones with the **same asymptotic budgets** exist on which even the shortest spanning lists defeat the projected stability criterion following (20). We can prescribe how small the positive eigenvalues must be in advance, and allow regrouping up to a quarter of the output length. The existence premise remains open.

This strengthens [the unconditional example](grouping.md) at `e1fb35a2f938be4d9b967ca642ea94b7b5973d34` in a different direction. Its selected lists were relatively long. Here we will preserve a given cheap representation on almost all rows. A projection can annihilate the whole set of added target rows, so a second independent family of directions will protect the rank. The old entries may be grouped with the new ones arbitrarily.

## Statement

Set $`D=u^2`$, $`l=\log_2(2u)`$. A dictionary consists of real $`u\times u`$ matrices. A list for sign $a$ must span $`E_a=\{az^\top:z\in\mathbb R^u\}`$ before projection. Assume a dictionary of length $L$ with such lists of length at most $s$ on all signs, where

```math
                 L=O(Dl),\qquad s=O(ul^2).                                     \qquad (31)
```

Choose an integer $q$ with $`l^{3/2}\le q=O(l^2)`$, put $`h=qu`$, and prescribe *any* $`\tau=\tau(u)\gt0`$. For all sufficiently large $u$ there is another dictionary of length at most $`L+O(Dl^{3/4})`$. For each sign $a$ its minimum list length $`m_a`$ is at most $`s+3h`$. For **every** common orthogonal projection $P$ of rank at least $`D/2`$, outside an $`o(1)`$ fraction of signs, **every** list of length at most $`m_a+h/32`$ spanning $`E_a`$ and **every** partition into groups of size at most $`\lfloor u/4\rfloor`$ satisfy

```math
                  b_\tau\ge h/2.                                               \qquad (32)
```

As in (20), $`b_\tau`$ counts eigenvalues strictly in $`(0,\tau)`$ of the sum of orthogonal projectors onto the projected group spans. The bad fraction bound is uniform over $P$. Two choices are useful.

* With $`q=\lceil l^{3/2}\rceil`$, both overheads are little-oh of the respective scales in (31).
* With $`q=\lceil l^{3/2}+s/u\rceil`$, the bounds (31) still hold and $`m_a\le4h`$. Thus (32) covers all lists within a factor $`1+1/128`$ of the minimum for their own sign.

## Reserve a prefix and separate the costs

Let $`B=\lfloor\log_2(u/l^{5/4})\rfloor`$. Use $q$ blocks of $B$ rows at the start, occupying $`O(l^3)=o(u)`$ rows. Zero out these rows in the old dictionary to form the **tail**. For each sign the tail alone spans its target restricted to the remaining rows with at most $s$ entries, by the original hypothesis. Let $`s_a`$ be the minimum length for this tail task.

Use the colors, representatives and target matrices $`d_{c,j}`$ from [the construction](grouping.md#construction-and-minimum-length) on the prefix. Each color now has $`3u`$ entries, with $`d_{c,j}=0`$ for $`j\gt u`$. Give it two independent $`D\times u`$ matrices $`N_c,M_c`$ and two arrays of $`3u`$ coefficient columns $`\gamma_{c,j},\eta_{c,j}\in\mathbb R^u`$. Choose all these scalar entries algebraically independent over the field $F$ generated over the rationals by the entire tail. Use

```math
             N_c\gamma_{c,j}+\epsilon M_c\eta_{c,j}+\epsilon^2 d_{c,j}, \qquad
             1\le j\le3u .                                                       \qquad (33)
```

The added count is $`3qu2^{B-1}=O(Dl^{3/4})`$. Write $A$ for the concatenation of all $`N_c,M_c`$, and $`I(a)`$ for the $`2h`$ coefficient coordinates of the one selected color in each block. For every $`\epsilon\gt0`$ the canonical $`3h`$ prefix positions span all their targets and $`A\mathbb R^{I(a)}`$, since the last $`2u`$ coefficient pairs per selected color form a basis.

Consider lists of length at most $`p=s+4h=o(D)`$. For each list, take the direct sum of its separate coefficient spans in the two banks of every color. This has dimension at most $`2p`$. By minors, $A$ embeds it into a space meeting the span of the selected tail entries, selected targets and $`E_a`$ trivially. The latter span has dimension at most $`p+u`$ and is defined over $F$. Indeed $`3p+u\le D`$ eventually, so an embedding into a complement is possible over the field of the coefficients, exactly as in the proof of (25). This is independent of $`\epsilon`$.

Any combination producing an element of $`E_a`$ therefore cancels both noise terms, separately for every color. The tail has to do its own task. Each prefix block needs at least $u$ dimensions from the kernels of its stacked coefficient matrices. A color with $m$ distinct selected entries contributes at most $`(m-2u)_+`$ such dimensions. Thus each block costs at least $`3u`$ positions. With only one contributing color the whole selected pattern is forced, since the prefix block of the desired space uses that pattern. With multiple contributing colors at least $`5u`$ positions are needed. This proves

```math
                    m_a=3h+s_a .                                                \qquad (34)
```

For a list of length $`m_a+r`$ with $`0\le r\le h/32`$, at most $`r/(2u)`$ blocks can lack a full selected color. At most $`2r`$ canonical prefix entries are missing, and at most $`3r`$ prefix positions are extras, including any repeats. We will **keep every tail position** in its own group.

## Loss inside the leading bank

The local bound (26) still holds for all $`3u`$ leading columns $`\gamma_{c,j}`$ of one color. For a subspace $E$ of dimension $e$, put $`w=u-e`$. Write $`k_J\le u/4`$ for the size of each disjoint group and $`t_J`$ for its span's intersection dimension with $E$. Set $`R=\sum_J t_J`$. A basis of $E$ can be normalized to the identity on $e$ chosen rows, costing just $`ew`$ parameters. Choosing columns modulo $E$ as in (26), the cost saved by omitting $`t_J`$ columns is at least $`t_J(w-k_J+t_J)`$. Algebraic independence yields

```math
 w(R-e)\le\sum_J t_J(k_J-t_J)
        \le\frac u4\min(R,3u-R).                                               \qquad (35)
```

For the second inequality bound either factor by $`u/4`$, using $`\sum_J k_J\le3u`$. If $`R\gt4e`$ and $`e\le u/2`$, the left side exceeds $`uR/4`$. If $`R\gt4e`$ and $`e\ge u/2`$, then $`e\lt u`$, $`R-e\gt 3u/2`$ and $`3u-R\le 2w`$, again impossible. Hence $`R\le4e`$. By [the filtration proof](Grouping.lean) the factor four persists on joint subspaces of the leading bank across colors.

## Limiting tail spans and the common projection

We show that (32) holds for all sufficiently small positive $`\epsilon`$ at each fixed large $u$. Suppose otherwise. Take a sequence $`\epsilon_i\downarrow0`$ and violating projections $`P_i`$, meaning that the fraction of failing signs exceeds

```math
                         \delta=128(D/h)2^{1-B}=o(1).                          \qquad (36)
```

Here $`q\ge l^{3/2}`$ and $`2^B\ge u/(2l^{5/4})`$. Pass to a subsequence with a fixed set of failing signs and fixed offending lists and partitions for them. This uses finiteness, with (34) independent of $`\epsilon`$.

For **every** subset $U$ of at most $p$ tail indices, let $`Q_{U,i}`$ be the orthogonal projector onto their span after $`P_i`$. Pass to a further subsequence where all these projectors converge to $`Q_U`$ and $`P_i`$ converges to $P$. The limits are projectors with the same containment relations. Their ranks are eventually constant by the trace. In particular $`\mathrm{rank}(P)\ge D/2`$. **The range of $`Q_U`$ may be larger than the span obtained by applying $P$ to the same entries.**

The entries of the entire limiting tuple $`(P,(Q_U)_U)`$ together have transcendence degree at most $`D^2`$ over $F$. To see this, first pass to a subsequence choosing the same independent columns as a basis in every $`Q_{U,i}`$. Hence every tuple entry before passage to the limit is a rational function over $F$ of the $`D^2`$ entries of $`P_i`$, by the Gram formula, using fixed expressions throughout the subsequence. Any $`D^2+1`$ such rational functions satisfy a common nonzero polynomial relation over $F$. For instance, products up to degree $d$ in those functions outnumber monomials in $`D^2`$ variables up to degree $`O(d)`$ after clearing a common denominator, for large $d$. The relation passes to the limit by continuity of the polynomial even when the denominators vanish there. This proves the degree bound simultaneously, without charging for separate tail lists.

For each $a$ take the span $`K_a`$ in $`\mathbb R^{I(a)}`$ of all subspaces

```math
             \{z\in\mathbb R^{I(a)}: PAz\in\mathrm{im}(Q_U)\},
             \qquad |U|\le p .
```

As in (28), the joint span of the $`K_a`$ has dimension $`\rho\le4D`$. Take a basis from the generating union, so each basis vector is associated with one $U$ and one sign. Keep the limiting tuple and all but $`\rho`$ pivot columns of $A$. Each basis vector needs $`2h`$ coefficients, and its image under $A$ needs at most $`D/2+p`$ coefficients on columns of $`\mathrm{Id}-P`$ and $`Q_U`$. The omitted columns can be solved for over the field of this data. Independence of the entries of $A$ over $F$ gives

```math
                         \rho(D/2-p-2h)\le D^2 .                               \qquad (37)
```

This implies the claimed bound since $`p+2h=o(D)`$. The pivot coordinates separate every $`K_a`$. Each pivot occurs in $`I(a)`$ with probability $`2^{1-B}`$. Thus $`\mathbb E\dim K_a\le4D\,2^{1-B}`$, and except on a fraction at most $`\delta`$ we have $`\dim K_a\le h/32`$. Choose one of the fixed failing signs with this property and put $`d_a=\dim K_a`$.

## The same tail rank on both sides

Let $U$ be the tail indices of the offending list and $`d=\mathrm{rank}(Q_U)`$. We first bound the rank of the sum $`T_i`$ of the group projectors from below. At the limit, the columns of $`PA`$ on $`I(a)`$ have rank at least $`2h-d_a`$ modulo $`\mathrm{im}(Q_U)`$. Select independent ones modulo that space and use continuity of $`(\mathrm{Id}-Q_{U,i})P_i A`$ along the subsequence. By the helper identity after (33), the full projected canonical prefix together with the tail would have rank at least $`d+2h-d_a`$ for large $i$, regardless of the small positive $`\epsilon_i`$. The actual list omits at most $`2r`$ canonical positions. Hence

```math
               \mathrm{rank}(T_i)\ge d+2h-d_a-2r .                             \qquad (38)
```

For an upper bound on the number of large eigenvalues, temporarily remove at most $`3r`$ prefix extras. In each group keep **all** its tail positions and a maximal subset of the remaining prefix columns whose leading terms $`PN_c\gamma_{c,j}`$ are independent modulo the **whole** space $`\mathrm{im}(Q_U)`$. The leading coefficient columns within the group were independent before applying $`PN_c`$, using disjoint coordinates for different colors. Thus the number further omitted is the dimension lost on the group's leading coefficient span. The relevant kernel is contained in $`K_a`$ after padding with zeros on the second bank. By (35) and the filtration (27) this discards at most $`4d_a`$ further positions across all groups.

For group tail indices $`U_J\subseteq U`$ the reduced projector converges. Indeed it is $`Q_{U_J,i}`$ plus the projector onto the reduced prefix columns after applying $`(\mathrm{Id}-Q_{U_J,i})P_i`$. These latter columns have independent limits by the larger-space test just made. The limiting ranges all lie in the sum of $`\mathrm{im}(Q_U)`$ and the projected leading bank of the selected colors, of dimension at most $`d+h`$. Compression of the sum to its orthogonal complement tends to zero. Restoring positions adds rank at most $`3r+4d_a`$ as in (30). Hence for all large $i$ at most $`d+h+3r+4d_a`$ eigenvalues reach $`\tau`$. By (38),

```math
                     b_\tau\ge h-5d_a-5r\ge h/2 .                              \qquad (39)
```

This contradicts the chosen failure. The tail rank cancels even if every group mixes old and new entries, and the limiting argument allows $`P_i`$ to depend on $`\epsilon_i`$. This proves (32).

## Decision and coverage

At (31), [inequality (20)](subspaces.md#testing-cancellation-on-the-selected-list) already implies the necessity of some small eigenvalues for modest group sizes. Here the threshold can be arbitrarily low, the groups linear in $u$, and the failure almost everywhere. The result addresses a possible repair by optimizing the choice of list, projection and grouping **inside a supplied dictionary**. It neither forbids changing dictionaries nor supplies (31). It does not control how much the small eigenvectors see of $`E_a`$. In fact a common projection can kill all the prefix targets. A bound using only the portion of the sign space carried by such directions has a different hypothesis.

No assertion is made that the enlarged dictionary comes from a circuit, that its columns obey sequential gate constraints, or that its lists can be tight on a common lifted face. Even the little-oh overheads in the first choice above need not fit the net budget of a record. Both unrestricted rates remain **Open**.

[Tail.lean](Tail.lean) verifies the factor four from the parameter inequality in (35), and the final cancellation in (39). It uses only `propext`, `Classical.choice` and `Quot.sound` in both axiom reports. The field, compactness and rank arguments are hand deductions, including the derivation of the parameter inequality and its application to the limiting subspaces.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-recurse
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Tail.lean")
node graph/github_math.cjs "$d/transfer.md"
```

For a finite check run `python3 -B tail_checks.py` in this directory. Take one color with $`u=8`$, project away every target and retain the two noise banks. In two additional coordinates project onto the line through $`e_0+t e_1`$, giving the leading bank a component on $`e_0`$. The tail vector $`e_1`$ has projected span tending to the $`e_0`$ line although its projection vanishes at zero. At $`t=1,2^{-8},2^{-16}`$ with $`\epsilon=t/2^{20}`$, exact rational arithmetic checks rank 17 and a total compression trace below $`1/512`$ on the second bank for every partition into singletons and pairs, via 975 separate group tests. This verifies a concrete rank jump calculation, without testing the genericity or simultaneous projection quantifiers.
