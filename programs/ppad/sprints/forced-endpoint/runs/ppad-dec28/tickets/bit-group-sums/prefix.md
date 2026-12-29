# A dense certificate with a cheap inverse

GEOMETRY · 29 December 2026 UTC · [Rank tests](mixing.md) · [Shared choice lower bound](thinning.md)

High rank after removing local fields cannot by itself certify useful compression. There is an invertible linear transformation of the [staggered history](../bit-short-fields/layout.md#construction-without-complete-word-checkpoints) with the following properties.

* It changes no length and uses no extra certificate fields. Its inverse adds constant depth and linear ports to the verifier, with every copy charged. Every report remains exact for all names.
* On the two-half sample, every supplied bit can change with **each** group individually. Nevertheless a full independent list of combinations of at most three supplied bits recovers fields depending on at most one group apiece.
* For every $`1\le s\le b/4`$, representing the actual transformed history by a common choice and functions of at most $s$ groups per bit needs $`\Theta(p/s)`$ common bits. The functions and support sets can depend on the choice. Even for a linear subtraction the residual rank cost is of this order.

This separates [small common choice](thinning.md#precise-statement) from easy **decoding back to local fields**. It uses the longer history. It does not give the desired $`O(p\log p)`$ certificate.

## The change of variables

Consider the one-bank read certificate on $`p=b^2`$ data and $p$ requests. Each address has a unique datum. In the test there are two requests per used address and no others. Thus if $a$ is a zero-based address and $`n_a`$ counts the used addresses strictly below $a$, the zero-based scan position $`a+2n_a`$ carries that datum. This position is independent of the high assignment and both permutations. The positions are fixed for **all** inputs, including those where they hold something else.

Reorder the $q$ actual certificate coordinates so that the first $p$ are these scan positions, in order of low digit $j$, then high digit $g$. In particular consecutive blocks of length at most $b$ in that sequence have distinct groups. Leave all other coordinates in their original relative order. Call this raw vector $x$, now indexed from one. Put $`c_i=x_1+\cdots+x_i`$ for $`1\le i\le p`$ and $`c_0=0`$. The new vector is

```math
 e_i=\begin{cases}
 c_i+c_p,& 1\le i\le p/2,\\[0pt]
 c_i,& p/2\lt i\le p,\\[0pt]
 x_i+c_p,& p\lt i\le q .
 \end{cases}
```

In particular $`e_p=c_p`$. Restore the prefixes with this bit, then use adjacent differences to recover the first $p$ coordinates. Recover the remainder by adding $`e_p`$ again. All these operations are over $`\mathbb F_2`$. Every inverse row has weight at most three after cancellations. Thus the inverse can be printed with fixed two-input Boolean operations, charging $`O(q)`$ extra ports. The forward basis can be very expensive for a shallow circuit. It describes the supplied history, so the executed test uses the inverse only. There is a bijection between **all** strings before and after the change. No special agreement or distribution assumption is needed to transfer verification.

At fixed high assignment on the test, coarsening keys to high names commutes with minimum and maximum. The intervals at all comparator positions are fixed. The switch flags and stored digits belong to a single group or are constant, since cross-interval choices are fixed. Scan restarts at a datum and return uses the same switches. In particular with the names fixed, every raw bit is either constant in the table or a single copy of a table bit. Thus every transformed bit is an XOR of functions of the specified kind. The first $p$ each sum at least $`p/2`$ consecutive table bits, including at least $`b/2`$ from each group. The others contain parity of the whole table with at most one table bit cancelled. This proves full activity for every bit at every point.

## The shared cost is sharp

Fix one value of the common choice. On the second half of the prefix positions, take the last row of each successive whole block of $`4s`$ positions. Let $`J_i`$ be the at most $s$ groups used at such a row by its proposed local function. Temporarily select groups independently with probability $`1/(4s)`$. Keep the row if its support is disjoint from the selection and at least one group in its preceding block (including the row) is selected.

Avoiding $`J_i`$ has probability at least $`3/4`$. There are at least $`3s`$ distinct other groups in its block. Independently, hitting one has probability at least $`1-e^{-3/4}\gt 1/2`$. Hence there exists a selection keeping at least $`(3/8)\lfloor p/(8s)\rfloor`$ rows. Choose one selected table column in each retained block. On these rows and columns the encoded coefficient matrix is lower triangular with unit diagonal.

Now fix all names and all other table bits. The proposed local values on the retained rows are fixed, even for arbitrary nonlinear functions. The independent uniform table bits in the chosen columns have at most one assignment matching the prefixes, by triangularity. Thus the probability of matching the specified history at this choice is at most $`2^{-\Omega(p/s)}`$. A union bound gives the common length lower bound. If one subtracts a local function vector instead, the remaining vector takes at least $`2^{\Omega(p/s)}`$ values on the same restriction. Its affine span therefore has dimension $`\Omega(p/s)`$. In particular a common linear subspace covering the residuals must cost at least that many dimensions.

Conversely record $`c_p`$ and checkpoints of the first $p$ prefixes at multiples of $s$. Within each gap start from the previous checkpoint and use at most $s$ table bits. For later fields use $`c_p`$ and the single raw group. These checkpoints suffice on the test, giving the matching $`O(p/s)`$ bound even by linear combinations of shared bits plus the local functions. At larger scales for $s$ the block argument would need a new restriction.

Pudlák and Vavřín, [1991, Theorem 1, p. 213](https://www.kurims.kyoto-u.ac.jp/EMIS/journals/CMUC/pdf/cmuc9102/pudlak.pdf#page=1), give exact ordinary entry rigidity of the triangular matrix. Our comparison allows each edited row to use all $b$ table bits and both permutations in each of $s$ groups. An entry budget of $`bs`$ per row would lose the interleaving gain. The argument here gives a covering statement for nonlinear local predictions. It makes no priority claim for the ordinary rigidity result.

## Direction matters

The [charged decoder test](../bit-short-fields/cost.md#what-if-every-printed-field-mixes-many-groups) composes verification with a cheap map **from** a local description **to** the supplied string. Here the cheap direction is reversed. The actual recoded verifier explicitly recovers the raw bits and applies the previous test, so that particular verifier also gives an inexpensive verifier on raw inputs by omitting its first stage. For an unrelated verifier of the recoded strings, the inverse by itself gives no such conversion. This is one reason a rank test, a sparse basis for decoding and a cheap expansion of the certificate are separate requirements.

For the matching longer construction with a logarithmic-depth sorting schedule, $`q=O(p\log^2p/\log\log p)`$. Each recovered pin has all its outgoing wires included in the old verifier's port count. The added ports account for forming those pins, including all uses of the shared last prefix. The total remains $`p\log^{O(1)}p`$. This particular change of variables is a **read** representation. The earlier signed construction uses a deterministic sequential prefix on raw fields. We are not claiming the transformed prefixes have the same one-step rule.
