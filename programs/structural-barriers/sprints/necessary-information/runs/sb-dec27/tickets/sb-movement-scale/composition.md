# A polynomial loss for combining data

Use the [exact signed model](https://github.com/amcnamara/research-complexity/blob/e3d79c2e9a8a14403bd77d9e9376c38f98975aac/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layout-count/layout.md#exact-model-and-profile) with $`m=2^a`$, $`w=a^2`$ and $`k=\lfloor a/2-\sqrt{a\log_2 a}\rfloor`$. All logs below are binary. The following is an all-layout obstruction and a limit on its application to the transfer question.

**Claim.** There are two sequences of tables $A,C$ with linear exact readers such that $B$, formed by taking the XOR of their **data** bits and keeping the digits and zero, needs $`\Omega(m a^{1/4})`$ work moves. The bound holds through halt for every fixed control with arbitrary layout and common preparation. All three have paid gate cost $`\Theta(m)`$. The data of $B$ have an $`O(m)`$-bit description, with polynomial cost in $a$ per bit if one had random access to that description.

**Profile qualification.** In fact **every** sequence with the full profile of this $B$ needs $`\Omega(m a^{1/4})`$ moves. In particular the two easy parts do not supply the easy member required for a separation within a profile. This result rules out using only a global description or a pair of cheap readers as a sufficient resource for arbitrary composition. It does not decide polylogarithmic transfer.

## The tables

Put $`\ell=\lfloor(3/2)\log a\rfloor`$, $`L=2^\ell`$, $`n=m/L`$. Use a bipartite graph on two copies of $`\{0,1\}^{a-\ell}`$. Row $`x=(u,e)`$ for $`0\le e\lt L`$ is the edge from $u$ to $`v=u\oplus h_e`$. Use multiplicity throughout. Choose the shifts so that for densities $r,t$ of subsets on the two sides, the fraction of the $m$ edges between them is at most
```math
 rt+\lambda\sqrt{rt},\qquad
 \lambda=2\sqrt{a/L}\le 3a^{-1/4}. \qquad (1)
```
Indeed, independent uniform shifts give each nonconstant Walsh character an average of $L$ independent fair signs. The probability its magnitude exceeds $`2\sqrt{a/L}`$ is at most $`2\exp(-2a)`$ by the exponential moment bound $`\cosh z\le\exp(z^2/2)`$. Union over fewer than $`2^a`$ characters. The operator averaging a function over these translates is diagonal on the orthonormal character basis for uniform measure. Apply Cauchy–Schwarz to the two centered indicators using the nonconstant norm bound and their respective norms at most $`\sqrt r,\sqrt t`$.

Use a common binary linear map $M$ from two $L$-bit strings to $w$ bits. Require that the coordinates restricted to either half are nonzero and pairwise distinct on that half. Require also that on **any** $`d=8L`$ output coordinates, each fiber has size at most $`2^p`$ for $`p=\lceil5\log a\rceil`$. Such maps exist for large $a$. Draw the $w$ linear forms independently and uniformly. The first failure has probability $`O(w^2 2^{-L})`$. For the second, count $p$ independent vectors in the common kernel of a set of $d$ forms. A union bound gives at most
```math
 2^{2Lp}{w\choose d}2^{-pd}
 \le 2^{-6Lp}(\mathrm e w/d)^d=o(1).
```
Here $`w/d=O(\sqrt a)`$. This also proves the slightly stronger strict dimension bound.

Give the two sides labels $`X_u,Y_v`$ of $L$ bits per vertex, altogether $2m$ bits. On the edge above set the three data words to
```math
 A(x)=M(X_u,0),\qquad C(x)=M(0,Y_v),\qquad B(x)=M(X_u,Y_v).
```
For independent uniform labels all three have legal columns with probability tending to one. On the perfect matching $`e=0`$, any one data column or difference of two is independently fair across the $n$ edges, in each table separately. This handles equality or complementation against each other and the fixed digits and zero by a union bound of order $`a^4 2^{-n}`$. Digits and zero are compared on the entire cube. We impose one further condition on the labels below. The shifts and the map require only polynomially many bits in $a$.

## Linear upper resources

For $A$ put the rows in order by $u$ then $e$ and for $C$ by $v$ then $e$. In either order put both signs at each row with copies consecutive within sign. Follow all rows by signed columns with copies consecutive, then the payload.

Use tiles of $`a^6`$ consecutive vertices, padding the last if needed. Each has the shift and form directories, a header and scratch of size $`O(a^5)`$, and for each vertex its label, name and a marked strip of $4L$ row slots. The total is $`O(m)`$. Scan strips to the first one. At the first one check that it is at a first copy, then require its adjacent mate. Hold the input as necessary and obtain the vertex and $e$ from the local record and position. The selected tile contains everything needed to compute $x$, including $`u=v\oplus h_e`$ in the second order. It also gives the count of remaining row slots. Its size and all local lookups, even by repeated single-head sweeps, are polynomial in $a$.

Require zeros to the end of the rows. Check the one signed column pair, obtain its bit from this same tile, check the payload parity with the two signs and require the exact marker. For the rows after the hit and the payload use stationary binary countdowns. With the low end fixed and the high one marked, the total trailing zeros over decrements down from $b$ are $`\sum_{j\ge1}\lfloor b/2^j\rfloor\le b`$. Hence all moves including returns are $`O(m)`$. Reject on any failed check, absent pair, early marker or extra symbol. The scan before the hit also has this bound when the word ends early or has no hit. All parameters and fields are marked in the common preparation and the control is fixed.

For all three gate bounds, check the original selectors with a linear tree computing hit flags, duplicate flags, signs and the address digits (at height $i$ pay $`O(i)`$ gates per node to return the within-node address). Check exact copies and parity in linear size. Compute $v$ by a polynomial-size shift table and decode either vertex name into all its indicators by the binary prefix tree with $`O(n)`$ gates. Selecting both labels costs $`O(n L)`$ gates by disjunctions of indicators. The remaining forms, digit and column selection cost polynomially many gates in $a$. The $m$ essential payload bits give the matching lower bound by bounded fan-in.

## A label choice valid against every window

Set
```math
 s=\lfloor \sqrt a/1024\rfloor,\quad
 P_g=\frac{10^{-8} a^{1/4}}{\log g},\quad
 T_g=\lfloor m P_g\rfloor,\quad
 b_g=\left\lceil\frac{8T_g}{s+1}\right\rceil,\quad
 F_g=b_g\log g .
```
Use $`2\le g\le a`$. In particular $`F_g=\Theta(m/a^{1/4})`$ uniformly. Fix $a$, the shifts, $M$ and the following two decoding conventions. Call a set of edges visible from a description if for each such edge it is possible, with an additional hint of at most $`4a`$ bits, to get at least $d$ distinct correct data coordinates of $B$ at the edge, with their indices. The hint will name one physical position or one logical row. The two conventions are as follows.

* For a [window description](local.md#exact-recovery-in-a-window) use the earlier physical row slot for sign zero. Decode the tuples. For each data column reported at that slot, its column sign is the entry. The earlier row slot is identifiable by removing the printed column pair. Discard conflicting reports. For an exact reader there is no conflict.
* For a [changed-row description](https://github.com/amcnamara/research-complexity/blob/fdfcca6e4b3243a5dc3a085b3365d7266c27a737/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-critical-profile/kernel.md#model-and-local-requirement) give the logical address. On the changed rows the description supplies the entire word on the $B$ side.

In both conventions use the **first** $d$ reported coordinates in index order and require all of these to be correct. This last condition avoids any cost of specifying a subset of the reports.

Choose labels with the following property for both decoders simultaneously. For every $g$ and every description of at most $`2 F_g`$ bits, the visible edges touch fewer than
```math
 h_g=\lceil 4F_g/L\rceil
```
vertices in total. To see existence, if $`h_g`$ distinct vertices are touched, list them with their sides, each with one incident witness hint. For each one record also a $p$-bit index in the fiber of $M$ on the reported coordinates. This recovers the vertex label even without the name of its neighbor. Print all remaining labels literally in a fixed order. The description, including a length, choice of decoder and $g$, now costs at most
```math
 2F_g+O(a)+h_g(5a+1+p)+(2m-h_g L)
 \le 2m-F_g
```
for large $a$, since $`L/a\to\infty`$. This is a count with fixed decoders, independent of their running time. Even counting all shorter strings and summing over $g$ has vanishing probability under uniform labels. Thus one can meet this property and legality simultaneously, without fixing any future controls or permutations. The code, graph and $a$ can be supplied to the decoders for free since fixed before choosing the labels.

By (1) the fraction of all edges visible from **one** such description is at most $`\rho^2+\lambda\rho`$, where for all sufficiently large $a$ we can use
```math
 \rho=40\cdot 10^{-8}a^{1/4}/s\ \ge h_g/n .
```
Consequently even $2s$ such descriptions together cover less than $`1/8`$ of the edges. Indeed $`s\ge\sqrt a/2048`$ eventually, so
```math
 2s(\rho^2+\lambda\rho)
 \le 4096(40\cdot10^{-8})^2+6(40\cdot10^{-8})\lt1/8. \qquad (2)
```

## Applying both decoders

Let $D$ be **any** legal table of this profile, possibly $B$ itself. Partition the addresses into $s$ nearly equal consecutive groups of whole aligned blocks from the [product-kernel argument](https://github.com/amcnamara/research-complexity/blob/fdfcca6e4b3243a5dc3a085b3365d7266c27a737/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-critical-profile/kernel.md). Each block has size $`q=2^{a-\lceil40\log a\rceil}`$. Equality of the named counts gives a description of both data words on every changed row plus their flags in each block. Concatenate these within each group with block indices and lengths. Each group costs
```math
 O((m/s+q)(\log a)^3+\mathrm{poly}(a))=o(F_g)
```
bits. Every changed edge is visible by this second convention. No bound on the number of differing columns was used.

Suppose an exact reader of $D$ with at most $a$ states and $`2\le g\le a`$ symbols has worst-case movement at most $`T_g`$. Apply the [simultaneous window bound](local.md#simultaneous-consequence) with width $`b_g`$, budget $s$ and uniform positives on all $mw$ choices of row and data column, with row sign zero and payload zero. The column sign is the $D$ entry. Some shift reports at least $`7mw/8`$ tests, on at most $`2+2T_g/b_g\le s`$ intervals for large $a$. Each window costs at most $`2F_g`$ bits. Indeed the overhead in (1) of the window bound is $`2^{O(\sqrt a\log a)}=o(F_g)`$, even with these growing controls.

Charge a reported test to the window containing its first row hit. For a given edge and window call the contribution light if it contains fewer than $d$ tests. All light contributions total at most $`smd\le mw/128`$. Therefore more than half the edges have at least one window containing $d$ or more distinct reported data coordinates. For each such unchanged edge all reports there are correct for $B$ and its earlier physical sign-zero slot is a valid hint. Every changed edge already has a hint by the other convention. This contradicts (2).

The bound holds eventually simultaneously for every such reader at each size. For fixed control and alphabet this gives the claimed exponent. Any missing finite initial sizes with a legal model can use arbitrary common legal tables. The proof never required a prescribed physical order, equal signs across the two tables, or cheap access to the descriptions. It uses common preparation within each decision, exact acceptance on malformed inputs in the window lemma and the full cost until halt.

## What would have to change

In this proof the two classes of reports can use independent positions for the same row. More generally, for a profile with a linear source, unchanged tests have the source windows and changed tests have the aligned descriptions. At the scale above these already cover almost all target tests with short descriptions, if one allows the two classes separate hints and does not require a single physical order. A separation based just on the impossibility of such a cover would also rule out the assumed source. The argument leaves open the cost of routing the **same** stream to these two kinds of information.
