# Covering the negative words by full-rank tests

**SUPPORT · circuit · candidate hand proof.** A direct approach to the [fixed sparse matrix problem](https://github.com/amcnamara/research-complexity/blob/b4a855b667c831804812cc37fd76022e6a57308a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows/bases.md) is to relax the matrix in many different ways. Keep every basis independent in every relaxation. Require each negative word to fail at least one relaxed test. The following gives an exponential obstruction to this approach. It permits **arbitrary new binary labels in every test**, a shared implementation, arbitrary monotone combination, and an additional raw nonnegative weighted score. There is only one demanded output. No intermediate answer for each omission or exchange is required.

## Exact model

Take $`m=2n`$, $`M=2m(2m-1)`$, $`1\le g\lt n`$. In the fixed directed graph there are $m$ binary trees directed out of their roots and $m$ directed into their roots, each with $m$ leaves. Join outgoing leaf $j$ at root $i$ to incoming leaf $i$ at root $j$. Use the balanced labelled trees of the pinned construction. Let $D$ be the adjacency matrix with tails indexing rows. The fixed binary matrix and target are

```math
A_*=[I_M\mid I_M+D],\qquad \tau_*=e_{\text{first outgoing root}} .
```

There are $`2M`$ input bits, one per column. Accept every basis of size $M$. Reject every set of size $`M+g`$ of rank $`M-1`$ missing $`\tau_*`$ from its span. Other answers are free.

A test uses one arbitrary binary vector $`b_i`$ per bit, in any dimension, and computes on **all** words $X$ the Boolean function

```math
T(X)=\left[\dim\langle b_i:i\in X\rangle\ge M\right].
```

Require $T$ to accept every basis of $`A_*`$. There is no other relation required between the two matrices. Allow a coordinatewise nondecreasing readout of a list of such bits and one extra number $`\sum_{i\in X} w_i`$ with arbitrary fixed real $`w_i\ge0`$. Give this readout and the raw score free of charge for the lower bound. The list of Boolean signals has to be produced by a single binary AND/OR circuit. Count each physical gate once with free input wires, constants, depth and fan-out. Equal outputs need be counted only once. Different tests can share arbitrary computations.

**Result.** At every sufficiently large $n$, uniformly for $`1\le g\lt n`$, this costs at least $`2^{n^{1/4-o(1)}}`$ gates using the external full-rank theorem below. The finite implication in terms of any hard matrix is unconditional. The result concerns one way of constructing the separator. General shared circuits can have gates that fail on some bases, use arbitrary raw inputs in the final computation, or compute a rank test correctly only at the requested weights. The proof needs the stated total correctness of the individual rank tests.

## Transferring an auxiliary matrix to the actual inputs

We recall the [third step of the pinned proof](https://github.com/amcnamara/research-complexity/blob/b4a855b667c831804812cc37fd76022e6a57308a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-windows/bases.md#3-fixed-matrix-fixed-target-central-weights) and record the effect on other tests. Let $A$ have rank $h$, with $`h\le m`$ and at most $m$ columns beyond a basis. Let its target be a named basis column. Use that basis to put the matrix in the form $`[I_h\mid B]`$, target at the first row. Each original bit maps to a different input in the fixed graph. The identity bits go to outgoing root identities and the remaining bits to incoming root columns of $`I+D`$. Unused root identities are high, and other unused root columns low.

Retain all internal vertices including leaves except outgoing leaves for zero entries of the zero-padded $B$. At a retained internal vertex take just its $`I+D`$ column constantly high. At each deleted one take just its identity. The set $F$ of constant high columns has size $`M-h`$ and is independent. Indeed eliminate the constant identities first. On retained internal rows the retained columns have the invertible block $`I+D_{J,J}`$ where $J$ is the retained set, by acyclicity. Eliminating it leaves the path counts modulo two from the outgoing roots to the incoming roots, which are exactly the entries of $B$. The target has zero internal entries. Consequently for **every** auxiliary word $X$ the weight and rank both increase by $`M-h`$ and target membership is preserved.

For each supplied test the columns on $F$ are also independent in its own representation, since they extend to an image of a basis and the test accepts all bases. Quotienting that representation by the span of $F$ gives a test on the auxiliary columns at threshold $h$. It accepts all bases of $A$ and has exactly the old output on every substituted word. The gate cost cannot increase on substitution. The raw score acquires only a constant offset.

## A family of adversarial exchanges

Take any binary full row rank matrix $H$ of width $p$ and let $`D_H`$ be the least binary monotone circuit size for deciding whether enabled columns of $H$ span all its rows' ambient space, on **every** input. Take $L$ independent copies of the ambient space, with their own columns. The resulting direct sum matrix has $`N=Lp`$ columns $`a_i`$, rank $R$, and relation space $K$. Use $`N\le n/2`$. Assume $`\dim K\ge L`$, as holds when $H$ has a dependent column set. Write

```math
K_0=\{w\in K:\sum_i w_i=0\}
```

over the binary field. It has codimension at most one in $K$.

Enlarge the $R$-space with standard basis $`e_j`$ by $N$ private directions $`u_i`$ and one target direction $`\tau`$. Use the following auxiliary columns, with separate input positions even for copies.

| Positions | Binary labels |
|---|---|
| Fixed basis choices | $`e_j`$ for every $j$, and $`\tau`$ |
| Private pairs | $`P_i=u_i,\quad Q_i=u_i+a_i+\tau`$ |
| Repeated column, $`g+1`$ positions | $`z=\sum_i u_i+\sum_j e_j`$ |

This has rank $`h=N+R+1`$ and $`N+g+1`$ other columns, within the transfer limits. Use the basis of the first row of the table and all $`P_i`$, with $`\tau`$ first.

For $`w\in K_0`$ take the negative word $`Y_w`$ consisting of every $`e_j`$, one column per pair (choose $`Q_i`$ for $`w_i=1`$), and all $`g+1`$ copies of $z$. Before the copies these are $`h-1`$ independent columns. Their sum is $z$ by the two equations on $w$. The functional with values one at $`\tau`$, zero at every $`e_j`$ and $`w_i`$ at $`u_i`$ annihilates the selected columns and takes value one on **every** unchosen alternative. Thus the weight is $`h+g`$ and the rank is $`h-1`$, missing the target.

Keep any one copy of $z$ and discard the other $g$. The resulting $h$ columns $`C_w`$ form a circuit, meaning a minimally dependent set. Their sum is zero and the first $`h-1`$ are independent. Removing **any** one of them and adding **any** unchosen pair alternative gives a basis. The same holds for adding $`\tau`$. In particular, the argument need not predict a distinguished pivot, a preferred copy of $z$ or a preferred exchange.

## What one rejection forces

Use the same first copy of $z$ in all $`C_w`$ for bookkeeping. If one contracted test rejects $`Y_w`$, it is dependent on $`C_w`$ but independent on each proper subset, since those subsets extend to bases it accepts. Over the binary field its columns on $`C_w`$ must therefore also sum to zero. Subtract this equation for two different rejected words. The test then vanishes on the relation vector putting ones on **both** private positions for each changed bit.

Write $`\mathcal R\subseteq K_0`$ for the rejected vectors of one test. If nonempty, let $`J\le K`$ be the span of their pairwise differences. Then

```math
|\mathcal R|\le 2^{\dim J}.
```

If $`\mathrm{codim}_K J\lt L`$, the test by itself computes unrestricted full row rank for $H$ after a wire restriction. To see this, enable all $`P_i`$ and $`\tau`$. Disable every $`e_j`$ and every copy of $z$. Enable each $`Q_i`$ by the corresponding input of $H$, repeated across the $L$ copies **in this restriction of the circuit**. There was just one column per bit in the separator problem.

On a full row rank input the auxiliary columns now span the $h$-space, hence contain a basis and the test accepts. Otherwise write $S$ for the indices of enabled $`Q_i`$. Their underlying vectors have rank at most $`R-L`$ by the independent copies. Relations of the auxiliary word correspond bijectively to the vectors in $K$ supported on $S$. Indeed a relation uses the same coefficient on $`P_i,Q_i`$ and the parity of these coefficients on $`\tau`$. Thus the actual rank is at most $`h-L`$. For the test, all the relations from $J$ supported on $S$ still hold, with zero coefficient on $`\tau`$ by evenness. Restriction to a coordinate set increases no codimension inside the restricted space. The rank in the test is therefore at most $`h-L+\mathrm{codim}_K J\lt h`$. This proves the asserted total computation. Its off-promise evaluations are exactly why a supplied test has to be correct as a rank threshold on all words.

Consequently if the entire circuit costs less than $`D_H`$, each available test rejects at most a fraction $`2^{1-L}`$ of this negative family. This conclusion uses a single output cone of the shared circuit for each comparison. No independent price for each cone is assumed.

## Completing the scalar count

If every test accepts $`Y_w`$, the raw score there must be strictly smaller than on every basis. Otherwise the readout would accept by monotonicity. Exchange the chosen private column at any $i$ for the alternative, discarding $g$ copies of $z$. Since all raw weights are nonnegative, the unchosen column must have strictly greater weight than the chosen one. At most **one** word in the family can obey these strict preferences at all positions. In particular a single threshold of the raw bits cannot explain away a positive fraction of the exceptions.

Every binary rank test at threshold $M$ needs an actual gate. It accepts a basis and rejects every word of size one. Counting distinct physical outputs and using a union bound, the total circuit size is at least

```math
\min\left\{D_H,\ (1-|K_0|^{-1})2^{L-1}\right\}. \qquad (1)
```

The estimate does not require a fixed test to reject all failures on one projection. The choice of rejecting test is allowed to depend on the entire word.

For the quantitative input I use [Cavalar, Fabris, Mukhopadhyay, Srinivasan and Yehudayoff, Negations are powerful even in small depth, arXiv:2512.19515v1, Theorem 4.16 and its proof, page 28](https://arxiv.org/pdf/2512.19515v1#page=30). This is the December 2025 preprint version, with [published record](https://doi.org/10.1145/3798129.3800911). I use the Boolean lower bound as external, without independently verifying it. In the theorem take its parameter $t$ and write $`b=\lceil t^{3/2}(\log t)^2\rceil`$, $`\ell=\lceil\log_2 b\rceil`$. Its proof takes the full row rank function of a binary matrix with $`\ell t`$ rows and $`p=\ell b`$ columns, with

```math
D_H\ge 2^{p^{1/3-o(1)}} .
```

Use the largest such length at most $`n^{3/4}`$ and $`L=\lfloor n^{1/4}/2\rfloor`$. Consecutive available lengths have ratio tending to one, so $`p=n^{3/4+o(1)}`$. This gives the claimed lower bound in (1) at every sufficiently large order, including at $`g=\lceil\log_2\log_2 n\rceil`$. The source lower bound is for unrestricted full row rank. Applying it directly to the two endpoint promise would be unjustified.

## When a basis-preserving test uses a smaller threshold

The all-ones relation step can fail if a test asks for rank only $`t\lt M`$ while accepting every original basis. Here is a separate bound for such tests, with the same transfer to the fixed matrix. It concerns a different family of negative words. For this count take $`N\le n/2`$, $`2\le R\le N`$, $`N\ge2`$, with arbitrary binary vectors $`a_i`$ in the $R$-space. Take target $`\tau`$ and $`h=N+R+1`$ as before. Use

* all $`e_j`$ and $`e_j+\tau`$, and $`\tau`$ itself,
* for each $i$, all three columns $`u_i,u_i+a_i,u_i+a_i+\tau`$,
* one copy of $`\sum_j e_j`$ and $g$ copies of $`\sum_i u_i`$.

Take $`N\le n/4`$ to ensure $`R+2N+g+1\le2n`$ columns beyond the basis. Choose even binary strings $v,w$ of lengths $R,N$ independently. Select the anchors $`e_j+v_j\tau`$. At private position $i$ select $`u_i`$ if $`w_i=0`$ and $`u_i+a_i+(1+v\cdot a_i)\tau`$ otherwise. Include all sum columns. The normal with values $`v_j,w_i,1`$ on $`e_j,u_i,\tau`$ annihilates the choices and all the sum columns. Every unchosen alternative in the indicated binary decisions is outside, for the private pairs at the chosen $v$. Weight and rank are $`h+g,h-1`$ by the independent anchors and private columns. Every selected column is redundant. The anchor sum covers each anchor, and the private sum together with suitable anchors covers each private choice. Both sum columns are themselves generated. Removing any single selected column and inserting its outside alternative thus leaves a set containing a basis.

Take a test on the actual fixed matrix, with any threshold $t$, accepting all bases. If it rejects one of these words after substitution, its rank there must be $`t-1`$, and the outside alternatives each increase rank. This follows by adding an outside column, since a basis is then present. Constant high columns from the transfer are included in the rank throughout.

Consider the binary prefix tree of its rejected pairs $`(v,w)`$, reading $v$ first and then $w$. At a branching node both options are outside the span of the common earlier choices and all fixed selected columns. Indeed each is outside a completion choosing the other. Thus on any root-to-leaf path every branch adds one to the rank accumulated on chosen columns alone. The constant high set has $`M-h`$ independent columns in the **original** matrix, but at a lower threshold its test rank need not equal $`M-h`$. Denote its test rank, including the two kinds of sum columns, by $f$. No path has more than $`t-1-f`$ branches. A binary tree with at most this many branches per path has at most $`2^{t-1-f}`$ leaves. A test rejecting a fraction $`\eta\gt0`$ of the $`2^{R+N-2}`$ words therefore satisfies

```math
t-f\ge h-2-\log_2(1/\eta). \qquad (2)
```

The lower bound is on the **remaining threshold after fixed columns**, which is the relevant quantity in the programmed instance.

There is also an upper bound on the rank of the union of options when the private pairs are fixed. Fix a value $v$ and suppose the rejected fraction among even $w$ at that $v$ is $`\xi\gt0`$. Start with all common columns and **both** private options per position for that $v$. At each decision discard the unused one. At a branch the discarded column participates in some other rejected completion where it can be removed while still leaving a spanning hyperplane in the original matrix. In fact it is redundant also in the test. Removing it and adding the other option gives a set containing a basis, so removing it alone leaves test rank at least $`t-1`$. That whole completion is within the current pool. Hence the pool loses no rank at a branch and at most one at a forced decision. A path exists with at least $`N-1+\log_2\xi`$ branches by the same leaf count. The initial pool therefore has rank at most

```math
t+\log_2(1/\xi). \qquad (3)
```

For a family of $q$ tests whose rejections cover all these words, one has $`\eta\ge1/q`$ for some test and $`\xi\ge\eta`$ for some $v$ for it. Equations (2) and (3) pin down its available rank to logarithmic slack. These do not by themselves force preservation of exact binary relations at lower thresholds. The full-threshold conclusion (1) is separate. None of these bounds forces an unrestricted monotone circuit to materialize rank signals.
