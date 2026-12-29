# A rank bound for the full single-violation calculus

**Candidate theorem.** For the fixed switched count chain the minimum joint affine rank permitting polynomial absolute real mass on original terms is $`\Theta(n/\log\log n)`$. This includes all count errors of two and every final comparison error. If all helper readings in a charged proof count and gates have bounded arity, the corresponding minimum is $`\Theta(n\log n/\log\log n)`$. There is no assumption that any step has odd discrepancy.

Use the [original model](linear.md) and the earlier [charging rules](../bit-affine-budget/batches.md#model-and-dimensions). The first threshold concerns the span across original terms on consistent assignments. It holds under substitution, and under charging with no rank requirement on error terms. For the second threshold all read helper names in both kinds of terms must evaluate to affine bits, including the parents and outputs of charged gates. In each case the family of proofs may use any fixed polynomial mass bound, with constants in the lower estimate depending on that polynomial.

## Finite form

Let $A$ count the mass of original terms. Fix integers $`t\ge1`$ and $N$ as in [the window construction](fold.md), with $`t\le q`$, $`q=\lfloor N/(64\cdot4097\cdot8)\rfloor`$ at the smaller parameter. Use $W$ from (10). For an original lifted character mask $u$ let $S(u)$ be the set of physical raw sites where at least one bit is used and $`s(u)=|S(u)|`$. Given the common space $U$ on original terms set

```math
V=\mathop{\mathrm{span}}\nolimits\{u\in U:s(u)\le2t\},
\qquad J=\bigcup_{v\in V} S(v).
```

Take this span on the **physical lifted inputs before any substitution into the smaller chain**. We prove

```math
A\lt 2^t/4\quad\Longrightarrow\quad
|J|\gt(q-t)W . \qquad (11)
```

More precisely, under this mass hypothesis at least one of the first $`N+1`$ physical links has more than $`q-t`$ sites of $J$ in **each** of its $W$ disjoint windows. A basis drawn from the short masks defining $V$ gives $`|J|\le 2tr`$ for $`r=\dim U`$. This computation counts the union once, regardless of the influence of any site.

## One functional for all terms

Suppose instead that in every required link some window meets $J$ in at most $`q-t`$ sites. Fix one such window per link. Draw the entire logical chain using the signed law $`\lambda`$ of [the activity lemma](activities.md). Map it to the physical raw variables by [the folded substitution](fold.md). Given these values, choose independent uniform two-bit lifts at **every physical site**, even for constants and for multiple copies of the same logical bit. This defines a normalized signed functional $`\rho`$ on the original lifted input cube.

Define $`\nu`$ on its Walsh basis by keeping the value of $`\rho(\chi_w)`$ if there is $`v\in V`$ with $`s(w+v)\le t`$, and using zero otherwise. Extend linearly. In particular $`\nu(1)=1`$. This cutoff is made in the original coordinates. Equalities at repeated raw sites must not cause distinct single lifted bits to cancel.

**Uniform bound on retained moments.** A mask with a singleton at any physical pair has zero value by the independent lifts. Otherwise write a retained mask as $`w=v+e`$ with $`v\in V`$ and $`s(e)\le t`$. It is a sign on raw coordinates. On the chosen window in each link it touches at most $`(q-t)+t=q`$ sites. Consequently its substitution uses at most $q$ logical wire signs in each logical link, and arbitrary activity signs from anywhere, up to a global sign. By (7) its magnitude is at most four. This applies even if the raw support outside the windows is very large.

**Original term.** Write $C$ for the ordinary lifted cube including a complete failed clause pattern, fixing at least one bit at $b$ distinct sites. We bound $`\nu(C\chi_u)`$ for every $`u\in U`$. Only the following cases occur.

* For $`b\le t`$ and $`u\in V`$, the entire Fourier support of this product is retained. Evaluate under $`\rho`$. At an untouched pair the lifted average is zero, one or a raw sign. At a partially fixed pair the result is a signed constant or raw sign times one half. Fixing both bits gives a raw literal times a signed half. The complete forbidden pattern is preserved. The part from $u$ uses at most $`q-t`$ sites per window. Allow at most $t$ additional observations per logical link for the ordinary cube, including target activity literals from outside the window. All remaining exterior signs are activity signs or constants and cost nothing in (7). If the failed pattern is impossible on the support, the product vanishes. Otherwise the exit property of the substitution fixes a logical comparison mismatch. Select one such mismatch using the specified pattern. Its two values are fixed by literals or constants even after multiplying by the character. Thus the absolute value is at most $`4\cdot2^{-90D}`$.
* For $`b\le t`$ and $`u\notin V`$, a retained frequency would imply $`s(u+v)\le2t`$ for some $`v\in V`$. This places $`u+v`$, and therefore $u$, in $V$. The value is zero.
* For $`b\gt t`$, at most a fraction $`2^{-b}`$ of the translated cube's Fourier support can use only full pairs. Each touched site imposes one independent parity equation on that support. Its coefficients have equal magnitude and total absolute value one. Thus the price is at most $`4\cdot2^{-b}`$.

A conjunction of affine readings expands into characters from $U$ with total absolute coefficient at most one by multiplication of half-sums and half-differences. Every original term therefore has price at most $`4\cdot2^{-t}`$. This estimate uses signed mass and permits arbitrary literal refinements. Apply $`\nu`$ to the one identity. This proves the window assertion and (11).

## Counting gate errors too

For the stronger convention use [local realizability (4)–(5)](../bit-affine-budget/charges.md) at `dd572bdce07315beb6c7348fbb1bd0ec35ca42d5`. Here is the needed implication. If every charged gate has at most $a$ direct original inputs, retain only the original coordinates in the supports of weight-at-most-$a$ vectors in the joint row space of **all** helper readings. Their union $I$ has size at most $`a r_{\rm all}`$ by taking a basis of these vectors. Set the helpers to their evaluated values at the original input truncated to $I$.

For each charged gate separately, this gives a correct row even with the actual direct inputs. Indeed the linear observations common to the gate's direct input projection and the whole helper map are supported on $I$. They agree on the truncated and actual inputs. The difference of the inputs is therefore in the sum of the two kernels, giving a consistent witness for that entire row. All gate parents and the output used in the row count in the helper map if they are helper names. Arbitrary refinements of that wrong row vanish. Correctness on the full augmented cube now leaves a sum of original terms of mass at most $A$, with affine readings supported on $I$.

Apply (11) to this new representation. Its short span uses at most $`|I|`$ physical sites, since the count of sites is at most the count of coordinates. Hence under the same mass hypothesis,

```math
2tr\gt(q-t)W\quad\text{in the original reading model},
\qquad
a r_{\rm all}\gt(q-t)W\quad\text{when all charged readings count}. \qquad (12)
```

The second application uses the support conclusion directly. Replacing the truncated readings by truth tables would lose this factor of $t$.

## Scales and matching upper bounds

Choose $N$ the smallest power of two at least $`2^{24}t`$. Then $`q-t\ge N/2^{22}`$ and $`h=\log_2 N+14`$. For any fixed $`0\lt\varepsilon\lt1`$, all sufficiently large $n$ and $`1\le t\le n^{1-\varepsilon}`$, we have $`4096N\le n`$ and $`m\ge h`$. Thus $`\lfloor m/h\rfloor\ge m/(2h)`$. From (10) and (12), when $`A\lt2^t/4`$,

```math
r=\Omega\!\left(\frac{n\log n}{t\log(t+2)}\right),\qquad
a r_{\rm all}=\Omega\!\left(\frac{n\log n}{\log(t+2)}\right). \qquad (13)
```

For polynomial mass take $t$ a sufficiently large constant times $`\log_2 n`$, rounded up. The [batched upper construction](../bit-affine-budget/batches.md) gives both matching orders with binary XORs, even paying the gate errors. It uses one helper per original term and $`O(n\log n/\log\log n)`$ definitions and input incidences at logarithmic depth. In the unextended model all wire and activity bits were already paid for in the indexed input length $`\Theta(n^2\log^2 n)`$. Polynomial in that length is polynomial in $n$.

More generally for $`\log_2 n\le b\le n^{1-\varepsilon}`$ and mass $`2^{O(b)}`$, take $`t=\Theta(b)`$ large enough in (13), decreasing $`\varepsilon`$ if needed. The upper construction groups $`2^{\lfloor\log_2 b\rfloor}`$ positions over $`\lfloor\log_2 b\rfloor`$ directions, costing $`O(n\log n)2^{O(b)}`$ in signed units. Formula (1) of that construction gives the orders in (13) with $b$ replacing $t$. This matches the [earlier odd-class tradeoff](../bit-affine-budget/result.md#how-the-rank-changes-with-the-mass-budget) in this range. We make no claim here about the sharper linear-mass regime below it.
