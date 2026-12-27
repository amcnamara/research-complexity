# Paying for overlaps during multilinearization

**Opening candidate · hand proof · independent review and priority open.** This is a sufficient condition on a supplied computation. A lower bound on the resulting accounting quantity is a statement about representations.

## Statement

Take a finite rooted arithmetic DAG over $\mathbb F_2$ with binary sum and product, variables and field constants. Let $V_v$ be the syntactic variable set below node $v$, and $O_v$ the intersection of the two child sets at a product, empty otherwise. Start $`D_{\rm root}=\{\emptyset\}`$. Propagate every $S\in D_v$ to each child $u$ as $(S\cup O_v)\cap V_u$, keeping distinct sets only. The unique multilinear polynomial agreeing with the output on the Boolean cube has an arithmetic circuit with disjoint variable sets at every product and at most $`4\sum_v\sum_{S\in D_v}2^{|S\cup O_v|}`$ binary gates. Input nodes, constants, and reuse are free.

## Proof

At each pair $(v,S)$ build the multilinear representative for every assignment to $S$. Each representative uses only $V_v\setminus S$. Leaves have their immediate values. At a sum add the two child outputs for the restricted assignment. Each requested child context exists by propagation.

At a product fix every additional variable in $O_v\setminus S$. For each extension, multiply the two requested child outputs. Their remaining syntactic variable sets are disjoint. Eliminate the newly assigned variables one at a time by combining the answers for zero and one via
```math
p_0+x(p_0+p_1).
```
This uses at most three binary gates, agrees at both Boolean values, and the multiplication uses disjoint scopes since $x$ has already been assigned below it. Interpolation never reintroduces a member of $S$. The resulting polynomial is multilinear and agrees on the Boolean cube. Uniqueness follows by induction on the variables, comparing both restrictions of a multilinear difference.

For a fixed $(v,S)$, at most $`2^{|S\cup O_v|}`$ products and $`3(2^{|S\cup O_v|}-2^{|S|})`$ interpolation gates suffice. The sum case costs at most $`2^{|S|}`$. Compute each node, context and assignment once. Fan-out to multiple parents adds no charge. This proves the statement.

## What transfers

For an ordinary Boolean circuit of binary AND, OR and unary NOT, the identities $xy$, $x+y+xy$ and $1+x$ give a circuit over the two-element field of at most three times its size. Apply the accounting **after** translation. If every context and new overlap together has size at most $b$ and each node receives at most $p$ contexts, the bound is $4sp2^b$ for the translated circuit of size $s$ including leaves. With a single set of $b$ variables covering every product overlap, even the simpler procedure of assigning those variables once and interpolating at the root costs $O((s+1)2^b)$.

A large cost for one implementation need not be intrinsic. Squaring a sum of all variables has full overlap, while on Boolean inputs it agrees with that same sum. A repeated shared child also shows why number of paths and number of contexts differ. A formal lower bound becomes a Boolean obstruction here only for implementations with the stated cost control and the same multilinear representative. VNP membership alone supplies no Boolean NP decision target. See [source comparisons](LITERATURE.md) and [finite checks](control.py).
