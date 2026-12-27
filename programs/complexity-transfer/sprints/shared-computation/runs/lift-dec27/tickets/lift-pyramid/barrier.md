# A polynomial ceiling for every decoded rank test on the bare pyramid

**Candidate.** At $`m=2,3`$ the obstruction in [the earlier path calculation](https://github.com/amcnamara/research-complexity/blob/988086fc9d6a487dba20df829b85a6fce635d4ea/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/paths.md) is uniform over **all** test polynomials in the decoded variables. It persists for arbitrary matrix coefficients, including blocks of size growing without bound. The same statement at $`m=4`$ is false already for a scalar polynomial, using the site estimate there.

## Model and conclusion

The side-$`n`$ pyramid has $`B=n(n+1)/2`$ sites $V$. A site $`(i,t)`$, $`0\le i\le t\lt n-1`$, has children $`(i,t+1),(i+1,t+1)`$. The root must be false, leaves true and two true children imply a true parent. Put $`w=1-z`$ for the false bits. Each site has an independent address in $`[m]`$ on Alice's side and a full arbitrary $m$-bit table on Bob's side. Decoding selects $`z_v`$ at the address. Complementing tables lets us use $w$ instead. An answer is **any** violated input clause, without addresses. Over any field an exact partition consists of rank-one terms summing pointwise to one, each with a fixed valid answer on its nonzero rectangle. All terms and the test are finite. There is no size, coefficient or field-characteristic hypothesis on the test.

For any function $`Q:\{0,1\}^V\to K^{r\times s}`$ make the block matrix $`M_Q`$ with block $`Q(w)`$ at the address and table pair. Equivalently use an arbitrary multilinear polynomial with those coefficients. Let $`H(Q)`$ be the largest rank after restricting the input pairs to a valid labelled rectangle and keeping all auxiliary block indices. For $`m=2,3`$,

```math
\mathrm{rank}_K M_Q\le n^{O(1)} H(Q) \qquad(n\ge2). \qquad (1)
```

The usual rank test multiplies each block by each corresponding scalar partition entry. Its factors scale rows and columns, so summing gives $`\mathrm{rank}_K M_Q\le\chi_K H(Q)`$. Inequality (1) caps the **lower bound** obtained this way. It supplies no upper bound on $`\chi_K`$. An arbitrary matrix depending on unselected table bits or on the addresses beyond their decoded values lies outside (1).

## Exact block rank

Index the coefficient by the positions *omitted*. Write

```math
Q(w)=\sum_{T\subseteq V}(-1)^{|T|} C_T\prod_{v\notin T}w_v,\qquad U_Q(A)=\sum_{T\subseteq A}\mathrm{im}\, C_T,\qquad f_Q(A)=\dim U_Q(A).
```

Here $`\mathrm{im}`$ denotes the column space. Mark each site independently with probability $`1/m`$ to obtain $A$. Then

```math
\mathrm{rank}_K M_Q =\sum_{A\subseteq V}(m-1)^{B-|A|} f_Q(A)=m^B\mathbb E f_Q(A). \qquad (2)
```

Indeed, the columns lie in the sum over $T$ of functions of Alice's addresses on $`V\setminus T`$ with values in $`\mathrm{im}\, C_T`$. Conversely set the false tables in $T$ identically zero. Elsewhere use alternating differences between a one-hot table and zero. A term meeting $T$ in its monomial dies, and every monomial omitting any differenced site cancels. For each block column this isolates its coefficient times an arbitrary point indicator on $`V\setminus T`$, up to sign. The argument also covers $`T=V`$. Take a basis on each address space given by the constant and $`m-1`$ point indicators. For tensors nonconstant off $A$ and constant on $A$ the resulting value space is exactly $`U_Q(A)`$. There are $`(m-1)^{B-|A|}`$ such tensors. This proves (2), with the expectation in ordinary real arithmetic even when $K$ has positive characteristic.

Write $`Q_e`$ for the result of substituting the violation of clause $e$, still viewed on $V$. A rectangle for $e$ sees just $`M_{Q_e}`$. Fix one address at each clause site and the required selected table bit and leave all other blocks free. Since $`Q_e`$ ignores the fixed sites, this restriction loses only duplicate rows and columns. Hence $`H(Q)=\max_e\mathrm{rank}_K M_{Q_e}`$.

## A short set of extra positions suffices at every step

Say a set of marks is good if every directed path consisting entirely of unmarked sites has at most $h$ vertices. Suppose the probability of goodness is at least $`1/2`$. For any path of one to $`h+1`$ vertices take the union of its vertices and their immediate children, a set of size at most $`2h+3`$ since each nonfinal path vertex already has a child on the path. Denote the family of all these sets by $`\mathcal B`$. It has size at most $`B(2^{h+1}-1)`$. It is fixed **before** the marks are chosen.

For every good $A$ we claim

```math
U_Q(A)\ \subseteq\ \sum_{e}\sum_{P\in\mathcal B} U_{Q_e}(A\cup P). \qquad (3)
```

Regard $T$ as a configuration of pebbles. If $`v\notin T`$ and both children are in $T$, substitute $`w_v=1`$ and both child bits zero, the violation at $v$. In $`Q_e`$ the signed coefficient indexed by $`T\cup\{v\}`$ is $`C_{T\cup\{v\}}-C_T`$. The same identity holds unconditionally at a leaf. For the root violation $`w_{\rm root}=0`$ the coefficient indexed by any $T$ containing the root stays $`C_T`$. In particular a toggle with both children present costs one restricted coefficient. The signs cause no issue in characteristic two.

Start at any $`T\subseteq A`$. Install all marked sites in order of decreasing depth. Then install the root if still missing. To install a site already present do nothing. Otherwise recursively install its first and second children if they exist, add the site, and reverse the preparatory moves. Those moves are still legal since they are strictly lower in the DAG and the new site changes no prerequisite below it. The net change is the addition of just the requested site.

In each such operation all deeper marked sites are already present. Below the starting site, active recursive calls therefore run through **unmarked** sites. A call at a present site generates no move. A recursion branch that generates a move contains at most $`h+1`$ sites. At the instant of a move the extra pebbles outside $A$ belong to its call path and immediate children of that path. In particular this accounts for a previously prepared sibling and for the newly placed parent during reversal. Formally at a recursive fork allow the current site and both children as additional positions for **each** subcall, including its reverse. At return only the installed site is added. This proves the assertion by induction even for shared descendants.

Telescope each column of $`C_T`$ along these moves to its final coefficient containing the root. The differences and the final column all belong to the right side of (3). The same space works for every starting $T$, irrespective of which coefficients are nonzero. Thus (3) follows without a full top coefficient or a charge for each different starting set.

## Averaging and the quantitative bound

The dimension $`f_Q`$ and the indicator of goodness are increasing in the marks. For independent bits they are positively correlated. To see this by induction, condition on the last bit, apply the inequality on each slice, then use the nonnegative covariance of two increasing functions of a single bit. Thus the good sets retain at least half the expected dimension. For any nonnegative function $g$, $`\mathbb E g(A\cup P)\le m^{|P|}\mathbb E g(A)`$ by conditioning on $`P\subseteq A`$. Take dimensions in (3) and apply (2) to get

```math
\mathrm{rank}_K M_Q\ \le\ 2(B+1) B(2^{h+1}-1)m^{2h+3} H(Q). \qquad (4)
```

There are $`B+1`$ clauses, counting both the negative apex rule and all generation rules. The estimate holds for any $`m\ge2`$ and $h$ with the stated probability.

For $`m=2,3`$ the unmarked probability is $`p\le2/3`$. Here is the elementary argument from [the half-line calculation](https://github.com/amcnamara/research-complexity/blob/988086fc9d6a487dba20df829b85a6fce635d4ea/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/paths.md#why-this-rank-test-stops-at-three) for a suitable $h$. Start with all nonpositive sites active on the infinite line and take two oriented steps, requiring independent open sites after the start. Let $X$ be the right edge after two steps. Filling every hole behind the right edge between the two steps would give mean $`2(1-(1-p)/p)\le1`$, by the geometric tail of failures from the right. A strict loss occurs when at step one site one is open and zero and minus one closed, and at step two sites two and one are closed and zero open. Only the filled process reaches zero then. This event has probability $`p^2(1-p)^4`$. The edge is integrable by the independent vertical two-step paths from the initial half-line. Therefore $`\mathbb E X\lt1`$ and $`X\le2`$.

Fill only after every two steps. Translation invariance gives independent advances of this law. For some $`\lambda>0`$ the number $`\theta=\mathbb E\exp(\lambda(X-1))`$ is strictly below one by differentiation at zero. Thus for one seed the chance to reach at least $j$ at time $`2j`$ is at most $`\theta^j`$. Reflect the cone to bound reaching at most $j$ as well. Any surviving path has an endpoint in one of these two ranges. Taking

```math
h=2\left\lceil\frac{\log(4B)}{-\log\theta}\right\rceil
```

and a union bound over the $B$ possible starts proves goodness with probability at least one half. This proves (1). No external threshold theorem is needed for this side of the comparison.

## Scope and verification

The proof adapts the reversible moves in [de Rezende et al., v1, Lemma 4.2](https://arxiv.org/pdf/2001.02144v1#page=13) and the exact scalar column spaces in [the preceding ticket](https://github.com/amcnamara/research-complexity/blob/988086fc9d6a487dba20df829b85a6fce635d4ea/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/paths.md#exact-rank-on-full-tables). Here a random set of already available positions, instead of a maximum total pebble count, controls the dimensions of **all** restricted coefficients. The argument concerns the bare pyramid only. A parity split or extra free switches change the underlying local restrictions.

[Finite replay](stacks.py) compares (2) with full column elimination on 90 examples with three by two coefficient blocks over fields of orders two, three and five, including missing top blocks. It checks every initial subset of every marked set through side four, 59,805 schedules including reversals. [Lean](Stacks.lean) checks the column telescope through a tree with stored sites and a common allowed family, and the weighted dimension average by the finite FKG inequality. The schedule construction, block rank interpretation, and path tail are hand arguments. Priority and independent review are open.
