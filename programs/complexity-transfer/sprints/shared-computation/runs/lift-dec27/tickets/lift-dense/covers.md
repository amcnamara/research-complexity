# Can graph covers amplify the binary matching deficit?

For a bipartite graph with $m$ edges write $b$ for matching size minus binary biadjacency rank. The [unrestricted physical question](proof.md) asks whether $`bg/m`$ stays bounded at girth $g$. A natural attempt to make it grow is to increase girth in covers while keeping $`b/m`$ large. We give an exact one-step test, an example passing it and a quantitative restriction on random cyclic covers. These concern the **whole lifted matrix**. Its subgraphs can have larger deficits.

## Two sheets

First take a square biadjacency $A$ of order $s$ with a perfect matching, so $`b=\dim\ker A`$. Choose a binary label on each edge and cross the two sheets exactly on labels one. Let $C$ equal the edge labels on the support of $A$ and zero elsewhere. Pair the two kernels by

```math
B_C(x,y)=x^{\mathsf T}Cy,\qquad x\in\ker A^{\mathsf T},\quad y\in\ker A.
```

Then

```math
b_{\rm lift}=2b-\mathrm{rank}\,B_C. \qquad (1)
```

Indeed the two sheets lift the matching. Write a right-kernel word on the lift as $`(u,u+y)`$. The equations reduce to $`Ay=0`$ and $`Au=Cy`$. A solution for $u$ exists exactly when $y$ is in the right radical of the pairing. Its space of choices is then a translate of $`\ker A`$. This proves (1).

In particular the full doubling condition is orthogonality of the label vector to

```math
W=\mathrm{span}\{(x_i y_j)_{ij\in E}:x\in\ker A^{\mathsf T},\ y\in\ker A\}.
```

This lies in the binary cycle space by the two kernel equations. To increase girth, the label sum on **every** shortest cycle must be odd. This is also sufficient since a cycle of the old girth projects to a nonbacktracking closed walk of that length and hence to a shortest cycle. Thus doubling and increasing girth are compatible exactly when no odd sum of shortest cycles lies in $W$. Indeed the intended linear functional on their images modulo $W$ takes the value one on each and is well-defined by that condition. If $W$ is the full cycle space, any doubling lift consists of two disjoint old graphs. One can zero the labels along a spanning forest by switching sheets at vertices and the fundamental cycles force all remaining labels zero.

The [finite check](covers.py) takes one representative per labeling modulo sheet changes. It computes shortest cycles, ranks of actual lifted matrices and the form in (1) for all representatives. The first four cases have the following data. The last two columns count representatives.

| Graph | $g$ | Shortest cycles | $b$ | Cycle dimension | $`\dim W`$ | Doubling | Increased girth |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Six-cycle | 6 | 1 | 1 | 1 | 1 | 1 | 1 |
| $`K_{3,3}`$ | 4 | 9 | 2 | 4 | 4 | 1 | 0 |
| Fano incidence | 6 | 28 | 3 | 8 | 8 | 1 | 0 |
| [Pairs and partitions](graphs.md#a-failed-cycle-count) | 8 | 90 | 5 | 16 | 16 | 1 | 0 |

No representative in these examples does both.

## A lift that passes both tests

Take $s$ a positive multiple of 60. On both sides use indices modulo $s$. Row $i$ meets columns $`i,i+1,i+4`$. A kernel word satisfies $`y_{i+4}=y_i+y_{i+1}`$. All such sequences have period dividing 15, since $`X^4+X+1`$ divides $`X^{15}+1`$ over the binary field. Thus there are four freely chosen initial bits, $`b=4`$, and left-kernel words are also periodic by reversing indices.

Label the edges of offset four by the parity of their row index. All other labels are zero. The labeling paired with any kernel product vanishes. Indeed the summand has period dividing 30 and the number of periods is even. Hence the lift doubles $b$.

There are no four-cycles since the six ordered nonzero differences of offsets are distinct. In a six-cycle, the triples of offsets traversed in opposite directions have equal integer sums, since the sums are between zero and twelve. Such a sum determines the number of fours and then the number of ones. Consecutive offsets cannot be equal. A repeated offset in a triple would therefore occur at least four times on a cyclic list of length six with no neighbors equal. Hence both triples use all three offsets. Equal offsets have to be opposite on the list since the two occurrences have opposite parities in traversal order. The two offset-four edges are therefore based at rows differing by one, so the label sum is odd. Such cycles exist, for instance using offsets $`4,0,1,4,0,1`$ in traversal order from a row.

The lift is connected and has girth at least eight. In fact using $`0,1,0,1,0,1,4,1`$ in order gives an eight-cycle when started at a row where the offset-four label encountered is zero. The four row indices relative to the start are $`0,-1,-2,-3`$ and the four relative columns are $`0,-1,-2,1`$. Thus $`bg/m`$ gains a factor $`4/3`$ in one step. The starting ratio tends to zero as $s$ grows. This is no construction of unbounded ratios, and the periodic kernel proof does not iterate on the resulting graph.

## Random cyclic shifts on a matching

Now start with an arbitrary simple bipartite graph and a maximum matching of size $s$. Replace each vertex by $d$ groups of $q$ copies indexed cyclically. Each base edge becomes a bijection between its two fibers, matching the groups by a permutation and using any fixed cyclic shift in each group. The only random choices needed are independent uniform shifts $`a_i`$ modulo $q$ for the $s$ matching edges. Add $`a_i`$ to all shifts on that edge, with the **same** $`a_i`$ across its $d$ groups. This allows arbitrary fixed intermediate group permutations, including noncommuting ones.

Let $`\widehat b`$ be the lifted deficit and let $U$ be uniform on $`\{0,\ldots,q-1\}`$, using $`\gcd(q,0)=q`$. For all $`\theta\ge0`$,

```math
\begin{aligned}
\mathbb E\exp(\theta\widehat b)
&\le \left(\mathbb E\exp(\theta d\gcd(q,U))\right)^s,\\[0pt]
\mathbb E\widehat b
&\le ds\,\mathbb E\gcd(q,U)
=ds\sum_{k\mid q}\frac{\varphi(k)}k
\le ds\,\tau(q).
\end{aligned}
\qquad (2)
```

Here $`\varphi`$ is Euler's totient and $`\tau`$ counts divisors. In particular $`q=2^t`$ gives $`ds(1+t/2)`$. The second line follows by differentiating at zero and using $`\sum_{k\mid h}\varphi(k)=h`$.

The matching lifts and a vertex cover of size $s$ also lifts by the bipartite matching theorem, so the new matching size is $`sdq`$. Restricting to the matched fibers can only increase the deficit. Relabel within those fibers to make the matching blocks pure shifts by $`a_i`$. Thus it suffices to study a square block matrix with diagonal blocks given by these shifts and arbitrary fixed off-diagonal blocks of cyclic matrices.

### Accounting for repeated roots

Write $`q=hQ`$, $h$ odd and $`Q=2^t`$. Represent a cyclic shift as multiplication by $X$ on $`\mathbb F_2[X]/(X^q-1)`$. Over an algebraic closure $K$ this splits as a direct sum over the $h$ distinct $h$-th roots $`\zeta`$ of the rings

```math
K[z]/(z^Q),\qquad X=\zeta(1+z).
```

This is the Chinese remainder theorem applied to $`(X^h-1)^Q`$. Extending scalars preserves the rank. On each component the matrix is of size $`sd`$ over the indicated ring. The diagonal block for base matching edge $i$ is the scalar $`(\zeta(1+z))^{a_i}`$ times the identity of order $d$.

Lift the entries to formal series. Replace the diagonal scalar by

```math
u_{\zeta,i}=(\zeta(1+z))^{a_i}+z^Q T_i
```

using independent indeterminates $`T_1,\ldots,T_s`$ and the coefficient field $`K(T_1,\ldots,T_s)`$. This leaves the matrix modulo $`z^Q`$ unchanged after scalar extension. Let $`P_\zeta`$ be the determinant as a polynomial in the diagonal scalars. It has degree at most $d$ in each and coefficient one on the product of their $d$-th powers. In particular the determinant after substitution is nonzero, even for shifts making the unperturbed determinant vanish identically.

The component nullity over the coefficient field is at most the order in $z$ of this determinant. To see this, eliminate a nonzero entry of minimum order by row and column operations over the series ring. It divides all entries. Continue on the remaining square. The sum of the resulting diagonal orders is the determinant order. Modulo $`z^Q`$ a diagonal of order $l$ contributes $`\min(l,Q)`$ to nullity. This step uses the same cyclic matrix principle as [the rank formula in Section III, Theorem 1](https://arxiv.org/pdf/2508.07030#page=6). The perturbation allows a direct order bound without an invertibility assumption on the original matrix.

### One random variable

Fix the other shifts. For one root $`\zeta`$ consider a polynomial $P$ of degree $d$ in the current scalar with nonzero leading coefficient $c$. Its coefficients are formal series over a field independent of the current $T$. Write $`\nu`$ for order in $z$. We bound

```math
\nu(P((\zeta(1+z))^a+z^Q T))-\nu(c).
```

Initially remove the common power of $z$ from the coefficients. Its exponent is at most $`\nu(c)`$. To process each of the $Q$ digits in increasing order of powers of $z$, let $F$ be the current normalized polynomial, so $`\bar F`$ modulo $z$ is nonzero. Substitute $`b+zY`$ for its argument for the next digit $b$, then remove the common power of $z$ from the new coefficients. The removed exponent is at most the multiplicity of $b$ as a root of $`\bar F`$. Indeed if that multiplicity is $l$, the coefficient of $`Y^l`$ has order exactly $l$. The new reduction has degree at most the removed exponent because each coefficient of $`Y^j`$ is divisible by $`z^j`$ before normalization. After $Q$ digits the remaining argument is $T$ plus a series independent of $T$, so no further common order is gained.

Consequently at each depth $`1\le j\le Q`$, the nonnegative charges on possible prefixes of length $j$ sum to at most $d$, by the bound on the sum of root multiplicities at each parent. The displayed excess is at most the sum of the charges on the chosen prefixes. Prefixes of length $j$ partition the possible shifts into residue classes modulo

```math
L_{\zeta,j}=\mathrm{ord}(\zeta)\,2^{\lceil\log_2 j\rceil}.
```

Indeed equality of constant terms gives the first factor and for a nonzero positive exponent difference $w$, the first nonzero term of $`(1+z)^w-1`$ has degree the largest power of two dividing $w$. All these moduli divide $q$.

### Combining components and matching edges

At each root and depth regard its charges divided by $d$ as probabilities for choosing one residue class, using any leftover probability to select none. The sum of charges at a given shift is the expected value of $d$ times the number of selected classes containing it. Convexity bounds the exponential of the charge sum by the average exponential for these selections.

For any fixed selections, averaging this latter exponential over a uniform shift is maximized by choosing the **zero class at every place**. Indeed expand it as a product of factors $`1+(\exp(\theta d)-1){\bf1}_{\rm class}`$. All coefficients are nonnegative. Each simultaneous system of congruences has probability either zero or the reciprocal of the least common multiple of its moduli. Zero classes realize the latter simultaneously. At shift $a$ the number of zero classes containing it equals $`\gcd(q,a)`$. For $`a\ne0`$ there are $`\gcd(h,a)`$ roots with $`\zeta^a=1`$, each contributing the largest power of two dividing $a$ capped at $Q$. At zero all $q$ places contribute.

This bounds the exponential moment of the sum of order excesses over the roots by $`\mathbb E\exp(\theta d\gcd(q,U))`$ for one matching edge, uniformly in the others. Its leading coefficients are the determinant polynomials with that diagonal block removed. Repeat with those smaller polynomials. The product of top powers has coefficient one at every stage. This gives (2).

## Implications and verification

For a target girth $g$ and a sequence with $`g\tau(q)/q\to0`$, the lifted matrix has $`g\widehat b/(mdq)\to0`$ in probability by (2). The girth requirement can hold deterministically if the intermediate graph on groups already has girth at least $g$. No estimate conditioned on a rare large-girth outcome is assumed. The bound also applies to uniform regular covers by a finite group having a central cyclic subgroup of order $q$. Take its cosets as groups and condition on all edge labels modulo the central subgroup and all nonmatching labels. The independent residual shifts on the matching have exactly the required law. Exceptional deterministic labelings, general twofold towers and extraction of other subgraphs remain open.

For comparison, [Ma and Yang, Section III](https://arxiv.org/pdf/cs/0609117#page=3) iterate random twofold covers to study stopping sets. Equation (2) uses commuting cyclic shifts of prescribed order, which successive arbitrary twofold covers need not supply. For ordinary cyclic covers, passing to the polynomial matrix to compute the rank is standard. Our additional argument estimates random order increases simultaneously across all components even with only one random shift per matching block.

Replay [covers.py](covers.py) with the following command. In addition to the two-sheet checks above it confirms the periodic example for $`s=60,120`$ and tests $`s=30`$ where the deficit fails to double. For (2) it enumerates all matching shifts for three fixed matrices including one with two copies per group block, at $`q=2,3,4,6,8,12`$. It checks the mean and the exponential moment at $`\theta=\log 2`$ exactly. All general arguments in this file are hand proofs.

```sh
python3 -B programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-dense/covers.py
```
