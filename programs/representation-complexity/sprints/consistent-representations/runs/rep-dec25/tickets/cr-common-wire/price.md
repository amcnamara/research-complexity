# Sharp cost when a product fails the local test

Use the [shared-NOT model and proof tables](transfer.md). Keep the convention that a gate using rows has row children. At a column AND with two column children, call a required prime parent column missing if test (8) fails. Count missing columns over the physical gates, once per gate and column, even when many consumers read the result. Denote their number by $t$. This count concerns one choice of table types and one proof language.

**Result.** Put $`N_w=\binom{w}{\lfloor w/2\rfloor}`$. Keep all the hypotheses of the exact table conversion except (8), including coverage and soundness for the chosen proof language. Let $b$ count the binary gates in the positive proof DAG. Let $a$ count the binary gates required to keep the first $`h-1`$ NOTs with their actual inputs and compute the zero cofactor $A$ on those wires. The last guard can be discarded if these tasks do not use it. Then

```math
B_{h-1}(f)\le \min(B,a+1)+b(w^2+w^3)+O(tN_w). \qquad (14)
```

The $`tN_w`$ order is necessary in the estimate using $a$ and $b$. For every sufficiently large even $w$ and $`1\le t\le w`$, there are increasing total functions with one shared NOT, $`a,b=O(w^2)`$, all tables using columns of width at most $w$, and only **one** offending product with $t$ missing columns, with

```math
B_0(f)=\Theta(tN_w). \qquad (15)
```

This minimum permits arbitrary DAGs. Even the entire list of local matrices up to **independent** relabeling at each gate, the set of missing columns and the number of pairs missed in each can coincide with those for polynomial-size positive answers. In (15) the supplied source pays $`B=\Theta(tN_w)`$, including its guard. This demonstrates the possible cost of replacing the omitted guard information. It gives no superlinear separation between neighboring NOT budgets.

## Converting the information at one child

For a proof $p$ write $`I(p)`$ for the set of prime columns containing it. Because these columns generate every column by unions, row inclusion is exactly inclusion of the sets $`I(p)`$. A union equality between rows is also equivalent to the corresponding equality of these sets.

**Counting.** There are $`O(N_w)`$ prime rows whenever there are at most $w$ prime columns. For each prime row, some context hits that row but no strictly smaller row. A generating column contained in this context's column and hitting the row gives a coordinate of $`I(p)`$ absent in every strictly smaller pattern. In particular the prime patterns are nonempty and none is a union of others.

Here is a short bound for this stronger union-free condition. Pad to $w$ positions. For $`w\ge4`$ let $`s=\lfloor w/4\rfloor`$. Expose a uniform permutation. For a pattern $U$ of size $`j\ge s`$ ask that its members form the first $j$ elements and that its distinguished coordinate occur among the first $s$. This has probability $`s/(j\binom wj)`$. At most one pattern can succeed, since the distinguished coordinate of a larger successful pattern would lie in the smaller one. Hence there are at most $`(w/s)N_w`$ such patterns. The remaining binomial sum is at most $`2N_w`$ by the ratio of consecutive terms below $s$. The small cases are immediate.

This counting order also follows from the classical result for the weaker prohibition on the union of two others, credited to [Kleitman in Balogh and Wagner, introduction](https://arxiv.org/pdf/1601.03659#page=1). [Loo, Theorem 3.1](https://arxiv.org/pdf/1511.00170#page=3) treats the arbitrary-subfamily convention. The circuit application uses the distinguished coordinate only to control the number of states.

**Changing representation.** At a left child with active column bits $`X_i`$, mark each prime row representative $p$ by

```math
a_p=\bigwedge_{i\in I(p)} X_i. \qquad (16)
```

The union of marked rows equals the union of enabled rows. For one direction decompose each enabled row into contained primes. Every such prime is marked. Conversely suppose a marked row accepts a context. Within that column some prime column hits this representative. Its bit is on, so some enabled proof accepts the context. Distinct bits may have different witnesses. This makes (16) valid even if both children of a later AND read the very same table. [Lean checks](Contexts.lean) the change of representation and the distinguished probe.

For a missing parent column use (9) with these marks. For the right child, each query is an OR of a specified subset of its prime column bits. Computing (16) and the right replies separately by long folds would lose a factor $w$. Split each child's bits into two halves and compute **all** subset meets within each left half and all subset joins within each right half. One binary operation per nonsingleton subset suffices by deleting its last element. Then one binary operation suffices for any requested subset across halves. Each missing column uses at most

```math
4\cdot 2^{\lceil w/2\rceil}+4r_{\rm left}=O(N_w)
```

gates including the pair products and their final OR. Here $`N_w\ge2^w/(w+1)`$. The left marks and half tables can also be shared across the missing columns. Retain the ordinary gate budget for all passing tests. Finish by common substitution or $`A\lor J`$, proving (14). The repairs require no extra NOTs.

## A total family with identical local matrices

Fix even $`w\ge6`$, put $`k=w/2`$, and let $`\mathcal X`$ be the $k$-subsets of $`[w]`$, of number $`N=N_w`$. Choose $t$ permutations $`\pi_\ell`$ of $`\mathcal X`$, $`0\le\ell\lt t`$. The $`4w+t`$ independent inputs are two sets $`X,Y\subseteq[w]`$, two lists of probe bits $`p_i,q_i`$, and $t$ selection bits $`z_\ell`$. Use $u$ for the single complemented signal so the selection bits are unambiguous.

Construct $`L=[|X|\ge k]`$ and $`R=[|Y|\ge k]`$ with the ordinary prefix threshold recurrence, skipping impossible terms. Each proof at a prefix of length $i$ and threshold $j$ picks exactly $j$ coordinates, uniquely. The recurrence is the OR of omitting coordinate $i$ and taking it together with a proof for $`j-1`$ on the shorter prefix. Use constant one for threshold zero and fold constants. Build **one** $`V=LR`$ and

```math
D_0=\bigvee_\ell (Vz_\ell),\qquad
D_1=\bigvee_i (Lp_i),\qquad
D_2=\bigvee_i (Rq_i),\qquad
D=D_0\lor D_1\lor D_2. \qquad (17)
```

Keep the products before the ORs. These physical uses of $`L,R`$ matter. Write $`X_S=\bigwedge_{i\in S}x_i`$ and similarly $`Y_T`$. Use the positive guard

```math
\begin{aligned}
G={}&\bigvee_{\ell=0}^{t-1}\ \bigvee_{T\in\mathcal X}
   (z_\ell X_{\pi_\ell(T)}Y_T)\\[0pt]
&{}\lor\bigvee_i(p_i[|X\setminus\{i\}|\ge k])
 \lor\bigvee_i(q_i[|Y\setminus\{i\}|\ge k]).
\end{aligned} \qquad (18)
```

Let $`E_j`$ test total input weight strictly greater than the size of a proof for $`D_j`$, respectively $`2k+1,k+1,k+1`$. Use

```math
u=\neg G,\qquad
f_\pi=H(u)=\bigvee_{j=0}^2 D_j(u\lor E_j). \qquad (19)
```

This is one deterministic output with three consumers. The zero cofactor $`A=\bigvee_j D_jE_j`$ and the one cofactor $D$ have binary cost $`O(w^2)`$, using the same threshold construction for the $`E_j`$. To implement (18), compute all conjunctions on each half of $X$ and $Y$ once. Combine these by one AND per requested set per side. There are $tN$ three-way terms, each using at most two more binary ANDs, then a binary OR tree. The probe terms cost at most $`O(w^3)`$ by direct threshold circuits. This prescribed source has $`B=\Theta(tN)`$ including all guard terms, with identical gate counts across permutations. No guard gate is charged to the cofactors in (14).

The supports of complete proofs of (17) form an antichain, each with a unique proof. Different kinds have different selection or probe bits. The strict extensions of these supports are precisely the positives of $A$. On a support of $`D_0`$ the answer is $`[S\ne\pi_\ell(T)]`$ for the two chosen sets $`S,T`$ and chosen index $`\ell`$. On a support of $`D_1`$ the answer is $`[i\in S]`$, and dually for $`D_2`$. This proves monotonicity on the **entire** cube, including multiple active selection bits. Every accepted support is pivotal. Every rejected support forbids its own proof. Any sound language sufficient for the substitution on (17) must therefore use exactly these bits.

## Where the table test fails

At $L$ the prime columns are precisely the $w$ membership tests $`[i\in S]`$. They occur because of the $`p_i`$ uses. A column through $V$ accepts every set except one, so is the union of the tests indexed outside the excluded set. The membership tests are distinct and incomparable, and no other nonempty column is properly contained in one of them. At $R$ the same argument uses $`\pi_\ell^{-1}`$. Both gates have $N$ prime rows.

Inside a threshold gate selecting a $j$-set in a prefix of length $i$, exterior choices are fixed by the context. A main query accepts all choices or excludes just one. A probe is constant or asks for membership. All prefix membership queries are available whenever the gate is used and $`0\lt j\lt i`$, by filling the exterior and taking the corresponding probe. Thus there are at most $i$ prime columns. A take-product has a fixed last element and the corresponding shorter-prefix description. Its single literal child has one proof, so each required relation is a column of the other child times that singleton. Such a relation satisfies (8). This argument also covers the products with probe and selection leaves. Above them only ORs remain. Unused gates can be discarded.

At $V$ the columns are the $t$ off-permutation relations. Distinct ones are incomparable since they have the same size. A prime child product for coordinates $`i,j`$ consists of all $`(S,T)`$ with $`i\in S,j\in T`$. If the permutations fix every set containing coordinate one, **none** of these products is usable. There is a $k$-set containing $`1,i,j`$, and its diagonal pair is rejected. Each column misses all $`N(N-1)`$ accepted pairs. For comparison, a single permutation $`T\mapsto [w]\setminus T`$ passes since the accepted pairs intersect. Its $w$ diagonal membership products suffice.

## Matching the missing charge

For $`1\le t\le w`$ let $`d=\lfloor N/(2t)\rfloor`$. Among the sets avoiding coordinate one use the first $td$ in lexicographic order. Partition them into $t$ successive groups of size $d$. For each $`\ell`$, independently biject group $i$ onto group $`i+\ell`$ modulo $t$. Fix all remaining sets pointwise. Assume $w$ sufficiently large that $`d\ge1`$. Here and below the source may be selected nonuniformly.

**Matching all local data.** The matrices of any two such choices $`\pi,\rho`$ are identical up to separate row and column permutations at each physical gate, including multiplicities.

* Inside $L$, keep every proof and every probe context fixed. For a main context with index $`\ell`$ replace the outside word $T$ by $`\rho_\ell^{-1}(\pi_\ell(T))`$. This bijection preserves the accepted bit regardless of the hole filling. Inside $R$ replace $S$ by $`\rho_\ell(\pi_\ell^{-1}(S))`$.
* At $V$, keep the column labels fixed. Each moving $T$ gives one row with a zero only at $`\ell`$ for each $`\ell`$, with the other rows all ones. Each fixed-tail $T$ gives one all-zero row and the others all ones. The multiplicities match, so permute the rows. In this count “moving” denotes membership in the selected $td$ sets, whether or not a particular map fixes that element.
* For a selection leaf there is a single proof and exactly $N$ rejecting contexts. Above the selection products the main branch only has ORs, so permute the rows within each selection label to preserve its one column. Probe cases are unchanged. This covers the root as well.

In general the row permutation at $V$ does not arise from the two child relabelings. This is exactly where the local information ceases to determine the cost of combining proofs.

**The cheap choice.** Preserve the offset within each group under every cyclic shift. The relation on the two $k$-sets and selection index has a polynomial ordinary circuit. Check coordinate one and for sets avoiding it compute both lexicographic ranks in that class using prefix counts and hardwired binomial coefficients for the number of completions skipped at each choice. These counts have $`O(w)`$ bits. Test the group intervals by comparisons and the shifts by addition or subtraction of their fixed offsets. Include the fixed tail separately.

To see why this prices the whole Boolean task, let $`C_\pi`$ be the minimum ordinary gate count for $`[S\ne\pi_\ell(T)]`$ on the two layers and a one-hot selection, with arbitrary answers elsewhere. Count each unary NOT as one gate here. Then

```math
C_\pi\le B_0(f_\pi)\le 2C_\pi+O(w^2). \qquad (20)
```

Pin both probe lists to zero and restrict to the indicated words for the first inequality. For the other, on the layer the negation of $`x_i`$ is the threshold at $k$ on all other coordinates. Compute all these tests in $`O(w^2)`$ gates by shared prefix and suffix threshold tables. For each omitted coordinate OR the $`k+1`$ splits of $k$ across the two sides. Do the same for $Y$. On a one-hot selection the complement of each bit is an OR of the rest. Propagate both polarities through an optimal circuit, swapping on NOT and using De Morgan at binary gates. Conjoin its answer with $`D_0`$. Use $`L\land\bigvee_i(p_i x_i)`$ and $`R\land\bigvee_i(q_i y_i)`$ for the two probe branches and OR everything with $A$. Outside the supports a positive producer either vanishes or is covered by $A$. Thus the final circuit is correct without promises. The same restriction gives $`C_\pi\le B_h(f_\pi)+h`$ whenever that budget is feasible.

**The expensive choice.** There are $`(d!)^{t^2}`$ different tuples and as many different total answers by their values on main supports. Since $`t\le w`$ and $`N\ge2^w/(w+1)`$, we have $`d=\Theta(N/t)`$ and $`\log_2 d=\Theta(w)`$ uniformly for large $w$. The log count is $`\Omega(tNw)`$, just by using the largest half of the factors of $`d!`$. On $`4w+t`$ inputs the log count of positive DAGs with at most $s$ binary gates is $`O((s+1)\log_2(s+w+2))`$. List a topological order, a type and two earlier indices per gate, and one output index. Taking $`s=\lfloor c tN\rfloor`$ with a sufficiently small absolute $`c\gt0`$ misses some tuple. Choose the first missed one in a fixed enumeration for each pair of parameters. This defines an exact growing family, without an efficient uniformity claim. The upper bound of (14) applied with $`a,b=O(w^2)`$ proves (15).

In particular even a joint positive repair of all $t$ missing queries at the single product can cost $`\Omega(tN)`$ gates. A cheaper repair in this family, plus the polynomial work elsewhere, would contradict the unrestricted minimum. The identical local matrices can also occur with polynomial positive answers via (20). This is a worst-case price with the guard paid in the source, separate from the question of a polynomial in **total** source size.
