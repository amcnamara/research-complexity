# A product price for the actual binary completion

**TENSOR · bit-linear-bank · sharing · candidate.** Work on the [selectable-path family](../bit-shared-transcripts/routing.md#masks-that-select-comparisons-after-any-cut) at `7a930354fed7352b06bd7f8dafb15929da95c900`. This family has an ordinary linear-size circuit for the single bit. For any exact representation, follow the history of the all-zero parameter input and cut its leaf tree. Use any $k$ data sites on either side. At trit depth $t$ and bond $D$, if the joint computation on that history uses $p$ products of two ternary linear forms with free final affine recombination, then

```math
k\le \log_2 D+(4+\log_2 3)t
       +2H_2(1/3)p+O\left(\sqrt{p(t+1)}+1\right).
```

Here $`H_2`$ is binary entropy. The preprocessing can have **arbitrary depth and wire count**. The sharper price below counts a square or an already separated product only once in place of two directional terms. Unlimited sharing between trits, nonlinear cancellations in the completed scalar and different physical designs on different histories are allowed.

In particular $`k=\lfloor r/3\rfloor`$ is available for $r$ data bits. When $`t=o(r)`$ and $D$ is polynomial in the full print length, one needs at least $`(1/(2H_2(1/3))-o(1))k`$ products, about $`0.5445k`$. For squares alone one needs at least $`(1/H_2(1/3)-o(1))k`$, about $`1.089k`$. These are **linear** lower bounds. They refute budgets below explicit constants. They permit a larger linear budget. The result is stronger in terms of decompositions of the actual mixed dependencies, which may be much cheaper than the presented bank.

## Model and order of choices

Vertices have length $m$, the first bit is colour, the source is zero and the input describes successor and predecessor truth tables on two sorted names per coordinate. The entire length $`N=2m(2\lceil\log_2 m\rceil+4)`$ includes all names. The [control conventions](../../../../../../CONTROL.md) require correctness on the common colour of the other endpoints and impose nothing on mixed answers. The fixed wiring here has $`r=\Theta(m)`$ data and $`O(r)`$ mask bits. Each parameter occurs once in one table. All assignments within this family are promised.

* A controller may inspect the fixed wiring. Only the preceding complete trits determine the next pair sum, stopping and the tree at that history. No gate labels are provided to the controller. It may be nonuniform, deterministic and adaptive, with exact output. A history carries at most $`\lceil t\log_2 3\rceil`$ bits of response information in a fixed-length index. Unrolling could cost up to $`(3^t-1)/2`$ probe nodes and $`3^t`$ leaves. We use just one path.
* On this path the responses are ternary affine combinations of input bits and a joint collection of $p$ products, each of two affine forms over $`\mathbb F_3`$. This includes products assembled from shared linear computations with arbitrary fan-out, reorderings and specializations to the earlier responses. Use a separate row of output coefficients for each complete trit. The calculation must give the prescribed fixed trits on the parameter cube, or at least have exactly the same common accepting locus after subtracting the chosen responses. We may use the latter quadratic equations instead. The claim applies whenever the path has such a joint implementation. No extension from a program on a smaller promise to quadratic equations is assumed.
* Count preprocessing wires $W$ at their receiving gates, with each distinct computation shared across all uses. The products have $`2p`$ incoming wires if listed separately. A direct description of these stages takes $`O((W+p+r)\log(W+p+r+2))`$ bits with ternary coefficients. The free mixing of all earlier values can take $`O(t(W+p+r+1))`$ trits to list and that many operations by direct evaluation. A fixed quadratic form is a sum of pair tables on these prints. The argument grants even an expensive expansion into pair tables without charging each occurrence. It holds for any $W$, in particular $`W=O(r)`$.
* Each leaf chooses any binary tree on the raw positions with tensors over $`\mathbb F_2`$. For a sum on the same tree charge the sum of bonds per edge. Let $D$ upper-bound these costs. A single dense tree can be listed in $`O(ND^3+N\log(ND))`$ bits. Each cut factors the scalar with width at most $D$. The completion is arbitrary outside the reached promised entries.

Follow the all-zero parameter history of length $`\ell\le t`$. Its chosen tree contains an edge with at least $`r/3`$ data bits per side, by descending toward a heaviest child until at most $`2r/3`$ remain. The following argument works at **every** edge and every choice of two opposite sets of size $k$.

### What the print permits us to pin

Recall the construction. A fixed linear-edge superconcentrator takes data $`x_i`$ at the inputs. At each later vertex OR the incoming values, each ANDed with its edge enable. The bit requires each tested output to equal the data bit with the same index. Edge enables and test switches are literal parameters. The [clock compilation](../bit-shared-transcripts/routing.md#compiling-this-circuit-into-the-print) releases the two operands of each binary gate together, uses a guarded prefix clock with the predecessor masking future stages, and puts the final answer in the first coordinate. Mutual edges form just the path from zero to the computed bit. This use of the earlier candidate needs its wiring and mutual-edge proof, not its circuit lower bounds.

Link the chosen left inputs to the outputs indexed by the chosen right sites by vertex-disjoint paths in some order. Tie all enables and the test along each path to its own bit $`z_i`$. Pin unused parameters to zero. Write $x,y$ for the two $k$-bit words in path order. Then the required answer is equality on positions with $`z_i=1`$. The representation does not choose these pins. Both agreement and disagreement are legal. Subtract the observed trits from the frozen sums, calling the resulting vector $`Q(z,x,y)`$. Membership in the history is $`Q=0`$ by induction on the prior answers. Even if many parameters are tied, the degree is at most two.

There is a mask of maximum weight admitting a reached diagonal $`(w,w)`$, since all zero works. Vary both copies together at its active positions and vary just the mask at inactive positions. The ternary indicator $`\prod_{j=1}^{\ell}(1-Q_j^2)`$ on these $k$ Boolean variables is nonzero and of degree at most $`4\ell`$. A top-degree monomial after multilinearization keeps its coefficient under every assignment outside it. Thus there are at least $`2^{k-4\ell}`$ surviving inputs. All keep the mask by maximality. This is [the earlier support argument](../bit-ternary-tests/proof.md#the-heavy-mask-survives) at `a34a57f52c2a23aeea7aa1a7c23c9fe5da57fadd`.

Take the resulting diagonal index set $X$, with inactive data pinned equal and masks fixed on both sides. For every completion $R$ on $`X\times X`$ we have

```math
|X|\ge 2^{k-4\ell},\qquad
Q(x,x)=0,\qquad
Q(x,y)=0\ \Longrightarrow\ R(x,y)=[x=y],\qquad
\mathrm{rank}_2(R)\le D .
```

In this display $R$ is the actual leaf scalar, including its chosen values off the history. Equivalently, the lower bounds below hold for any filling, taking $D$ to bound its rank. The mixed matrices on all $k$ data sites are independent of the mask since the total degree is two. We can count them before dropping the inactive rows and columns.

## A common weight on all frequencies

Use $`\mathbb F_4=\mathbb F_2[\omega]/(\omega^2+\omega+1)`$ and $`\chi(a)=\omega^a`$ for ternary $a$. For any weight matrix $G$ over this field with unit diagonal put

```math
P_\lambda(x,y)=G(x,y)\chi\bigl(\lambda\cdot Q(x,y)\bigr),\qquad
\lambda\in\mathbb F_3^\ell .
```

For every subset $`X'\subseteq X`$, restricting all matrices to its square,

```math
|X'|\le D\sum_\lambda\mathrm{rank}_4(P_\lambda).
\qquad (1)
```

Indeed the sum of the characters is one when the trits vanish, because $`3^\ell`$ is odd. Otherwise the sum is zero by translation by a frequency giving a nontrivial phase. Multiplying the sum entrywise by $R$ therefore gives the identity. The binary factorization of $R$ still works in characteristic two. For each frequency distribute the products of the two factorizations and sum over frequencies. This proves (1). The common weight may depend arbitrarily on both words. It must be the same at every frequency.

[Phase.lean](Phase.lean) proves `phaseBound` for a finite frequency group, an additive character for each pair of indices, a normalized weight, frequency-dependent factorizations and correctness just on trivial characters. The rank argument uses all reached zeros together. It does not seek an identity **submatrix** of reached entries.

### Rank distance from an arbitrary centre

Split $Q$ into row-only, column-only and mixed parts. Write $`B_\lambda`$ for the ternary matrix of the mixed part of $`\lambda\cdot Q`$. A weight $`\chi(-x^\top Z(y-x))`$ with arbitrary $`k\times k`$ matrix $Z$ gives

```math
2^{k-4\ell}\le D\sum_\lambda 3^{\mathrm{rank}_3(B_\lambda-Z)} .
\qquad (2)
```

After taking out row and column scalings there are at most as many different rows as values of $`x^\top(B_\lambda-Z)`$. In particular the least possible maximum rank distance from a common centre must satisfy

```math
\min_Z\max_\lambda\mathrm{rank}_3(B_\lambda-Z)
\ge \frac{k-4\ell-\log_2 D}{\log_2 3}-\ell .
```

The estimate must hold at every allowed pair of opposite sets. Permuting the pairing only permutes columns, so the distance test does not require knowledge of the chosen linkage. All coefficients here are after cancellation, independent of the circuit that realizes them.

## A smaller charge by nonlinear translations

More generally take **any** decomposition of the mixed matrices

```math
B_\lambda=M_\lambda+\sum_{i=1}^a \alpha_i(\lambda)u_i v_i^\top .
```

Here $`u_i,v_i\in\mathbb F_3^k`$ are fixed and the coefficients may depend arbitrarily on the frequency. The residual $`M_\lambda`$ and a common centre $Z$ may be chosen after the cut. For $`a>0`$ put

```math
\delta=\sqrt{\frac{\ell\ln 3+\ln 2}{2a}},\qquad
b=\min(1/2,1/3+\delta).
```

We have the simultaneous price

```math
2^{k-4\ell-1}
 \le D\,2^{a H_2(b)}\sum_\lambda 3^{\mathrm{rank}_3(M_\lambda-Z)}.
\qquad (3)
```

Here is the proof. Write $`w_i(x)=x^\top u_i`$. Add to the exponent of the weight used in (2) the expression

```math
\sum_{i=1}^a (w_i(x)+s_i)^2 v_i^\top(y-x)
```

for a fixed vector of trits $s$. This preserves the unit diagonal. Ignoring a row factor, the coefficient of $`v_i^\top y`$ from the corresponding rank-one term and its weight is

```math
(w_i+s_i)^2+\alpha_i w_i
 = (w_i+s_i+\alpha_i/2)^2-\alpha_i s_i-(\alpha_i/2)^2 .
```

The last two terms give just a column scaling at fixed frequency. Each square is zero or one. Choose the $`s_i`$ independently uniformly. At fixed $`x,\lambda`$ the number of zero squares is binomial with parameters $`a,1/3`$. If $`b\lt1/2`$, the probability it exceeds $`ab`$ is at most $`\exp(-2a\delta^2)=1/(2\cdot3^\ell)`$. Union bound over frequencies and average over rows. There is **one** translation keeping at least half the rows good at every frequency. Restrict to their indices on both sides.

At a fixed frequency the number of distinct square strings on these rows is at most $`\sum_{j\le ab}\binom aj\le2^{aH_2(b)}`$, by weighting subsets at probability $b$. When $`b=1/2`$ simply use all rows and the bound $`2^a`$. The residual part gives at most $`3^{\mathrm{rank}_3(M_\lambda-Z)}`$ additional row types per string, up to scalings. Apply (1) on the retained square to obtain (3).

Since $`H_2`$ is concave with slope one at $`1/3`$, the entropy exponent is at most $`aH_2(1/3)+\sqrt{a(\ell\ln3+\ln2)/2}`$. If $`a=0`$, use (2). One can charge an additional $`(\log_2 3)\rho`$ bits in the exponent when the centred residuals all have rank at most $`\rho`$. This handles dense aggregates even when the union of their supports is large. Neither the ambient rank of the full matrix of all labels nor the number of times a coefficient occurs in a listing is used.

### Interpreting one physical product

A physical product of two affine forms has left and right linear parts $`u,v`$ in its first operand and $`u',v'`$ in its second. If its vector of final coefficients is $c$, its mixed contribution is

```math
(\lambda\cdot c)\bigl(u(v')^\top+u'v^\top\bigr).
```

Use one or two terms according to the rank of the matrix in parentheses, dropping rank zero. This is the only charge to this product and is independent of the number of trits that reuse it. A square gives rank at most one, as does multiplying a purely left by a purely right form. Reconverging paths and addition cancellations can first be combined exactly. With no residual, $`a\le2p`$ in (3) proves the opening result. In particular for the **minimum** number $a$ in a zero-residual decomposition one needs

```math
a\ge (1/H_2(1/3)-o(1))k
```

at $`t=o(k)`$ and polynomial bond for $`k=\Theta(r)`$. If $a$ exceeds a fixed large multiple of $k$ this conclusion is already true. Otherwise the error term is $`o(k)`$. This is a necessary tensor rank bound for the mixed response tensor itself when $`\alpha_i`$ are linear in the frequency. The proof allows even arbitrary $`\alpha_i`$.

On the prefix prints one can apply exactly the same analysis after choosing crossing consecutive pairs from [the prefix orders](../bit-shared-transcripts/proof.md#orders-that-work-for-every-tree), giving $`k\ge r/576`$ by taking one pair per group. The mask survival step ensures inactive pairs agree, so the first disagreement violates an active prefix. On the [masked graph](../bit-ternary-tests/proof.md#a-fixed-graph-and-an-adaptive-cut) use any crossing matching. Both copies of an active mask are pinned consistently before using (1).

## Comparison and scope

[The previous product-of-ranks argument](../bit-shared-transcripts/dense.md#charge-the-forced-zeros-together) chose a special binary filter on a one-hot product. Here the sum over characters in an extension of the binary field applies to arbitrary trits and the translation is free because it preserves the diagonal. The Hadamard product estimate is classical, see [Lubetzky and Stav, Claim 2.5](https://arxiv.org/pdf/0806.1919v1#page=9). The exponent $`H_2(1/3)=\log_2 3-2/3`$ corresponds to the base $`3/2^{2/3}`$ in the small-field Kakeya bound of [Kopparty, Lev, Saraf and Sudan, Theorem 8](https://arxiv.org/pdf/1003.3736#page=5). Their result concerns lines with a common scalar parameter in every coordinate. Here the $`\alpha_i(\lambda)`$ can differ at every position and we pay for simultaneous success over $`3^\ell`$ patterns. The random translation proof is given above in full.

The character argument requires neither an ordinary separator to reveal intermediate labels nor any correctness test on its mixed answers. In particular an ordinary circuit can compute the bit of the selectable-path print by forward propagation through the fixed network, in linear size. No step assigns trits to an arbitrary Boolean separator. The unrestricted implication from such circuits to low bond with a larger linear product budget remains open.

The axiom report for `phaseBound` lists only `propext`, `Classical.choice` and `Quot.sound`. The character instance over four elements, scalar extension, graph and mask hypotheses, the construction and count of frequency factors and asymptotic estimates are hand arguments. With [the pinned toolchain](rectangles.md#formal-scope), replay from the checkout root.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-linear-bank
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Phase.lean")
```
