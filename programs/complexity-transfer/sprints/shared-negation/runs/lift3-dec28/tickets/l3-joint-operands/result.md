# Carry the joint image through a whole block

**CERT · circuit · candidate.** Fix any binary matrix with $n$ columns and $`O(n)`$ rows, a target and one interval $`[a,a+g)`$ of mask weights. For $`0\le a\le n`$, $`1\le g\le n`$, a deterministic nonuniform positive circuit on the permission bits alone decides target membership in the enabled span throughout the interval. There is no nullity restriction. Counting every physical binary AND and OR, [the strongest size bound (35)](uniform.md) is
```math
                     n^{7/2}2^{g+O(\sqrt{\log_2 n}+\log_2(1+g))}.
```
It has zero error on both signs. No flag, complement, basis or weight is supplied. The main point is that a common label can identify the same mathematical pair for many separately delivered observations, even when some other observations are entirely missing. This permits reuse of one projection change for many simultaneous joint answers.

## Decision on the original ports

For the [fixed ordered split graph and singleton charge](matrix.md#scope-and-the-escape) at $`P=16v`$, put $`\ell=\log_2P`$, $`L=\log_2\ell`$. The circuit accepts every superset of a coherent row and rejects every subset of a common table word. With $`C_k(P)`$ the minimum total size under $k$ NOTs and $`K_a(P)`$ the minimum NOTs within the literal $`P^a`$ gates,
```math
 \begin{aligned}
 \log_2(2C_k(P)+1)&\le\tfrac72\ell+w+O(\sqrt\ell+\log_2(1+w)),
       &w&=1+\lfloor P/2^k\rfloor,\quad k\ge0,\\[0pt]
 K_a(P)&\le\ell-L+O_a(1),
       &&\text{every fixed }a\gt7/2 .
 \end{aligned}
```
Both bounds are on all sufficiently large orders. The first follows from [the uniform substitution (36)](uniform.md#full-decision). The second already follows from the simpler (17) and (25). In particular the endpoint holds below degree four, including at $`a=15/4`$. This does not give an endpoint at exactly $`7/2`$.

For [exactly the dense promise (1)](matrix.md#scope-and-the-escape) take $`M=16P`$, $`h=g`$, $`m=M+2g`$, $`16\le g\le\ell`$ growing, $`D=1+\lfloor P/g\rfloor`$, $`E(P)=2^{g+O(\sqrt\ell)}`$. The proof keeps the augmented rank, both distance inequalities, every subset-rank inequality, the interval and the required nullities. The supplier uses $`n=2M`$. Here are the charges including [the complete shared selector and the two different transfers](transfer.md), with the final price from (35).

| Guarantee available | Total physical gates | Power at $`g=\lfloor\ell\rfloor`$ |
|---|---|---|
| Central supplier alone | $`s_{\rm supp}\le P^{7/2}E(P)`$ | $`9/2+o(1)`$ |
| One port decision using only that promise | $`O(D^2(s_{\rm supp}+1)+D^3+P^2)\le P^{11/2}E(P)/g^2+O(P^3)`$ | $`13/2+o(1)`$ |
| One direct decision at arbitrary nullity | $`P^{7/2}E(P)+O(P^2)`$ | $`9/2+o(1)`$ |

Thus the supplier fits $`O(M^6)`$ and both receivers fit **strictly below** $`P^8`$. Both use at most $`\lceil\log_2D\rceil=\ell-\log_2g+O(1)`$ physical NOTs, all in one selector. No work by another decision on the overlap is assumed. In particular the direct circuit itself also answers the residual of the two-output construction.

At $`g=\lfloor c\ell\rfloor`$ with $`0\lt c\le1`$ fixed, choose $`c\lt a-7/2`$ directly, or $`c\lt a-11/2`$ if only the central conclusion survives. The latter gives the endpoint at every fixed degree above $`11/2`$. At $`g=\Theta(\sqrt\ell)`$ both give $`\ell-L/2+O(1)`$ NOTs at the respective fixed degrees. Any more slowly diverging $g$ gives saving $`\log_2 g-O(1)`$. The degree is fixed independently of the saving, with no subsequence or extra input promise on the ports.

The upper comparison uses the fixed host alone. Retain the induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree premises on the lower side. The lower $`\ell-L-O(1)`$ at degree eight applies also at every smaller degree by containment. At eight the [reviewed upper](../l3-review-width/review.md) already excludes the stronger lower midpoint and constant-loss endpoint. The new bound concerns physical cost. The unrestricted lower bound is unchanged.

## What has to agree

1. [Scalar read (14)](reply.md). At each sender the receiver's own joint sum has a specified solution $`(Y,0)`$. Compute its **sender** label using the common boundary. For a desired coded bit $e$ and label map $H$, test the possible parity of $`e+uH`$ for every label functional $u$. One form kills the homogeneous fiber. This certifies the bit even with unrelated witnesses in the different tests.
2. [Block renewal (17)](blocks.md). Decode at most two groups for the next $s$ literal coordinates in advance. On every physical position shrink the overhang by one, even on a skip. The destination interval is independent of the path. This and the scalar read give [total price (23)](price.md#one-fixed-bank) with $`2^{2g+O(u/\log_2 u)}`$ at $`u=\lceil\log_2(n+2)\rceil`$.
3. [Joint transport (28)](bundle.md). Separate the common fields of a row from each traveling bit. Rebuild the common fields by a sparse vote. Use [digit paths and a single stable set (31)](network.md) so many bits can share a change of equations. Neither the validity nor the presence of one bit is used to certify another. This gives [price (32)](width.md) with $`2^{g+O(u/\log_2 u)}`$.
4. [Check decoder (34)](decoder.md). Even when honest positions can be silent and faulty ones contradictory, parity votes shrink the set of positions that can be wrong. This permits a constant ratio of versions to group length and gives [the final price (35)](uniform.md).

The [overlap with the parallel block supplier](controls.md#comparison-with-a-simultaneous-result-on-marks) includes the same degree threshold and use of one coded bit for a whole block. The [two parallel prices](../l3-common-laws/record.md) are $`n^{7/2}2^{3g/2}`$ and $`n^{11/3}2^g`$ up to subpolynomial factors. Its terminal test with the present producer also gives a common cost $`n^{7/2}2^{g+O(\sqrt{\log n})}`$ and $`n^2 2^{g+O(\sqrt{\log n})}`$ per further mark for logarithmic widths. See [sources and pins](sources.md). Priority remains open.

## What the basis exception permits

At any cut the whole genuine marked sum, and every genuine correction, already lie in the actual prefix span by [identity (2)](matrix.md#scope-and-the-escape). In that semantic sense zero extra directions suffice. The following two obstructions use a **single completed matrix** and actual cancellations of mandatory operands.

* [If one must offer the answers from prefix data](joint.md), even allowing new bases after each inspection and arbitrary free selection after the mask, one positive defeats all subexponential banks of sublinear total preimage dimension. The same positive defeats each listed adaptive scan at every cut in a linear band and the data work at every layer. A history may admit exponentially many different true joint requests across completions. At one fixed cut on one full input it needs just one of those answers.
* [If one must build checked sums](groups.md), give the entire real prefix and the mark for free. With $u$ mandatory options left and at most $b$ fresh enabled options per checked sum, at least $`\lceil u/b\rceil`$ independent joint sums are needed at that single cut. The sharp extra dimension is $`\lceil u/b\rceil-1`$ for $`u\gt0`$, even with changes chosen freely after the mask. If fresh terms must come from genuine solutions or corrections and the simultaneous pools are offered by subexponential prefix menus of sublinear added dimension, one step must absorb all but a sublinear number of the actual terms at the tested early cuts.

These statements distinguish a budget on the span **offered before the suffix**, a budget on added directions with free hindsight, and unlimited fusion of a single true sum. The [cheap control](controls.md#the-adverse-family-admits-a-cheap-separate-decision) uses the entire mask. The new circuit uses many real names, labels and distributed linear observations. Neither argument infers a general obstruction from individually unavailable names.

## Status and next test

The proofs are candidates. [Twenty-one local Lean statements and four finite tests](audit.md) check parts of the arguments. No independent verdict on (17), (27) or (35) is asserted. A useful adverse review would first try to introduce a wrong bit through a damaged intermediate version at a false count and then reuse it on a true receiver. The required implication is simultaneous preservation of individually valid flags when the common fields are rebuilt separately. Losing that implication would remove the stronger price conclusions (27), (32), (35) and (36), leaving the scalar proof and its two transfers for separate checking.

For a further power saving, the first missing step of this approach is to keep the moving literal boundary and all retained coded coordinates at total cost below $`n^{1/2}`$ per long record by a fixed power while still testing the next equation and protecting the joint label. The present storage and step count pay $`s+n/s`$ before width factors, minimized at square-root scale. This is a limit of that accounting. It gives no lower bound on other representations.
