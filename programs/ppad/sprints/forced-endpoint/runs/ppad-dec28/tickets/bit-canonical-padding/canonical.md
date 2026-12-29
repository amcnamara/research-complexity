# Conditional transfer to the canonical pair

## Interface and clocks

Use the canonical disjoint coNP pair of a total polynomially verified relation, with fixed polynomial answer length after padding, from [Pudlák, Definition 8 and Lemma 5.5](https://arxiv.org/pdf/1601.01487v2#page=26). The two sides are

```math
A_b(R)=\{(x,C):\ \forall v,\ R(x,v)\Rightarrow C(v)=b\},\quad b\in\{0,1\}.
```

Here $C$ is a supplied Boolean circuit. **One machine must handle all circuits.** Let $N$ count the entire pair, including wiring. We first take ordinary End-of-Line with the convention in [the agreement comparison](../bit-source-scope/agreement.md#removing-the-supplied-circuit) at `1d34fa95118387f96738a6686ea53b55c263fc2c`. Vertex width, circuit inputs and outputs are all explicit. Use a fixed witness padding of length $`|x|+1`$ for widths at most $`|x|`$, with a dummy witness on invalid relation instances.

We use the cited [locality-two transformation](../bit-source-scope/width.md) as a candidate premise. It preserves all endpoint labels, has linear vertex width in the number of explicit wires and gates, and a loose fourth-power construction clock for bounded fan-in, fixed-width gate indices. Here is the accounting at its input.

* Start with the weak source $`P(0)=0\ne S(0)`$. The legal answers satisfy $`P(S(v))\ne v`$ or both $`v\ne0`$ and $`S(P(v))\ne v`$. Put in all edges $`-v\to+v`$. Include $`+v\to-u`$ when $`S(v)=u\ne0`$ and $`P(u)=v`$. Use self proposals for missing sides. The reciprocal cross edges form a partial matching. The new zero is $-0$ and has a guaranteed first step.
* A missing forward match gives a sink $+v$. For $S(v)=0$, $`v\ne0`$ and $`P(S(v))=0`$, so this includes no spurious answer. A missing reverse match gives a source $-v$ for $`v\ne0`$. Together they represent exactly the legal answers, with both copies labelled $C(v)$ on padded names if both failures occur. The distinguished source uses label zero. Invalid relation instances use the label at the specified dummy witness. For those, an edge from $00$ to $01$ or $10$ realizes that label. Ill-typed pairs outside the pair convention can map to a fixed print.
* Only constantly many copies of the input circuits, linear routing and a single supplied readout are needed before applying the width transformation with that label. After the transformation, pad row fields to locality three. Enlarge to any $`n\ge c(N+1)`$ coordinates for a sufficiently large fixed integer $c$ using zero-function coordinates. The normalization can preserve the entire input injectively by reserving $N$ of the added successor rows to distinguish two unary zero records via their unused names. This is optional. All formulas below include this room. No simplification, witness choice or test for agreement is needed.

Denote the resulting core by $`X(x,C)`$. Construction by sequential scans has cost $`O((N+1)^4)`$ under the above explicit conventions. The set of labels of genuine endpoints other than the source agrees with the set of labels on all legal answers, even for mixed labels. The [loop product](blocks.md#domain-and-notation) preserves that full statement.

## Hypothesis for the typical-case implication

Fix $`0\lt\epsilon\lt1`$, a positive integer $`d\gt1/\epsilon`$, and the single schedule

```math
m=n^d,\qquad k=m-n,\qquad s=n .
```

Suppose a single deterministic bit computation on local prints has an all-input clock $`T(B)\le K(B+2)^b`$ for fixed $b,K$ with $`b\ge1`$. Require for every sufficiently large scheduled dimension the following two properties.

1. Its errors $`E_m`$ on the uniform set of **all distinct promised** locality-three prints have fraction at most $`2^{-\gamma m-m^\epsilon}`$.
2. For every side input of full length $N$ with $`c(N+1)\le n`$, the bad backgrounds of its dimension-$`n`$ normalized core satisfy the [structural hypothesis](list.md#structural-hypothesis) for fixed $w,a$, with $`M=m^a`$. There is no computational or uniform generation assumption on those certificates. It suffices that the same polynomial envelope holds across all cores and lengths.

These assumptions deliberately separate the global measure from the error shape on the image. In particular a measure only on a chosen wiring distribution, or a success guarantee on infinitely many lengths with no way to reach them, does not supply this premise.

## Consequence and explicit cost

The [price condition](list.md#quantitative-statement) holds since $`H_m(n,n)=9n\log_2 m+O(n)=o(m^\epsilon)`$. Use $`n=\max\{c(N+1),n_0\}`$ where $`n_0`$ is a single fixed integer past the hypotheses, structural estimates and field-size inequalities. This handles even short inputs by padding. Only the normalized cores at this selected split need the shape guarantee if the cutoff is specified in advance. No answer table or sequence of advice strings is used. The printer itself uses the indicated integer parameters only.

For each length the list gives $J$ product images with the same core and the same list of backgrounds for every $x,C$. On side $b_0$ every one of these products is promised with answer $`b_0`$. At least $`3J/4`$ ordinary outputs equal $`b_0`$, so their majority separates the pair. The computation has a time bound on mixed inputs as well. No choice of a clean index, shared witness across readouts, or recognition of the exceptional set is required. This is a closure implication conditional on the one uniform clock and its error properties.

With $`\lambda_m=\lceil\log_2(m+1)\rceil`$, the header, arities, names and tables cost

```math
N_m=m+1+2m(10+3\lambda_m)\quad\text{bits per product}.
```

The core positions copy arities and truth entries and widen names by leading zeros. A background uses three names offset by $n$, including immaterial arguments. All $`J N_m`$ bits are charged. For $`q=2^t`$ as in [the list construction](list.md#quantitative-statement), one may choose the first monic irreducible binary polynomial of degree $t$ by enumerating candidates and trying monic divisors of positive degree up to $`\lfloor t/2\rfloor`$. Existence is the ordinary finite field theorem. Even exhaustive testing costs $`O(q^{3/2}t^2)`$ bit operations. This deals with the representation issue in the [construction addendum](https://www.csc.kth.se/~johanh/almostindepadd.pdf#page=1). The degree $t$ is logarithmic in $m$, with constants depending on $w,a$. Per seed, successive powers, inner products, masks and writing cost $`O(mt^2+N_m)`$ by ordinary polynomial arithmetic. Converting the seed index to base six costs $`O(t^2+k)`$ with the zero digits included. Majority needs only a logarithmic counter.

Thus a uniform clock on the full descriptions, including every use of the assumed computation, is

```math
O\left((N+1)^4+q^{3/2}t^2+
q^2\big(mt^2+N_m+T(N_m)\big)\right). \qquad (1)
```

For $`\rho=1+a(1+2^w\log_2 w)`$, $`q=O_w(m^\rho)`$ since $`w^L\le(16M)^{2^w\log_2 w}`$. This gives, more loosely,

```math
O\left((N+1)^4+(N+1)^{d(2\rho+b)}
\log_2^{b+2}(N+2)\right).
```

In the affine case $w=1$ one has $`q=O(mM)`$. With arbitrary whole-table predicates $w=7$ the displayed polynomial is much larger. The claim is asymptotic. The fixed exponents and a sufficiently late starting threshold are existence parameters when none are supplied. There is no claim of learning a clock or a threshold from examples.

## Quantifiers and converse

* For any other **fixed** PPAD relation with an all-answers reduction $`(f,g)`$, use the canonical map $`(x,C)\mapsto(f(x),v\mapsto C(g(x,v)))`$. Its output circuit is uniformly obtained by unrolling the fixed clock and hardwiring $x$. Add the reduction time and use the whole new length in (1). The map preserves the promised side, since every target answer decodes correctly. The equality of label sets above is for the explicit End-of-Line embedding. An arbitrary search reduction need not be surjective on original answers.
* Conversely, a uniform separator of this canonical End-of-Line pair gives an exact polynomial-clock separator of the locality-three promise by the [reverse comparison](../bit-source-scope/agreement.md#removing-the-supplied-circuit). In unrestricted circuits turn isolated vertices into loops using both mutuality tests and supply the first-coordinate readout. The remaining legal answers are the old genuine endpoints. The resulting exact separator has empty error fibres. Thus against this structural class the typical-case existence statement is equivalent to canonical separability under the cited comparison.
* In particular if the pair is inseparable, then for every fixed clocked computation satisfying the fraction guarantee eventually, every fixed $w,a$ must fail the shape premise on some side images at arbitrarily large scheduled lengths. This is a conditional requirement on errors. The proof gives neither inseparability nor a way to derive the shape from running time.
