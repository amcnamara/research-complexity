# A common trial for all right sides of an independent mask

**MERGE · reuse · candidate.** Adapt the [prefix tables of WINDOW](https://github.com/amcnamara/research-complexity/blob/bef9da7ab8d39e91a80e31a690f671b8fd67a8e5/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/supplier.md) to the independent inputs used in the nullity reduction. That construction supplies the prefix invariant, auxiliary columns, addition of named solutions, completeness argument and internal votes. We change the addition and routing, include many target names, and stop **before** any vote over complete decisions. The outer guards will charge that vote once. This is a new use of candidate work, with no independent review here.

Let $`n=\Theta(P)`$, $`16\le g\le\ell=\log_2 P`$. Fix a binary matrix $A$ with $n$ columns, $O(n)$ rows and a list of $O(n)$ fixed right sides. A trial is a distribution over positive binary circuits on the $n$ mask bits alone. For each **fixed** mask $S$ with

```math
          a\le |S|\lt a+g,\qquad A_S\ \text{independent},
```

the circuit gives **all** the span answers simultaneously, except with probability at most $`P^{-4}`$ for sufficiently large $P$. The condition of success depends on the enabled columns and the trial, independently of the right sides. Every circuit has size

```math
                         P^4\,2^{g+O(\sqrt\ell)} .                    \qquad (1)
```

No validity bit is returned. Failed trials and inputs outside the promise still use only positive gates. All positions, matrices, right sides and samples other than the input mask are wiring constants. The trial is for proving deterministic nonuniform existence. Mask-dependent randomness would not suffice.

## Affine addition by linear projections

A table for vectors $v$ and a linear map $H$ to $q$ bits has a presence at each label $H v$ and two separate flags for the two possible values at each coordinate. A true table takes the OR over all its vectors. A stored table may be smaller entrywise. A complete row has presence and at least one value at every coordinate. In an injectively labeled true set every complete row of a smaller table is a genuine vector.

Consider two such tables for affine fibers with a common direction space, possibly empty. The full sum is the set of all pairwise sums. We want a table below its true table, with equality for exact inputs. For presence use the projected set of labels in dimension $k=q$. For the two signs of coordinate $i$ use the set of **pairs** $`(H v,v_i)`$ in dimension $k=q+1$. Handle each projection separately. If desired, first clear each row lacking completeness by a positive AND with its completeness test.

For each linear form $u$ and bit $s$ compute whether the first set contains a point of value $s$ and do the same for the second set. At each form combine the two pairs of flags by binary addition of their bit values. In detail,

```math
  L_{u,s}=\bigvee_{\langle u,x\rangle=s} L_x,\qquad
  D_{u,s}=\bigvee_{b=0,1} (L_{u,b}\land R_{u,s+b}),\qquad
  Z_z=\bigwedge_u D_{u,\langle u,z\rangle}.                              \qquad (2)
```

Here $R$ has the same first transform as $L$. All subscript arithmetic is fixed over the binary field. If the input projections are exact and nonempty, their sum is affine. Every point outside it is separated by a linear form constant on that sum, so (2) gives exactly the sum. The zero form handles an empty input. For arbitrary smaller tables monotonicity bounds the output by the exact sum table. In particular it is harmless that the witnesses for distinct forms may differ. This argument would be false for general nonaffine sets. It applies to each projected coordinate, with no requirement to choose one joint approximate vector.

Both transforms cost $`O(k2^k)`$ gates. For OR, start with two entries $`(L_x,0)`$ per word. After $j$ steps the index consists of $j$ form bits and the remaining point bits. The entry at sign $s$ is the OR over processed point bits with partial dot product $s$. Replace the next point bit by its form bit $b$ by combining the entries at signs $s$ for point bit zero and $s+b$ for point bit one. For AND, start with $`(D_{u,0},D_{u,1})`$ and replace form bits by point bits, combining the same way with AND. The entry at sign zero at the end is $`Z_z`$. Each layer uses a constant number of binary gates per word. Thus a table sum for vectors of length $N$ costs $`O((N+1)(q+1)2^q)`$. A chain of sums continues to have a true affine fiber as an upper bound. If one incoming named fiber is empty, full sums using it stay empty.

## Prefix states and true fibers

Take $`u=\lceil\log_2(n+P+2)\rceil`$, $`r=\lceil\sqrt{40u}\rceil`$, $d=r+6$, $q=g+d+r+6$, $p=32u+1$ and $N=n+d$. Use these independent fair binary arrays.

* Replace $A$ by $D=CA$ for a common random projection with $n$ output rows. Use the same $C$ on every right side.
* Sample $p$ auxiliary lists $`E_j`$ of $d$ columns in $n$ rows, and $p$ label maps $`H_l`$ on $N$ coordinates with $q$ output bits.
* For temporary routing take $p$ maps $`G_s`$ on the same coordinates with $`v=r+\lceil\log_2(q+1)\rceil+6`$ output bits each.

Use the projected right sides, zero, all $`D_i`$ and all auxiliary columns as names $R$. Their total number is $O(n)$. For each possible anchor weight $b$ in the interval, prefix $[i]$ and guessed count $`0\le w\le\min(i,b)`$, guard all table bits by

```math
               |S\cap[i]|\ge w,\qquad |S\setminus[i]|\ge b-w .           \qquad (3)
```

Shared prefix and suffix threshold tables cost $`O(n^2)`$ gates by the recurrence for at least $k$ among the first $i$ bits. At a live pair, $`w\le |S\cap[i]|\le w+g-1`$. At $`|S|=b`$ only the true count lives. At a live pair and list $j$ the true fiber for $R$ is

```math
 F(i,w,j,R)=\{(x,z):\mathrm{supp}(x)\subseteq S\cap[i],
                     \ (Dx+E_j z)_{[w]}=R_{[w]}\}.
```

The notation $[w]$ selects the first $w$ rows. The kernel is the fiber at zero. For each $`H_l`$ store a table for this fiber. We require a bitwise upper bound by the true table for every live pair on a good trial, and equality at $`|S|=b`$. Dead states store zero. At $i=w=0$ initialize with $x=0$ and all $`2^d`$ possible auxiliary words. Thereafter take the OR of the following two branches, then apply (3).

1. Copy the table at $i-1,w$ if available. This always preserves the upper bound, even when $i$ was enabled.
2. Require $`w\ge1`$ and the actual input bit $`S_i`$ for inclusion. Use the tables at $i-1,w-1$, treating missing states as zero. Work for each new list $j$ and old list $k$. Guess a bit $`\lambda`$ at position $i$ and new auxiliary word $c$ by parallel enumeration. With one fixed old label map $`H_l`$, add the named tables of the old list for

```math
                    R+\lambda D_i+E_j c .                              \qquad (4)
```

Always start with $R$ and add one name at a time using (2). The true sum fibers lie in the fibers for partial sums of the right sides. When $`H_l`$ is injective on the old kernel, any complete row of the resulting table is a real vector of the required old fiber. Require completeness, presence and all old auxiliary signs zero. Write $`\lambda`$ at $i$, formerly zero, and overwrite the auxiliary word by $c$. Test the new equation in row $w$ of the destination fiber. Every surviving vector for this good old map is genuine. The first $w-1$ equations follow from (4). Compute both signs of a fixed linear form of a vector by the positive two-sign rule for parity, as in the middle operation in (2). Gate every emitted bit by complete presence and the tests, even on constant equations.

## Changing labels without a quadratic scan

For fixed choices in (4), move the survivors to a table for **each** new $`H_m`$. Their old $`H_l`$ label changes by a known translation since only $`\lambda,c`$ were inserted. Reindex accordingly. Write $`J_h`$ for the map using the first $h$ components of $`H_m`$ and the remaining components of $`H_l`$, $`0\le h\le q`$. For each temporary map $`G_s`$ do the following.

* Append the $v$ temporary bits $`G_s(x,z)`$ to the translated label, by testing all $`2^v`$ possible values per source. Compute the bits from the **new** vector. Clear every routed flag unless the source passed all tests and the computed bits agree.
* Move from $`(J_h,G_s)`$ to $`(J_{h+1},G_s)`$ by changing just the next label bit. Evaluate that linear form on the row, send each flag with complete presence to the indicated branch, and OR at each receiving cell. This costs $`O(N2^{q+v})`$ per step. Empty cells send nothing.
* After the last bit, drop the temporary bits by OR. Take strict majority over $s$ at each output bit.

Suppose $`H_l`$ was good at the old state. Call a temporary map good here if every $`(J_h,G_s)`$ is injective on the **destination kernel**. Then through all internal moves, vectors in any one cell are identical, since they are genuine solutions of one fixed destination equation. A good temporary route thus computes exactly the table of the survivors. The final OR may mix vectors, precisely as allowed in a table. A strict majority of good temporary maps recovers this table entrywise. Final label maps may be bad and need no certification. Dropping the temporary bits before the last move could combine incompatible coordinate values.

OR the choices of $`\lambda,c`$ for this old list and old label map. At each bit take strict majority over old maps $l$, then OR over old lists $k$. A strict majority of good old maps separately for each $k$ suffices for the upper bound, even when the contributing good sets vary. A good old map only contributes true destination flags. For a dead source no row can be emitted. This proves the upper invariant under the good events below.

For equality at the exact anchor, a disabled $i$ uses the skip branch. For enabled $i$ fix any true destination vector and its actual $`\lambda,c`$. Choose **one** old list making the old equation map onto all $w-1$ bits. Erasing the new position and zeroing the auxiliaries gives an old vector solving (4). This vector is a sum of solutions to the individual terms. Choose arbitrary preimages after the first term and add them to the desired old vector to get the first preimage. This works for repeated names as well. The old tables are exact by induction. Consequently (2) retains all flags of the desired sum, and every good old map gives the full desired vector after the checks. The temporary and old map votes send all its flags to every destination table. This proves equality.

For each requested original right side use $i=n,w=b$, its projected name and the first auxiliary list. At each label map require some complete row with zero auxiliaries satisfying **all original equations** for that right side. Use the same two-sign circuits. Take strict majority over label maps and OR the anchors. On a negative every good map at every live anchor gives only genuine rows, all failing the test. On a positive the exact anchor retains a true vector, and every good map sees it. Projected names that coincide cause no problem. The final checks are separate.

## One success event for the whole list

Fix a mask satisfying independence and the weight promise. Only pairs satisfying the live count bounds need to be considered. In the following estimates a uniform rectangle with smaller side $l$ loses more than $r$ in rank with probability at most $`4\cdot2^{-r^2}`$ by the [subspace count](strips.md#one-matrix-both-signs). The estimate is zero if $`r\gt l`$.

1. Every enabled prefix is independent. Its matrix after the first $w$ random rows is uniform with at least $w$ columns. Except for the rectangle error per pair, rank is at least $w-r$. Condition on this. The kernel for any auxiliary list has dimension at most $g-1+d+r=q-7$. At each pair the chance that **none** of the $p$ lists gives surjectivity is at most $`2^{-6p}`$, by testing nonzero functionals of the at most $r$ missing dimensions against the $d$ columns of each list.
2. Given the projection and lists, at each pair and list a label map fails injectivity on the kernel with probability at most $`2^{-6}`$. Majority failure is at most $`2^p(2^{-6})^{p/2}=2^{-2p}`$. For each fixed old map index, new map index and $h$, the mixed map $`J_h`$ is itself uniform, also when the two indices coincide. On each destination kernel its nullity is at most $r$ except for another rectangle error. This last estimate uses the marginal law of $`J_h`$ **before conditioning on label success**.
3. Condition on all label maps satisfying the mixed bounds. For fixed pair, destination list and two label indices, a temporary map misses injectivity at some step with probability at most $`(q+1)2^{r-v}\le2^{-6}`$. The temporary majority fails with probability at most $`2^{-2p}`$. There is no independence assumption between stages, lists, names or states.

There are at most $`(n+P+2)^8`$ events eventually, counting all indices and stages above. Union gives total error below $`P^{-4}`$. The bounds never use the specific right sides. This is important for subcalls carrying a common set of varying suffixes.

## Physical gates

There are $`O(gn^2)`$ states with anchors, $O(n)$ names and polynomially many choices in $u$ for the list and map indices. Each choice of $`\lambda,c`$ uses at most $d+1$ sums, checks and routes costing $`O(u^{O(1)}N2^{q+v})`$ per name and state. Initialization, binary ORs and all internal strict majorities by prefix threshold tables fit this bound with polynomial factors in $u$. For $O(n)$ final right sides the separate original-equation checks cost $`O(u^{O(1)}n^3 2^q)`$ in total. Thus the total is bounded by

```math
                n^4 u^{O(1)}2^{d+q+v}=P^4\,2^{g+O(\sqrt\ell)} .
```

Every iteration refers only to earlier states, ordinary wires or fixed constants. In particular the simultaneous success event supplies no operation to the circuit.

## Controls

[Marginal.lean](Marginal.lean) proves the upper bound for arbitrary subfamilies in two translates of one subspace, exact reconstruction on the two translates, and the coordinate consequence of injectivity at a merge. In Lean 4.19 the first two use `propext`, `Classical.choice` and `Quot.sound`. The merge uses no axioms. The forms in (2) are all linear functionals in the standard binary basis. Empty sets are handled in the hand proof.

[labels.py](labels.py) checks (2) with both staged transforms on all pairs of subsets through three bits. At three bits it returns the exact affine hull on all 65,536 pairs including 2,704 affine pairs with the empty case admitted. On 16,928 pairs the true sum is smaller. It also tests 17,088 temporary routes satisfying injectivity, including 6,720 final collisions. Without the temporary bits, 48 of the tested source and target choices give erroneous final flags. These tests cover the label operations, not the full probabilistic or resource proof.
