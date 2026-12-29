# An entire smaller problem behind every missed renewal

The [interior test](admissions.md) allows a stronger suffix. This extension uses the idea of embedding a prescribed smaller problem from [the parallel outer-family result](https://github.com/amcnamara/research-complexity/blob/c3052d710fe46371bd665f554adde865e85bacf7/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-outer-family/obstruction.md#statement-and-quantifiers). That result treats early surjectivity at the **end** of arbitrary scans. Here there are linearly many possible **interior** cuts in prescribed phases. Even a menu combining different cuts, ranks and orders within those phases needs the capacity in (4). There is no requirement to use a particular prefix number for the common vote.

## Fixing the smaller problem first

Write $`P=16v`$ and set

```math
 P'=16\lfloor v/64\rfloor,\qquad M'=16P',\qquad g'=g-7 .
```

Eventually $`P/128\le P'\le P/64`$, hence $`16\le g'\le\log_2 P'`$ throughout the growing regime. Fix **any** instance $`[B'\mid t']`$ satisfying (1) and its global conditions at this smaller size. We will vary only its mask. Use the same $`K=15P`$ top units, $`a=\lfloor P/256\rfloor`$ dimensional space $U$ and $`16a`$ possible columns in it. Take seven zero bottoms, followed by

```math
 b=P-(a-1)-7-M'
```

independent spares. In place of the two closing columns, use the entire $`2M'`$ columns with bottoms from $`B'`$ on a disjoint summand and mark bottom $`t'`$. The required bottom dimension is

```math
              a+b+M'+2g'=P+1-7+2g'\le P+2g.
```

The number of remaining disabled full fillers is $`M-15a-1-M'\ge14P`$. Thus the same uniform-top argument applies to this arbitrary prescribed suffix. Fix one admissible large array now. This is a mask restriction, with no assertion that embedded columns in a contracted minor inherit the larger distance bounds.

Enable the units, a hyperplane basis, all seven zero bottoms and all spares. This part has count $`M-M'`$ and nullity seven. The only other enabled columns are specified by the smaller mask. On its entire promise, the resulting large weight lies in $`[M,M+g')`$ and the large nullity lies in $`[7+g',7+7g']\subseteq[g,7g]`$. Every smaller answer is preserved because the units remove all top entries and the other directions are on disjoint summands. All variable inputs of the smaller problem are unchanged positive input bits.

## Adaptive renewal in a band of positions

Allow separate orders across trials subject to the following. Put all units, hyperplane choices and seven zero bottoms before the spare phase, the whole smaller problem later, and leave fillers at the end. Permutations within each phase, including **different spare orders**, are allowed. In any central band of the spare phase, enumerate the full pool of candidate systems that can provide the required reattachment, even if the choice can inspect the whole suffix for free.

For each candidate $j$ after $`i_j`$ spares the fixed ambient space is now $`V_j`$ with its own set of spares and with dimension $`r_j+1`$, $`r_j=K+a-1+i_j`$. Its projection to the common $U$ is onto. The actual span at that cut is the inverse image of $`\ker x`$. The [simultaneous normal lemma](Attach.lean) applies with a different domain and quotient for each candidate. Discard the always failing options. If

```math
           \sum_j (r_j+1-q_j+e_j)\lt a,                              \qquad (6)
```

one $x$ defeats all remaining options, including choices at different positions in the band. Here $`q_j`$ counts equations and $`e_j`$ counts the joint dimension of projected auxiliary lists, as in (4). Include every possible count and rank if the equations or auxiliary spaces vary. The selected hyperplane basis fixes **one** mask prefix in the original coordinates. No mask of the smaller problem admits a successful option. Arbitrary selection among those options, even after seeing every permission, cannot suffice. This does not exclude deciding the embedded suffix another way.

For example require on every input that some successful scan crosses the central spare interval with at most $`cS`$ consecutive steps without an honest all-name renewal, for a constant $c$ and $`S=o(n)`$. Partition its interior into disjoint bands of $`\lceil cS\rceil+2`$ steps. In each band the union over all trials must violate (6). Failure in one band would defeat every scan on the whole embedded family. With $`e_j=n^{o(1)}`$ and the live rank bound, this still needs $`n^{1-o(1)}`$ options per band. If an option changes its position adaptively while keeping exactly the same restricted kernel projection into $U$, it contributes that space only once. For the [physical count](admissions.md#consequence-for-a-specified-implementation) assume that a private $`\Omega(n S^2)`$ charge covers at most $`n^{o(1)}`$ options across the bands. This gives the same $`n^{3-o(1)}S`$ lower price allowing movable renewal times. A single circuit computing many input-dependent translations at once is outside this private-cost premise. The suffix extension changes neither that qualification nor the unrestricted comparison.
