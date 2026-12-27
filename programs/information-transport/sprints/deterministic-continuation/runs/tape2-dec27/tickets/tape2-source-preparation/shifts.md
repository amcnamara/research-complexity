# Why arbitrary cyclic shifts fail

Take the [priced readers](cost.md) including both kinds of checks, with the masks fixed before the data. Give every group the same schedule. They may now use **arbitrary translations** in place of the earlier hierarchical injections. This is an inexpensive schedule when each displacement has a short formula. Even an expensive choice of the displacements has the following defect.

## A negative test with genuine opposite labels

Use the notation $`M,K,p,H,r,Q,q,Z`$ of [the reduction](cost.md#what-would-suffice). Index the $M$ rows of each traversal by an abelian group $G$ of order $M$. The indexing may differ between traversals. In each layout give its sites distinct labels in the same group, fixed across traversals. Assume that on some

```math
u=64rp
```

traversals, each assigned site of a row $x$ has label $x+d$ for one of at most $h$ possible offsets per layout and traversal. Which offset is used may depend on $x$. The layout must still be injective in each traversal. Let $I$ index all distinct offsets in these lists, and suppose

```math
|I|\log_2(2rh)\le q/2 . \qquad (4)
```

Every collection of cyclic shifts satisfies this eventually with $h=1$, since $`|I|\le ru`$, $r$ is fixed and $`p=o(q)`$. This includes shifts chosen independently across the traversals, and the two-pass rotation $`x\mapsto x+d\bmod M`$ costs only one comparison per pass at a site once $d$ is given. Taking zero shift throughout is the simplest failure. More generally $`h\log(2h)=o(\sqrt m)`$ suffices even with all offsets distinct, since $`p=O(q/\sqrt m)`$.

**Claim.** With these layouts and the specified checks, every planted YES has at least $`2^{16Z}-2^{8Z}`$ genuine NOs within $33Z$ suffix positions preserving both observed quantities on **every** reader. This holds even through halt for the two filtered observations, since no other crossing uses the signal states. This does not assert preservation of arbitrary crossing records, donor existence, or a shared time bound.

## A small set serving many traversals

Put $L=2rh$. Form the following set of distinct sums with the listed offsets $`d_i`$.

```math
X=\left\{ \sum_{i\in I} b_i d_i: 0\le b_i\lt L,\quad b_i\text{ integral}\right\}\subseteq G .
```

By (4), $`1\le |X|\le L^{|I|}\le\sqrt Q`$. For each $i$ at most $`|X|/L`$ points $`x\in X`$ satisfy $`x+d_i\notin X`$. This is the abelian case of [Cavaleri, *Computability of Følner sets*, v2, Definition 1 and Lemma 3, pp. 5–6](https://arxiv.org/pdf/1606.04293v2#page=5), with the direction reversed. Here is a direct proof. Any representation of a point exiting in direction $`d_i`$ must have $`b_i=L-1`$. Hence $`x-kd_i\in X`$ for every $`0\le k\lt L`$. These points, over all exiting $x$ and all $k$, are distinct. If $`x-kd_i=y-jd_i`$ with $`k\gt j`$, then $`y+d_i=x-(k-j-1)d_i\in X`$, contradicting exit of $y$. This works with torsion and collisions among sums. See [Boxes.lean](Boxes.lean) for the checked inequality.

For each of the chosen traversals at least $`|X|/2`$ row indices in $X$ have **all** their assigned site labels in $X$. Indeed take a union bound over the at most $rh$ possible offsets for that traversal. Keep these rows. If there are $e$ kept rows in the group, then

```math
32rp|X|\le e\le 64rp|X|,\qquad eH=O_r(pQs\sqrt Q)=o(Z).
```

There are at most $`r|X|`$ incident sites. In particular the reduced graph test itself fails. Delete a site of current positive degree at most $p$ and all incident rows whenever possible. This removes at most $`pr|X|`$ rows over the entire process, leaving a nonempty selection as prohibited in that test, on fewer than $V$ sites.

## A common change of the actual input

Keep all other input bits fixed. Vary the $eH$ raw row bits by binary addition. Each affected site gives at most

```math
p\lceil H/q\rceil q+2qa\le 2pH
```

binary linear constraints to preserve its checks, eventually. Both fields have characteristic two, and multiplication by a fixed field element and zero padding are linear on the chosen binary coordinates. This count includes all bit moments, even after the marker. It includes the final group's row moments if relevant. Distributed labels or a different choice of distinct evaluation points do not help. For all layouts together the total is at most $`2prH|X|\le eH/16`$. Thus differences preserving the checks span dimension at least $15eH/16$ by rank and nullity.

On an input with these preserved values, every data pass uses its original advances. All window offsets agree, hence all near and far advances agree. The readers not checking this group use its data as window letters or sequential copies, with advance locations fixed by checks on the preceding group or by their copy schedules. These other uses never enter the raw row moments of the changed group in those readers. A later group's checks depend on its own raw data. The auxiliary marker signals depend only on the stored checks. All motions during these phases can use the fixed scans and window padding of [the pinned implementation](https://github.com/amcnamara/research-complexity/blob/e9e397f574b6a8619ce056768e677591fc1ca4a2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-coupled/readers.md#local-storage). Thus the departure **cells** of the suffix advances and the filtered lists at every individual work edge agree. This suffices for every common tile partition. The general fallback may read different values and reach different verdicts.

Use $`\lceil32Z/(eH)\rceil`$ groups, taking independent differences of this kind on each. They exist because $B/T$ grows faster than $Z$, from $`T\le Q^{11}`$ and $`B\gg Q^{16}`$. The number of positions allowed to vary lies between $32Z$ and $`32Z+eH\le33Z`$. The joint dimension is at least $30Z$. From any reference this gives at least $`2^{30Z}`$ distinct continuations. Removing the entire YES catalogue leaves more than claimed. In particular the NO can be selected separately at every original seed without changing that marginal.

This test excludes a class of common cheap masks, including ones with constantly many different offsets per traversal after an agreed relabelling. It places no lower bound on selection time for **other** masks. It also does not address general nonlinear reports. An ordered injection can have many displacements in a single forward pass.
