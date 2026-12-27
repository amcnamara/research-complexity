# Two complementary cells suffice on the bare pyramid

**Candidate.** Take the ordinary pyramid of side $n$, with $`N=n(n+1)/2`$ sites $`(i,t)`$ for $`0\le i\le t\lt n`$ and children $`(i,t+1),(i+1,t+1)`$. Write $`w=1`$ for false. The root needs a one. Each internal one needs at least one child with a one. Bottom sites need zeros. Each condition is a single input clause. A valid output is any one failed condition, with no address in the label.

At each site Alice has one binary address and Bob an arbitrary two-bit table of false bits. All choices are independent. Write $`\chi_K`$ for the minimum number of rank-one terms over a field $K$ summing pointwise to one. Each nonzero term carries a single label valid on its whole support. Entries, overlaps and cancellation are unrestricted. Write $`\chi_K^\oplus`$ for the same cost when Bob's cells are complementary, so that with local inputs $`a,b`$ the false bit is $`a\oplus b`$. Then uniformly over all fields,

```math
2^{\Omega(n)}\le \chi_K^\oplus(P_n)\le \chi_K(P_n,2)\le 4^{2n-1}. \qquad (1)
```

For the upper bound read the root and descend through a false child whenever possible. Each read branches on an address and its selected bit. The leaf rectangles give a disjoint exact identity. A shared covering DAG uses only $`O(n^2)`$ nodes by retaining the current false address and reading its children, as in the [earlier simulation](https://github.com/amcnamara/research-complexity/blob/eef6cef64c031fcaff0fe54e8ff6c4d1f6068c77/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/paths.md#the-relation-and-an-upper-bound). There are no auxiliary variables in (1).

The proof uses a smaller triangle of **word comparisons**. Every bit on the large triangle is the disagreement of two separate Boolean evaluations. A unary step between such comparisons can test a whole word for equality when the incoming signal is one. Three binary additions exchange adjacent disagreements. In particular the [earlier obstruction to exchanging guarded signals](https://github.com/amcnamara/research-complexity/blob/eef6cef64c031fcaff0fe54e8ff6c4d1f6068c77/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-pyramid/result.md) does not apply. Neither a mass bound nor a characteristic restriction is required.

## The word relation and its rank

Take the same clauses on a triangle of side $`s\ge2`$, with $`B=s(s+1)/2`$ sites $V$. Fix $`M=256`$. Each site has a private Alice word from a set of size $M$, and a private Bob word from the same set with **one extra word** $`\star`$. Use distinct binary strings of length $`d=9`$. A logical false bit is

```math
w_v=1[a_v\ne b_v].
```

Every choice of these inputs is allowed. Let $`\lambda_K(s)`$ denote the exact term count of this relation. We first show

```math
\lambda_K(s)\ \ge\ (16/9)^{s+1}/1024. \qquad (2)
```

Use the [path calculation, equations (1)–(5)](https://github.com/amcnamara/research-complexity/blob/eef6cef64c031fcaff0fe54e8ff6c4d1f6068c77/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signed/paths.md). For $`S\subseteq V`$ let $`E(S)`$ be the bottom sites reached by paths entirely in $S$ from the root. Form

```math
P(w)=\sum_{S:E(S)\ne\varnothing}(-1)^{B-|S|}\prod_{v\in S}w_v.
```

The matrix of $P$ on the word inputs has rank $`M^B`$. For any tuple $t$ of Alice words take the difference of the Bob column $`\star`$ and column $`t_v`$ in each coordinate, expanding the product of the differences. Every monomial missing a coordinate cancels. The full monomial has coefficient one and gives the point indicator at $t$, since $`1-1[a_v\ne t_v]=1[a_v=t_v]`$. This holds in characteristic two as well. In particular, no independence of all possible bits of a large Index table is needed.

The polynomial vanishes under a root violation. Under an internal violation only monomials missing both children can contribute. Toggling the parent in such a support leaves reachability unchanged and the two contributions cancel. At a bottom violation $`w_j=1`$, only supports

```math
\mathcal S_j=\{S\setminus\{j\}: E(S)=\{j\}\}
```

remain. Indeed a change on including $j$ is necessary and sufficient for survival. The restricted matrix has rank at most $`M^B\Pr[D\in\downarrow\mathcal S_j]`$, where $D$ includes each site independently with probability $`1-1/M`$ and the down arrow allows subsets. Each monomial gives column functions of just the corresponding Alice coordinates. In the tensor basis using the constant and $`M-1`$ point indicators per site, a set $D$ of nonconstant positions accounts for $`(M-1)^{|D|}`$ dimensions and must be contained in some surviving support.

For clarity, the elementary contour bound used here is uniform over **all** possible completions of $D$. View a reached site as a square cell at $`(i,t-i)`$ with successors east and south. Orient the edges around reached cells clockwise and cancel shared edges. The remaining balanced directed graph has a simple cycle through the top edge of the root. The root center lies inside by the upward ray test. All reached centers are inside by edge connectivity, since paths through shared sides cannot cross this cycle. For a unique reached leaf its length $`\ell`$ is at least $`2(s+1)`$ by the two coordinate spans. Exactly half its edges face east or south. At most two of these go outside the triangle, from the unique leaf. All others face cells absent from $S$ and hence from $D$, at most two per missing cell. A cycle specifies these cells, requiring at least $`\ell/4-1`$ absences. With at most $`3^\ell`$ choices from the fixed directed edge this gives

```math
\Pr[D\in\downarrow\mathcal S_j]\le M\sum_{\ell\ge 2(s+1)}(3M^{-1/4})^\ell =1024(9/16)^{s+1}.
```

Multiply any proposed identity entrywise by the matrix of $P$. Each term just scales rows and columns of the corresponding restricted matrix, since its label is valid everywhere the term is nonzero. Rank subadditivity proves (2). Only the lower bound on global rank and the upper bound on restricted rank are used.

## Implementing the word relation with complementary tables

We give a map on each party separately, fixed before seeing the partition. A wire carries a **disagreement** $`\delta f=f_A\oplus f_B`$ of locally computed bits. Alice uses $`f_A`$ as address. Bob uses $`(f_B,1-f_B)`$ as his false table. A blank is two matching local zeros, with complementary table just as at every other site. All XORs are on bits, irrespective of $K$.

An ordered collection of such wires can continue, split or merge consecutive copies of one bit. At a binary split the only condition needed is that an incoming one forces some outgoing one. In particular a disagreement of any common two-input Boolean operation can split into the two argument disagreements. A merge of equal copies preserves their value. Signals may start even where the incoming values are zero. The clauses impose no converse.

### Checking one logical rule

Maintain $d$ incoming wires for a logical site, one for each bit disagreement. For each wire let $p$ be its private bit on the corresponding side, and let $X$ be the concatenation of that party's two child words. The following construction is also used once above the logical root, with one incoming wire, $`p_A=1,p_B=0`$ and $X$ just the root word. In either case $`h=|X|`$ is $`2d`$ or $d$.

1. Split the discrepancy of $p$ into the ordered list of discrepancies of $`p\land[X=t]`$ for all $h$-bit strings $t$. A binary tree suffices since the disjunction equals $p$ on each side. Each wire holds the disagreement of the partial disjunction at that tree node.
2. For each $t$, use a single designated rule with incoming disagreement of $`p\land[X=t]`$, one successor the disagreement of $`[X=t]`$, and the other blank. A failure occurs **exactly** when $`p_A\ne p_B`$ and $`X_A=X_B=t`$.
   Indeed equal guards that are both zero give no incoming disagreement. Equal guards that are both one pass the incoming bit discrepancy. Unequal guards already supply a successor one. Thus every possible failure here certifies the same logical rule at this site, or the logical root condition in the initial construction.
3. Split the discrepancy of $`[X=t]`$ down its conjunction of $h$ literal matches. The resulting discrepancies are exactly those of the bits of $X$, even for the complemented literals. Retain all these wires, also when earlier guards agreed.

All other rules in these trees hold on every input. This construction may produce many copies. The number depends only on $d$.

### Exchanging two adjacent wires

For inputs $`u,v`$ representing bit discrepancies, the transformation

```math
(u,v)\longmapsto(u,u\oplus v)
```

can be carried out in two ordered steps. Continue $u$ and fork $v$ into $`u,u\oplus v`$. A one in $v$ implies at least one of these is one. Merge the adjacent copies of $u$. The sum is again a discrepancy, by taking the XOR of the private bits on each side. Reflection gives the left update. Right, left and right updates in succession give

```math
(u,v)\longmapsto(u,u\oplus v)\longmapsto(v,u\oplus v)\longmapsto(v,u).
```

This works for simultaneous ones, simultaneous zeros and either singleton. It requires no third table entry. The three signals used in the [old idle exchange obstruction](https://github.com/amcnamara/research-complexity/blob/eef6cef64c031fcaff0fe54e8ff6c4d1f6068c77/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-pyramid/result.md) cannot be imposed here. In particular $`u\oplus v`$ itself has a legal complementary realization for these inputs.

### Fitting the wires into the original triangle

Here are explicit loose parameters. Put $`R=2d^2 2^{2d}`$, $`D=R+2`$, $`F=8(D+1)`$, $`L=4F`$ and $`C=32D^2(L+2)`$. For each logical site there are at most $R$ ordered wires after the splits. Sort them by child side then bit number with adjacent exchanges, and merge each consecutive set of copies to one. The right block from one parent and the left block from the next reach their common child in order. At each child sort the at most $`2d`$ arrivals by bit and merge equal copies, restoring the $d$ inputs. At the initial construction there is just one destination. All sorts are fixed ahead of the inputs. Perform one adjacent exchange at a time per site, allowing its extra slot. Different sites of a level work in parallel with identity padding.

For placement use the [ordered paths of the preceding construction, equation (3)](https://github.com/amcnamara/research-complexity/blob/eef6cef64c031fcaff0fe54e8ff6c4d1f6068c77/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-pyramid/rails.md#actual-placement-and-size). In physical coordinates $`q=2x-t`$ at depth $t$, place the slots for logical $`(i,j)`$ at $`q=(2i-j)F+8k`$, $`0\le k\lt D`$, at even-depth frames. Start the initial construction at the physical apex in slot zero. Each ordered transition takes $`L+2`$ levels. A split leaves through both neighboring ports, a merge arrives through both, and a single edge uses the right port at the corresponding end. Separate split and merge transitions, so no edge is involved in both. A designated rule in step 2 changes its value at departure, leaving the unused successor blank. Gaps of eight at frames ensure this blank is available.

The ordered departure and arrival ports are odd, with gaps at least two. Transferring to children shifts centers by $F$, so paired ports $`r,s'`$ have distance less than $L$. In the intervening $L$ steps use at elapsed time $`j'`$ the location

```math
r+j'+2\left\lfloor\frac{j'(s'-r-L)}{2L}\right\rfloor .
```

This interpolates at unit speed by rounding down to the correct parity. The unrounded gaps are at least two and rounding to common parity preserves that bound. No wires collide. Every used site is reached from the apex by these unit steps, hence lies in the triangle. At a split put the outgoing values on the departing paths. At a merge carry the inputs up to their common destination. Other adjacencies cannot create failures, since every one away from designated rules has a designated successor one. Unused sites are blank.

Each of two sorts needs fewer than $`D^2`$ exchanges and each exchange takes six transitions. Splits and merges need at most $D$ operations each per stage. Including the designated rules, transfers and padding, $`32D^2`$ transitions per logical level suffice, also for initialization. There are $`s-1`$ logical transitions and one initialization. If the physical side $n$ satisfies $`n\ge 1+Cs`$, continue the final wires to depth $`n-1`$ by moving right in every remaining step. At the physical bottom every one is a bit discrepancy at its assigned logical leaf. The apex always has value one.

Thus every failing physical clause has a logical answer fixed solely by its position. A physical term pulls back to a rank-one term or zero and the identity is preserved. This proves $`\lambda_K(s)\le\chi_K^\oplus(P_n)`$, regardless of overlaps or which violations were chosen. Taking $`s=\lfloor(n-1)/C\rfloor`$ in (2) proves (1). The constant is large. No claim about a useful exponent at small sides follows.

## Verification boundary

[Lean](Disagreement.lean) checks the address forcing, common-operation split, guarded expansion and exact failure condition, XOR addition and exchange, and a one-coordinate column subtraction. These eight local statements use at most `propext` under Lean 4.19.0. The global geometry, rank, contour and restriction arguments are written proofs. The earlier path and routing records are my own work. This is a proposed argument with priority and independent verification open.
