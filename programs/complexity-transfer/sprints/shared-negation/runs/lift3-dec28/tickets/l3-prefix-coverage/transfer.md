# From a mask supplier to one physical decision

Apply [the assigned reduction, equations (1) and (2)](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement) with $`n=P=16v`$, $`M=16P`$, $`m=M+2g`$, $`h=g`$, $`16\le g\le\ell=\log_2 P`$, $`L=\log_2\ell`$ and $`D=1+\lfloor P/g\rfloor`$. The [candidate supplier](width.md) has actual size $`s\le M^4 2^{g+O(\sqrt\ell)}`$ including its own final majority. The first price below uses exactly this deterministic interface. I give the details since a guarantee confined to one sign, or only to the coherent and covering generators, could miss the task.

## Port and selector

Keep the [ordered split comparison](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md#one-fixed-comparison) with labels, link trees, matching, requests, constants and singleton charge on the first core vertex all fixed before circuit choices. The [port matrix](https://github.com/amcnamara/research-complexity/blob/f710864360bdd4f45e268026587e9a4e263757d2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-interfaces/columns.md#the-forced-vector) has a column for each permitted star $z$ at vertex $i$ of the form
```math
            c_i e_*+\sum_{e\ni i}e_{e,z_e}.
```
Let $A$ be the fixed matrix with all ports and $R$ its rank. The columns selected by a coherent global address assignment sum to $`e_*`$ since each edge appears twice and the charge has odd sum. Every superset retains that witness. A common covering table gives a functional taking one on $`e_*`$ and the table values on address coordinates, hence zero on every column in the table word and in every subset. The two **full** closures therefore require opposite span answers.

Append an identity block $`I_n`$ by direct sum to form $`A_*`$ and extend the target by zeros. Given raw weight $x$ enable the initial $`n-g\lfloor x/g\rfloor`$ identity columns. The new mask $S$ has size $`y=n+(x\bmod g)`$, with complementary size in $`[n-g+1,n]`$. No identity coefficient can contribute to the target. Compute the raw unary weight thresholds by a triangular positive recurrence for $`O(n^2)`$ gates. Use a balanced binary search over the $D$ possible quotients padded to a power of two. At each level OR the node comparisons gated by their active node bits. Invert that single bit once and route both signs to the children using the node bits. Exactly one node is active per level. Comparisons are positive weight thresholds at multiples of $g$, including a constant outside range. The leaves give the initial segment by prefix ORs. The whole search and routing uses $`O(D+n)`$ gates and exactly $`\lceil\log_2 D\rceil`$ NOTs. No other input complements occur.

## Which tests are required

Write $`r=\mathrm{rank}((A_*)_S)`$. The homogeneous space supported in $S$ has dimension $`d=y-r`$. The row space supported in the complement has dimension $`d'=R+n-r`$ by projecting the row space to $S$. In particular **the rank of the identity block contributes $n$** to this last expression. All ranks are analytical.

Use guesses $`q=0,g,2g,\ldots`$ through $n$. For the complementary guard use fixed equations with kernel the row space of $`A_*`$, on the complement mask. Append independent fair rows with target $`e_1`$ there and zero in the fixed part. Use prefix lengths $`j=R+2g,R+3g,\ldots`$ through $`2n`$. At each index take a separate majority of converted tests as priced below, and take the OR of these majority bits from $`T_q=R+q+2g`$ onward. The guard on $S$ is the dual of this circuit, evaluating one minus that OR on the complement. Swap gates and constants, including padding constants. Empty suffixes give a passing guard. Reuse all suffix ORs. There is no negation of a raw variable in this dualization.

* When $`d'\le T_q-g`$ each required index has probability at most $`2^{-g}`$ of failing injectivity and at most $`2^{-g}`$ of hitting the nonzero target. These are union bounds over the vectors. Thus the guard must pass when the relevant negative calls of nullity zero are faithfully delivered.
* When $`d'\ge T_q+g`$, the last grid point at most $`d'-g`$ exists, is at least $`T_q`$, and has $`g\le d'-j\lt2g`$. At this one index surjectivity fails with probability at most $`2^{-g}`$ by union over nonzero functionals. Otherwise there is a hit and the nullity is below $`2g`$. A correct majority there forces the guard to fail.

For each $q$ append $`l=\max(0,q-g)`$ independent fair rows with target zero to the original padded target test on $S$. Its majority is ANDed with the guard and the results are ORed over $q$.

* On a positive take $`q=g\lfloor\max(0,n-r)/g\rfloor`$. Then $`d'\le T_q-g`$ and $`q\le d\lt q+2g`$, also when $`r\gt n`$. For $`l\gt0`$ the appended rows are onto on the homogeneous space except with probability $`2^{-g}`$ since $`d\ge l+g`$. Adjust any witness to clear them. The new nullity is below $`3g`$, also when $`l=0`$.
* On a negative, every guess with $`d'\ge T_q+g`$ is already blocked. For every remaining guess $`d\lt q+4g`$ and $`d-l\lt5g`$. The expected number of homogeneous solutions after the append is $`1+(2^d-1)2^{-l}`$. Nullity above $`6g`$ costs at most $`2^{1-g}`$ by Markov. An infeasible system remains infeasible.

Thus even a guess inside the indeterminate guard band is covered on a negative. The estimates are marginal for each required bit before taking the positive combination. No event has been conditioned on the gate's output.

## Use just (1)

Each required converted test has $`2n`$ columns, nonzero target, enabled weight in $`[a,a+g)`$ with $`a=n`$ or $`n-g+1`$, and nullity in $`[0,6g]`$ except for the errors above. Add $g$ enabled zero columns and $`K=M-a-g`$ enabled units in fresh coordinates. Give each old column, the new zeros and the mark independent uniform tops on the units. Contracting those units shows that the answer is unchanged, rank rises by $K$, nullity rises by $g$ and enabled weight now lies in $`[M,M+g)`$. Project uniformly to $m$ rows and append $`F=2M-2n-g-K`$ uniformly random ordinary columns disabled by constants. For a fixed input the enabled span plus mark has dimension at most $`M+g`$, so the projection preserves it except with probability at most $`2^{-g}`$.

Check global legality **before** fixing the circuit, independently of the mask. Failure of injectivity on the units costs at most $`2^{K-m}`$. Condition on the projection and its injectivity there. In a basis beginning with the unit images, all nonunit tops are independent uniform, including that of the mark. Use the [same support and rectangle estimates](extreme.md#a-saturated-member). The short column dependence error is bounded by $`2^{M/4-K}`$, the short row error including zero weight by $`2^{m-K-F+M/4}`$, and the rank error on all column subsets by $`4\cdot 2^{2M+1-\lceil3\sqrt M\rceil^2}`$. These are exponentially small since $`m-K-F=-M+2n+3g`$. The rank floor $`\min(K,|J|)-\lceil3\sqrt M\rceil`$ suffices as $`m-K=a+3g\le n+3g`$. Discard a globally invalid draw by giving a constant answer. No validity flag or rank test enters the circuit. The conversion error for a required bit is at most $`3\cdot2^{-g}`$ including global failure. All other bits may behave arbitrarily.

The total marginal error per required test is at most $`8\cdot2^{-g}`$. Use the least odd $N$ at least $`16n/g`$ independent converted trials for each majority. Even the larger bound $`9\cdot2^{-g}`$ gives
```math
       2^N(9\cdot2^{-g})^{N/2}\le 2^{-Ng/4}\le2^{-4n}
```
for $`g\ge16`$. Summing over the $`2^n`$ words and $`O(D)`$ indices fixes one set of circuits correct on all required bits simultaneously. The final answer decides the port span, hence every promised word, including all residual disagreements.

## Price and comparison

All gates have binary fan-in except unary NOT. Count each physical gate once, with wires, inputs, constants, depth and fan-out free. There are $`O(D)`$ indices including both types, $`N=O(D)`$ trials per index, $`O(D^2)`$ gates per triangular majority, and linear work in $D$ for suffixes and the final combination. Thus **using separate deterministic suppliers** as in (1) the full price is
```math
   O(D^2(s+1)+D^3+P^2)
          \le P^6\,2^{g+O(\sqrt\ell)}/g^2+O(P^3)=o(P^8).
```
This uses $`s\le (16P)^4 2^{g+O(\sqrt{\ell})}=o(P^6g^2)`$. At the largest width the leading physical bound is at most $`P^{7+o(1)}`$, with slack even for the literal cap.

A second price applies [the joint amplification idea](https://github.com/amcnamara/research-complexity/blob/adc74c64a55af2b82e0eced3c945867b1d66b938/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joined-weights/packing.md#one-amplification-after-composition). In each converted draw, after fixing the matrix, take $`2g+1`$ independent **whole** trials of [the inner decision](width.md#trim-by-rank-at-the-anchor), whose per-mask error is eventually below $`1/16`$. Their positive majority costs $`M^3 2^{g+O(\sqrt\ell)}`$ and adds at most $`2^{-2g-1}`$ to the marginal error. This fits the $`9\cdot2^{-g}`$ bound above. Use independent draws within each indexed outer vote and the same last union. Dualization acts on the entire complementary circuit. This gives one deterministic circuit of size at most
```math
            P^5\,2^{g+O(\sqrt\ell)}/g^2+O(P^3).
```
This second circuit uses the internal error guarantee. Its short inner majority alone is not offered as an exact standalone supplier.

In both cases the number of NOTs is $`\lceil\log_2 D\rceil=\ell-\log_2 g+O(1)`$. At every sufficiently large order, $`g=\lfloor\ell\rfloor`$ gives $`\ell-L+O(1)`$, $`g=\Theta(\sqrt\ell)`$ gives $`\ell-L/2+O(1)`$, and any slower divergence still saves $`\log_2 g-O(1)`$, for instance $`\log_2 L-O(1)`$ at $`g=\lceil L\rceil`$. For any other fixed exponent $`a\gt5`$ the joint price allows $`g=\lfloor c\ell\rfloor`$ with fixed $`0\lt c\le1`$ and $`c\lt a-5`$, giving the endpoint there. The separate price suffices with $`a\gt6`$ and $`c\lt a-6`$. No degree depends on the requested saving once that constant is fixed. There is no subsequence or extra restriction in these upper statements.

Retain the [same lower premises](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) of induced packing, Index lifting at alphabet $`2^{32784}`$ and connected rational Tseitin degree. They give $`K_a(P)\ge\ell-L-O_a(1)`$. Combined with the candidate this gives $`K_a(P)=\ell-L+O_a(1)`$ for fixed $`a\gt5`$, in particular eight. Even without invoking those lower premises, a universal lower midpoint or constant gap at eight would contradict this circuit. A lower attack requiring recovery of the earlier component observations would have to survive this implementation of a single output. No stronger lower bound on arbitrary shared producers is proved here.
