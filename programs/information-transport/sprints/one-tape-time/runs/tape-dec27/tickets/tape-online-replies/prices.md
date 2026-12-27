# What do equality and a positive catalogue cost?

ONLINE · Consequences of the [movement theorem](movement.md) · All logarithms binary

## Equality on an arbitrary split

Let a query ask whether two halves agree. Pair each coordinate with its counterpart. Let $r$ pairs be separated between the two parties. Put $`d=2^r`$. Each party checks the pairs lying entirely on its side, then reads its endpoints of separated pairs **in pair order**, regardless of which half supplied them. For a passing local check and label $i$, use the coordinate vector $`e_i\in\mathbb R^d`$. Use zero on failure. The two inner products required for equality and its negation are

```math
\langle u,v\rangle,\qquad
\langle (1,u),(1,-v)\rangle .
```

Thus equality has price exactly one, as a one entry occurs. Its complement costs at most two. This includes no separated pairs, all pairs separated, arbitrary interleaving and local failures on either or both sides. The same two bounds apply with the roles of the answers exchanged for a disequality oracle. Odd lengths can have any constant convention.

In particular the [movement bound](movement.md#movement-theorem) applies to either oracle for any polynomial cap. It also applies to tests of fixed binary affine subspaces and their translates. For $`D=a+L`$, use unit vectors indexed by the cosets of $L$ containing respectively $`(u,0)`$ and $`a+(0,v)`$ on a given split. These labels agree exactly on $D$. The same augmentation handles the negative.

### Exact comparison including local failures

Here are sharp prices, though the preceding constant bounds suffice. For a real matrix $C$ use [Lee, Shraibman and Špalek, Definition 8 and Theorem 9](https://www.cs.columbia.edu/~tl2383/dpt.pdf#page=7), also [Matoušek, Nikolov and Talwar, Theorem 2.4](https://arxiv.org/pdf/1408.1376#page=10). For probability vectors $p,q$ let $`D_p`$ denote the diagonal matrix of the square roots of $p$. Then

```math
\gamma_2(C)=\max_{p,q}\lVert D_p C D_q\rVert_* ,
\qquad (12)
```

where the nuclear norm is the sum of singular values. The objective is jointly concave in $p,q$. Indeed for strictly positive weights it is the infimum, over all factorizations $`C_{ij}=\langle a_i,b_j\rangle`$, of

```math
\frac12\left(\sum_i p_i\lVert a_i\rVert^2+\sum_j q_j\lVert b_j\rVert^2\right).
```

For the weighted matrix this follows by pairing with a contraction, applying Cauchy–Schwarz and taking the two factors given by square roots of the singular values. Positive weights permit undoing the scaling. Continuity gives concavity up to the boundary. Thus one can average over simultaneous row and column permutations preserving $C$, and over transposition when symmetric.

Delete duplicate rows and columns, which leaves the price unchanged by restriction and copying factors back. The complement has core $`J_d-I_d`$ on valid labels, plus one all-ones row if a row-side pair can fail, and one all-ones column if a column-side pair can fail. At their common entry the value is one. Every core label occurs with all local checks passing. Write $`b=1/d`$ and $`a=1-b`$.

* **Neither side can fail.** Uniform weights give the optimum $`2a`$, by the all-ones direction and its orthogonal complement. In particular the price approaches two even on an entirely separated split.
* **One side can fail.** Put mass $x$ on its valid labels and spread that mass uniformly. The other side is uniform on all labels. The contrast directions between labels contribute $`a\sqrt x`$. The remaining column in orthonormal constant coordinates has entries $`a\sqrt x,\sqrt{1-x}`$. Maximize $`a\sqrt x+\sqrt{1-(1-a^2)x}`$ on $`[0,1]`$. The optimum is $`1/\sqrt{1-a^2}`$ if $`a^2\le1/2`$, at $`x=a^2/(1-a^2)`$, and $`2a`$ otherwise.
* **Both sides can fail.** Put the same valid mass $x$ on each side by symmetry. The contrasts contribute $`ax`$. The remaining symmetric block is

```math
\begin{pmatrix}
a x&\sqrt{x(1-x)}\\[0pt]
\sqrt{x(1-x)}&1-x
\end{pmatrix}.
```

Its determinant is $`-bx(1-x)`$, so the full objective is $`ax+\sqrt{1+2bx-(4b-b^2)x^2}`$. For $`d\ge8`$ it is maximized at one, with value $`2a`$. Indeed the left derivative there is $`(1-5b+2b^2)/a\ge0`$. For $`d=1,2,4`$ the maximum is interior and equals

```math
\frac{a+2\sqrt{d+2}}{4-b}.
```

To see this, put $`h=4b-b^2`$. The radicand is $`4b/h-h(x-b/h)^2`$. Maximizing by Cauchy–Schwarz gives $`x=(b+2a\sqrt{b/(a^2+h)})/h`$, in the interval for these three cases. This includes $`d=1`$, where the mixed local case is an OR of two local failures with price $`2/\sqrt3`$. The only other source of repeated labels is duplication already accounted for.

These are deductions from (12). The bounded price is compatible with exponentially many distinct rows. An identity on $d$ labels already needs $d$ labels to preserve its answers against every possible other argument by a deterministic one-sided message.

## Counting positive words

At one length suppose there are $K$ words returning YES. Every split gives a zero-one matrix $C$ with $K$ ones. Uniformly over splits,

```math
\gamma_2(C)\le K^{1/4},\qquad
\gamma_2(J-C)\le1+K^{1/4}.
\qquad (13)
```

For a proof, use (12) and pair the weighted matrix with an arbitrary real contraction $V$ of the same shape. Let $`E=\{(i,j):C_{ij}=1\}`$ and $`w_{ij}=\sqrt{p_i q_j}`$. By weighted Cauchy–Schwarz,

```math
\left|\sum_E w_{ij} V_{ij}\right|^2
\le\left(\sum_E w_{ij}\right)\left(\sum_E w_{ij} V_{ij}^2\right)
\le\sqrt K .
```

The first sum is at most $`\sqrt K`$ since $`\sum_{ij}w_{ij}^2=1`$. The second is at most one by $`2w_{ij}\le p_i+q_j`$ and the row and column squared norms of a contraction. Maximizing over contractions gives the nuclear norm by singular value decomposition. The complement follows by the triangle inequality, or by adjoining a constant coordinate after balancing the two maximum norms. The empty catalogue gives constant replies.

Even without (12), label the rows with more than $`\sqrt K`$ ones heavy, for $`K\gt0`$. There are at most $`\sqrt K`$ heavy rows. Take row vectors $`(K^{-1/4} C_{i,*},0)`$ for light rows and $`(0,e_i)`$ for heavy rows, and column vectors $`(K^{1/4} e_j,C_{\mathrm{heavy},j})`$. This gives price at most $`\sqrt2 K^{1/4}`$.

The order of (13) is sharp using **only cardinality**. For $`d=2^r`$ take the binary character matrix $`H_{ij}=(-1)^{i\cdot j}`$ and $`C=(J+H)/2`$ on two $r$-bit halves. Here $`K=(d^2+d)/2`$ and $`HH^{\mathsf T}=dI`$. Use uniform weights and pair with $`H/\sqrt d`$ for $C$ or its negative for the complement. The respective lower bounds are $`(\sqrt d+1/\sqrt d)/2`$ and $`(\sqrt d-1/\sqrt d)/2`$. For arbitrarily sparse densities the same submatrix fits in longer words by fixing all extra bits to zero and declaring other words negative. For any larger specified $K$ one may reserve a square of power-of-two side comparable to $`\sqrt K`$ and place extra ones outside that square if the ambient space is large enough. These examples impose no lower bound on the norm of a particular circuit-size test.

## What is actually paid?

* The [explicit emitter](../tape-online-mask/tables.md#head-moves-for-an-explicit-encoder) at `1bf3bfb56edb6797f34d62b24c02155bc8231bd6` fixes a **single** selected good output word, once per run, and logs the monotone output cursor. It can use the size of the attained positive image. That proof gives a cheaper cursor count in some short-output regimes. Adaptive erased calls can restart arbitrarily often. A catalogue restricted to attained words has no guarantee on newly mixed words.
* The [positive-suboracle argument](../tape-scale-queries/polarity.md#positive-turing-reductions) at `e5c3c1fbbb425c9c9680c17c0b348546336f9c27` uses monotonicity in the entire oracle set to keep distinct actual positive words on a path. General adaptive use can change the subsequent word when a reply changes. The [packet projection method](../tape-scale-queries/queries.md#what-crosses-a-visit-boundary) handles either answer, charging local compatibility with the positive catalogue. Our [history identity](visits.md#exact-form-of-a-class) retains a full predicate per named submission and allows both answers with no monotonicity hypothesis. Applying (13) charges the **available** catalogue at that length even for NO. Local submissions need no catalogue and an identical submission repeated across several junctions as one pending word is charged once. Separate submissions may each cost, even if the resulting words agree on the donors.

Consequently polynomial positive counts suffice for (8). More generally, a small sum of $`1+\tfrac14\log\max(1,K_i)`$ over named submissions at the selected cut suffices by the [variable-price estimate](movement.md#finite-bound-and-price). For half equality the available count is exponential in half the word length but its true prices stay constant.

## Where hidden guesses break the charge

The first deterministic step in [the history proof](visits.md#exact-form-of-a-class) is the uniqueness of the fragments for a fixed record and one projection. Replacing these functions by **sets** of possible fragments can make a price-one predicate represent an arbitrary relation. For a zero-one matrix $C$ with $d$ rows, let row $i$ allow the singleton label $`\{i\}`$ and column $j$ allow all labels $`\{i:C_{ij}=1\}`$. There exists an equal choice of labels precisely on the support of $C$. Take the character example above. All successful choices use equality, yet the existential relation has unbounded price. Choosing one successful pair separately for each accepted input can still make one side's label depend on the other input.

This is a failure of the proposed inference on abstract records. It makes no claim about realizing arbitrary label sets at small physical cost. In particular the [guessed-circuit check](../../../../../../LITERATURE.md) need not supply a unique private history for one projection. Fixing the guess would require paying for the choices or proving a new compatibility bound. In contrast the signed fresh-coin statement fixes independent stacks with the correct marginal law and averages, without selecting a successful stack separately on each input.

## Finite checks

Run `python3 -B prices.py` here. [The audit](prices.py) checks all 1,118,481 word and split pairs for half lengths zero through five, covering 1,365 splits. It verifies the two inner products and the complete patterns of valid and failed labels. In the 15 distinct size and failure cases it checks the reduced formulas, using a numerical grid of 4,097 values for each one-variable case as a sanity check. It also checks character orthogonality and the two sparse lower-bound pairings through side 64 and the coset labels on all 128 partitions of seven bits for one affine translate of an eight-element space. These tests do not prove (12), the symmetry reduction, or the generic asymptotic claims.
