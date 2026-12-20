# A short affine summary cannot absorb a strong residual of linear energy

DEPEND · Family 442 · j20-depend-tilt · 20 December 2026 · start `5303ff49a`. Uses [the energy argument](j20-depend-energy.md) `0b3f4b620`, [the substitution lemma](j20-depend-odd.md) `aa963e486` and [its independent check](j20-check-odd.md) `e1dcbf525`. Author extension. Independent review and literature priority open. No class obligation changes.

## Statement

Fix even $`d\ge4`$ and positive $`\alpha,b,C,C_1,a_0`$. Let $P$ be a positive law on $n$ visible bits with

```math
\log P(x)=B(x)+g(Y(x)),\qquad Y(x)=y(z)+\sum_{i=1}^r u_i(x_i). \qquad (1)
```

Here $`x_i`$ are disjoint letters of $d$ bits, $`r\ge\alpha n`$, and $z$ consists of all other bits. Take values of $Y$ in a real vector space of arbitrary finite dimension. The function $g$ is arbitrary, with no regularity or size bound. Identify letters with subsets of $`[d]`$ and require

```math
\sum_{t\subseteq[d]}(-1)^{d-|t|}u_i(t)=0 \quad\text{for every matched }i. \qquad (2)
```

This includes every affine map of the bits, and sums of features on proper subsets within each block. Let $B$ be multilinear of degree at most $d$, with coefficients $`T_A`$ on bit sets $A$. Assume

* The coefficient of each matched letter is at least $b$ in absolute value.
* The sum of $`T_A^2`$ over $d$-sets within the matched union that meet at least two letters is at most $`C_1n`$. In particular a linear bound on all top coefficients squared suffices.
* Only the **actual law** has to satisfy $`\sum_j\mathbb E_P|\partial_j\log P|\le Cn`$, where the derivative is the log odds at the sampled exterior. The two terms of (1) may cancel with arbitrarily large magnitudes.

For any mixture $Q$ of $K$ laws of log degree at most $`d-1`$ on the same visible bits,

```math
1-\mathrm{TV}(P,Q)\ge a_0\quad\Longrightarrow\quad \log K+H_P(Y)=\Omega_{d,\alpha,b,C,C_1,a_0}(n). \qquad (3)
```

The only hidden variable of the competitor is the mixture label. Allow all cross interactions, strengths and label probabilities. Sampling randomness, precision and computation are free. Limits of positive rivals follow by approximation with slack in $`a_0`$. The summary is a deterministic statistic of the target word. Its entropy enters the mathematical bound regardless of what the competitor observes. In particular **any affine tilt with joint range $`\exp(o(n))`$ preserves exponential mixture cost** at fixed positive overlap.

## Carrying unbounded offsets through the substitution lemma

We give the extension needed for (3). Recall the setting of [the substitution lemma](j20-depend-odd.md#substitution-lemma). Given an environment $Z$, there are $N$ free letters from a fixed finite alphabet consisting of a disjoint union of Boolean cubes. They have a positive conditional law, conditional entropy deficit $`o(N)`$ from the uniform product, and tight log ratios for overwriting a uniform letter. A polynomial of degree at most $h$ uses products of at most $h$ factors each affine on each piece of one letter. Coefficients can depend on the environment and the index. The lemma permits finitely many independent random thinnings with all masks and pins revealed. It identifies fields modulo vanishing **absolute** error in probability at a uniform index.

We may also have a deterministic record $Y$ with $`H(Y\mid Z)=o(N)`$ such that overwriting the queried letter $v$ by $w$ updates it using just $`Y,Z,i,v,w`$. No alternating condition is needed for this part. Preserve this record through thinnings, choosing the next size to dominate its conditional entropy. Replace the tightness hypothesis on each polynomial input field $`f_i`$ by

```math
f_i(X,Z)-c_i(Z,Y,X_i)\quad\text{is tight} . \qquad (4)
```

Offsets $`c_i`$ are arbitrary finite functions. We claim the same conclusion. For any fixed length all iterated substitutions are readable after suitable thinnings, and a word of alternating substitutions of total cost above $h$ gives zero in probability. A physical substitution $`R_t`$ sets the queried letter to $t$ in the full input. A virtual one $`V_t`$ evaluates a prediction from a common sublinear conditional entropy record and the queried letter with the displayed letter set to $t$. The cost of an alternating substitution is the dimension of the face being differenced. Ordinary substitutions cost zero.

Here are the changes to the [proof of the lemma](j20-depend-odd.md#reading-one-more-field).

1. Readability still means approximation to vanishing absolute error in probability. The physical comparison uses tightness of **true log ratios**, irrespective of field magnitude. The virtual comparison uses the probability of disagreement beyond each tolerance between two readouts, a bounded test. Joining their records and using the entropy deficit and Pinsker proves uniqueness as before. Thus linearity and both identities $`R_tV_t f=R_t f`$ and $`V_t R_t f=V_t f`$ hold. Recorded fields are still fixed by $`V_t`$. They need not be tight.
2. A physical substitution sends an offset to another offset of (4) by the update rule. A virtual substitution simply changes its displayed letter, since $Y$ can be included in the common record. The tight remainder stays tight in either case. For a virtual substitution subtract the offset from the prediction before substituting, then use the letter comparison against a bounded tail indicator. Consequently every expression already constructed has (4).
3. In the degree induction let $`a_i`$ be the next field to read, obtained by a word on the initial polynomial. Use the information selection (7) of the parent on the **tight remainder** $`a_i-c_i(Z,Y,X_i)`$ at this stage. Choose a shared set $L$ after the initial independent pins. Draw two words with the same letters in $L$ and conditionally independent exteriors. The difference of the two initial polynomials has degree at most $`h-1`$ in those letters, with offsets given by the difference of their initial offsets. The pair of summary records has conditional entropy at most twice the parent bound and obeys the update rule by simultaneous overwrite. Indeed each marginal has the original law, and the paired environment additionally reveals both exteriors. Choose $`|L|`$ and then the final size dominating this cost, as well as previous records and deficits. The paired log-ratio and deficit estimates are unchanged.
4. Induction gives a prediction of the difference of the two values of $`a_i`$ by applying the same word to the polynomial difference. As in the parent, prior physical and virtual operations lift to the pair because errors are measured at the unchanged marginal and prior records are retained. Include both summaries in the paired record and subtract the two current offsets. This gives a prediction of the **difference of the tight remainders** with the same absolute error. Apply the parent's bounded arctangent location estimate (8) and deterministic list argument to those remainders. In detail, for fixed $k$ independent replica exteriors given the shared letters, the extra information about the final free word is at most $k$ times the parent deficit plus the sum of the paired record entropies. This includes all summaries. It is sublinear at the final size, also for $k$ increasing sufficiently slowly. The location estimate uses only the known conditional mean of the bounded transform given the initial pins, index and own letter, and the predicted remainder differences. Tightness gives a positive lower derivative outside arbitrarily small probability. The resulting short deterministic record predicts the original remainder. Append $Y$ to restore its offset. Thus the proof never bins an unbounded offset at a precision depending on its size.
5. In [the signed replica step](j20-depend-odd.md#charging-every-occurrence-of-a-bit), take the tuple of all replica summaries. Given the common parent environment its conditional entropy is at most their fixed count times $`H(Y\mid Z)`$. Conditioning on successful activation costs at most division by the success probability, and disclosing the mask and pins can only decrease conditional entropy in mean. Changing a new letter updates all replicas by the old rules composed with their letter maps. The signed sum of the input polynomials has degree at most $`h-1`$ by the same cancellation (9) in the parent, and satisfies (4) by adding its signed offsets. Induction and pullback therefore again give a vanishing unsigned sum of the old outputs. The final inference needs no magnitude bound. In the [same-sign argument of the independent check](j20-check-odd.md), if one old output exceeds a fixed positive threshold on nonvanishing mass, a positive fraction of environment-index pairs have a uniformly positive conditional chance of this. Prescribing any letter preserves a positive joint chance at half threshold on most such pairs, by physical overwrite with tight ratios or by virtual record independence. Conditional independence then gives a positive chance all the prescribed outputs exceed half threshold simultaneously, contradicting the sum. Apply also to the negatives. Degree zero still starts the induction because the polynomial is already determined by the environment and index.

All masks for permanent thinnings are independent of the letters. Preserving a finite list of additional sublinear costs is allowed throughout the lemma. The temporary sign experiment is undone. This proves the extension.

## Apply to the polynomial part only

Assume $`\log K+H_P(Y)=o(n)`$ on a sequence with the fixed overlap. Repeat [the energy section selection](j20-depend-energy.md#keep-little-energy-on-the-section), choosing the initial free size $m$ to dominate $`1+\log K+H_P(Y)`$ by a diverging factor with $`m=o(n)`$. This still permits a diverging interval ratio for the harmonic entropy selection. Add the requirement that the summary entropy under the selected true conditional law be $`o(m)`$. Its expectation over pins of the normalized common law is at most $`H_P(Y)/a_0`$ by domination and conditioning. Thus Markov gives the additional requirement simultaneously.

The argument through uniform activation needs the actual conditional logits, the rival product comparison and the survival probability of the polynomial coefficients. It does not need the actual log law to have bounded degree. In the activated system the log density is the restricted $B$ minus the log block marginals, plus $`g(Y)`$ and a constant. Write $`B_*`$ for the polynomial part after this correction. As in (5) of the energy proof its matched coefficients $`T_i^*`$ still satisfy $`|T_i^*|\ge b/2`$, and its crossing energy is $`o(m)`$. The number of kept letters is linear in $m$, the entropy deficit is sublinear and the true log ratios are tight. The summary keeps sublinear conditional entropy by the chain rule and the probability of activation success tending to one. The update rule is addition of $`u_i(w)-u_i(v)`$ under a physical overwrite.

Let $`f_t=B_*(X^{i:t})-B_*(X^{i:0})`$. This field need not be tight. It satisfies (4) because the actual log ratio is tight and the offset can be taken as

```math
c_i(Z,Y,X_i)=g(Y+u_i(0)-u_i(X_i))-g(Y+u_i(t)-u_i(X_i)).
```

The same holds by linearity for each $`f'_S=\sum_{t\subseteq S}(-1)^{|S|-|t|} f_t`$. Use [the centered mask](j20-depend-energy.md#lower-the-polynomial-degree-by-one) on the polynomial part. For proper nonempty $S$ it replaces $`f'_S`$ to vanishing absolute error by a polynomial of degree at most $`d-|S|-1`$. Its error estimate uses only the crossing energy at degree $d$, for every fixed input word. The representative therefore still satisfies (4). For the full set the field is $`T_i^*`$. Preserve the summary through this fixed-fraction thinning and apply the extended lemma to the representatives, using the finite length in the energy proof.

## A word with zero summary displacement

On recorded fields use $`A_t=V_0R_t`$, with inverse $`V_tR_0`$. Adjoin a polynomial height $`H_0`$ with increment $`V_0 f_t`$ for $`A_t`$ and $`-V_t f_t`$ for its inverse. The finite linear argument of [the energy proof, (8)–(9)](j20-depend-energy.md#only-one-move-survives-at-full-order) gives a fixed group word $`G_{[d]}`$ with polynomial increment $`T_i^*`$. Indeed each product of at least two nonempty differences of total weight at least $d$ kills $`H_0`$ by the reduced degrees. Factoring $`A_S`$ as the ordered product of $`G_U`$ over nonempty subsets $`U\subseteq S`$ leaves just $`G_{[d]}-I`$ in the full difference acting on $`H_0`$. These are equalities modulo vanishing absolute error. The finite-dimensional argument there uses only linear operations and the substitution identities up to this point.

On functions of the summary the action of $`A_t`$ is translation by $`v_t=u_i(t)-u_i(0)`$, since $`R_t`$ uses the actual letter and then $`V_0`$ displays zero. The inverse translates by $`-v_t`$. Extend $g$ to finite values off the attained set, for instance zero. Each translated function is exactly readable from $`Z,Y,i`$ regardless of magnitude. The displacement $`s_U`$ of $`G_U`$ therefore satisfies

```math
v_t=\sum_{\varnothing\ne U\subseteq t}s_U,\qquad s_{[d]}=\sum_{t\subseteq[d]}(-1)^{d-|t|}v_t=0 \qquad (5)
```

by inversion and (2). The displacement computation takes place on the **words** in the generators, without identifying words that happen to agree on polynomial fields.

The true height is $`H_0+g(Y)`$. Its extra increment along any word is exactly the difference of the translated and initial $g$ values in this calculus. For $`G_{[d]}`$ this is zero by (5). All inverse and forward powers thus give true increment $`j T_i^*`$ for integer $j$. The actions on translated functions and on polynomial fields agree on any common field by uniqueness of virtual readings. In particular arbitrary extensions outside the attained set cannot affect this conclusion.

The [capped likelihood transport](j20-depend-odd.md#reversible-moves-on-records) applies to the true height. For a first step from $v$ to $w$ the actual increment on $`X_i=v`$ is the true log ratio plus the remaining increment after physical overwrite. This follows by adding the two contributions before taking any exponential. The clipped exponential is bounded Lipschitz, so the vanishing absolute errors are harmless. The single-step log ratios are tight under the true law, exactly what the starting-tail bound needs. Consequently the limiting upper expectation of $`\min(\exp(jT_i^*),M)`$ is at most one for every fixed $j$ and cap $`M\ge1`$. Use both signs of a fixed $j$ with $`M=e^{|j|b/2}\gt 2`$. The two clipped quantities sum to at least $M$, a contradiction. This proves (3).

## Limits and tests

* For an affine report $`Mx+c`$, [the range test](j20-mix-reports.md#range-entropy-and-a-single-fiber) at `eaf30e238`, using [Sauer (1972), Theorem 2](https://www.sciencedirect.com/science/article/pii/0097316572900192), makes the range hypothesis equivalent to having only a sublinear maximum number of columns with distinct subset sums. A scalar with positional weights $`2^j`$ may be injective, so rank alone gives no such guarantee. On an injective report choose $g$ to cancel any residual, including a sum of disjoint unit quartics, producing the uniform law.
* Even a short scalar report fails without (2). Let $Y$ be the sum of the full zero-one block monomials, take $`B=Y`$ up to normalization and $`g(Y)=-Y`$. There are only $`r+1`$ values. The uniform result has zero logits, while the residual has linear energy and all the required gaps. The full displacement is one. This is also why the [cylinder criterion](j20-depend-odd-cylinder.md) at `86f506536` charges the structure of label fibers.
* In contrast to [the one-edge estimate](j20-depend-odd-residual.md) at `f24a3920c`, a pin prediction of each whole residual edge is unnecessary. For an adverse cancellation let $Y$ be an integer linear sum with bounded coefficients. Add $`10^{60}(Y^3-11Y)`$ to the disjoint quartics and cancel exactly by the tilt. This changes no fourth-order coefficient and can produce enormous residual edge values. The multiplier may even diverge with dimension. There is no assertion about numerical stability of separately evaluating the two terms.
* The [energy sharpness examples](j20-depend-energy.md#sharpness-against-distributed-collective-weights) use a constant summary as a special case. Arbitrarily slowly diverging multipliers of the linear budget therefore still allow subexponential mixture count.

[Exact tests](j20-depend-tilt.py) cover 436 recursive displacement identities at orders four through six, both directions of the full move, the full-feature obstruction and 196,608 actual overwrites including 153,600 cancellations at magnitude at least $`10^{60}`$. [Lean](j20-depend-tilt.lean) checks finite telescoping, zero displacement, the missing-bit cancellation and offset arithmetic at trust zero under Lean 4.19.0 with standard axioms. The probabilistic extension, filtration and entropy selections are handwritten. Reopen on a failed offset update, conditioning loss or invalid transfer through the cited lemmas.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-tilt.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-tilt.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
