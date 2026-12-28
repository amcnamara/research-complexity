# Distinguishable behavior at the critical width

DECIDE · [Motion loader](loader.md) · [Counting syntax](width.md) · [Conditional transfer](clock.md) · candidate for review

**Further width test.** The strict inequality (17) is necessary even if the loader can be redesigned, provided it must actually deliver the original source and index through a common interface and can use only a bounded number of ordinary tapes. It may use arbitrarily many additional blank tapes storing information in their head movements. This closes the rate question for that class. The distinction between literal descriptions and meanings is material here.

## Observation and bounds

Use exactly the [literal joint syntax](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). Let $K$ be the maximum bit length. Distinguish $b$ ordinary tapes including the input. Allow the remaining $t$ tapes, all initially blank, to have arbitrary moves. First require their read and written symbols to be zero in every row. Call this the blank-tape restriction. We also consider dropping the restriction. A clocked language records, for every word and deadline, the bit of acceptance through that deadline. For a stronger observation record all finite legal histories of states and distinguished tape contents and head positions, with the accepting state designated. Forget row identities, unobserved tapes and path multiplicities. This observation permits ordinary work tapes for interacting with a fixed interpreter. It excludes inspection of the raw description by that interpreter.

Let $`B_K`$ count distinct clocked languages and $`T_K`$ distinct stronger observations attainable through width $K$. Distinguish the first $b$ tapes in order, renaming work tapes if needed. With the blank-tape restriction and any sufficiently large fixed allowance for $b$,

```math
 2^{\nu K-O(\sqrt K\log K)}\le B_K
 \le T_K\le 2^{\nu K-\Omega(\sqrt K\log K)}. \qquad (25)
```

Both bounds allow any fixed finite number of additional marks such as naming the completion state. The upper bound holds even with an allowance $`b\le b_K=o(\log K)`$. With unrestricted work tapes and the same allowance for distinguished tapes we obtain the upper bound

```math
 T_K\le 2^{\lambda K-\Omega(\sqrt K\log K)}. \qquad (26)
```

Here $\nu$ and $\lambda$ are the roots expressed in bits in (8) and (14). We do not have a matching construction for (26).

## The two permutation counts

Use one representative per distinct observation. Delete duplicate rows. Among the undistinguished tapes retain just one copy of each distinct column of triples, taken in row order. Identical columns have identical contents and head positions at every tick on a legal history, by induction from the blank start. A legal history after deletion lifts by copying the retained tape at every step, including at illegal-left boundaries. Deleting repeated columns preserves distinctness of rows. Update the unary counts. Width can only decrease. All these changes preserve the observation, even for nondeterministic choices, and preserve the exact number of transitions on each retained history.

Fix the resulting counts $`s,t,b`$ of rows, undistinguished tapes and distinguished tapes. Each representative gives $`s!`$ distinct ordered descriptions by permuting rows, and $`t!`$ distinct descriptions by permuting just the undistinguished tapes. Both operations preserve its length and observation. Families belonging to distinct observations cannot overlap. We may count at least $`\max(s!,t!)`$ descriptions per representative. Multiplying the two factorials could overcount. For example, a square array with one right move on the diagonal and stays elsewhere, with otherwise identical row data, is fixed by simultaneous matching permutations. For the general symmetry of rectangular arrays see [Atmaca and Oruc, introduction](https://arxiv.org/pdf/1705.01800v1#page=1). The argument here uses the two actions separately and includes variable field costs.

Put $`U(z)=z/(1-z)`$, $`F(z)=U(z)^2(z+z^2+z^3)`$, $`A_b(z)=U(z)^2F(z)^b`$, and let

```math
 G(z)=z^3+z^4+z^5\ \text{under the restriction},\qquad
 G(z)=F(z)\ \text{otherwise}.
```

For $`0\lt z\lt1`$, weight strings by $z$ to the power of their bit length. Ignore index ranges in rows except the three possible moves. The two free header counts sum to weight $`U(z)^2`$, the fixed counts cost a factor at most one, and the ordered array has weight sum $`A_b(z)^s G(z)^{st}`$. Therefore, for $`L=\max(s,t)`$, the number of representatives at those counts is bounded by

```math
 z^{-K} U(z)^2 A_b(z)^s G(z)^{st}/L! . \qquad (27)
```

One can first count without additional marks and multiply by a polynomial in $K$ for any fixed number of marked indices. Each fixed interface has only polynomially many ways to mark these. Even specifying the original indices of $b$ distinguished tapes would cost at most $`O(b\log K)`$ bits.

Take $`z_0`$ with $`G(z_0)=1`$. Then $`-\log_2 z_0`$ is $\nu$ or $\lambda$ respectively. Choose any fixed $`z_1\in(z_0,1)`$ and a small fixed $`a\gt0`$ with $`G(z_1)^{a^2}\lt z_1/z_0`$.

* For $`L\ge a\sqrt K`$, use (27) at $`z_0`$. The logarithm of $`A_b(z_0)^s`$ is at most $`O((b+1)L)=o(L\log L)`$. The final half of the factorial contributes $`\Omega(L\log L)`$ bits. This saves at least order $`\sqrt K\log K`$.
* For $`L\lt a\sqrt K`$ use (27) at $`z_1`$. Then $`st\le a^2 K`$ and $`A_b(z_1)^s\le 2^{o(K)}`$. The strict choice of $a$ saves order $K$ bits relative to $`z_0^{-K}`$.

There are at most $`(K+1)^3`$ triples of counts. Their sum and the marks preserve the savings. This proves the upper bounds in (25) and (26).

[Orbits.lean](Orbits.lean) verifies the two separate injections and the larger factorial for a finite class at one length, assuming the ordered descriptions remain in that class and give the stated observations. Sum these bounds with weight $`z^{\rm length}`$ over the allowed lengths to get the count used in (27). It also checks the diagonal symmetry.

## Attaining the rate with forced bits

Choose an integer $`P=\lfloor\nu K-C\sqrt K\log_2 K\rfloor`$ for a sufficiently large fixed $C$. For every $P$-bit string use [the loader of (9)](loader.md#description-charge) and a single fixed interpreter. Eventually all these descriptions fit through $K$. The ordinary tapes are bounded in number. All extra tapes used for flags and storage satisfy the blank-tape restriction. After loading, count the actual input length $\ell$ modulo $P$ and accept just when the bit at this residue is one, numbering bits from zero. All successful loads agree. Failed guesses cannot accept. This gives distinct languages, proving the lower bound of (25). Here the choice of $P$ serves only to count descriptions. One may equivalently maximize over integer payload sizes whose constructed lengths fit, with no real parameter evaluated by the interpreter.

More strongly, set $`K=\lfloor\eta\log_2 W\rfloor`$ on large dyadic shells with fixed $`\eta\gt0`$. All branches at $`\ell\in I_W`$ take polynomial load time in $K$ and at most $`O(\ell(\log W)^{O(1)})`$ further ticks including the input scan. The time fits the rounded deadline (18). Each fraction is zero or one, so all reports are forced. Two different payloads disagree on at least $`\lfloor W/P\rfloor`$ lengths. This exceeds $`2A W^{1-\gamma}`$ eventually for every fixed $`A,\gamma\gt0`$. Majority separately at each residue recovers the payload even after arbitrary bad lengths in this budget. This is a control on the supply of distinguishable table behaviors. These repeating patterns do not implement the pools of (23).

## Consequences for the payload test

Suppose each pair consisting of a source of width through $`\lfloor\beta n\rfloor`$ and an index among $`\Theta(2^{\sigma n})`$ choices must be delivered losslessly, for the same external input at this scale. Require one fixed interpretation of the observed histories to recover the pair. For example a fixed completion state and ordinary output tape can serve, with at least one successful load and agreement of all successful loads. This requires an injection into the stronger observations. By (15) the number of pairs is at least

```math
 2^{(\sigma+\lambda\beta)n-O(\sqrt n)}.
```

This lower bound still holds if restricted to the qualifying rejecting syntax of (15). Take $`W=c_0 2^n`$ with fixed dyadic multiplier. Since $`K=\eta n+O(1)`$, (25) forces $`\sigma+\lambda\beta\lt\nu\eta`$ **strictly**, including when $`o(\log K)`$ ordinary tapes are available. Equality fails because the loss of order $`\sqrt n\log n`$ in (25) exceeds the possible loss of order $`\sqrt n`$ in the pair count. This extends [the necessity in (17)](width.md#what-fits) to these loaders. The explicit loader meets the condition with a fixed number of ordinary tapes. For unrestricted work tapes (26) gives the weaker strict requirement $`\sigma+\lambda\beta\lt\lambda\eta`$ for such delivery.

If only distinct semantic tests are required for one source, (25) instead forces $`\sigma\lt\nu\eta`$ under the blank-tape restriction. This is different from counting literal strings at a shell. A procedure on the raw syntax may answer differently for equivalent machines on unforced calls. A procedure may also take the source as given, discard irrelevant syntax, or avoid a lossless interpreter entirely. These inequalities give no exclusion for such alternatives. In particular only (19) is used for the positive [CLOCK transfer](clock.md).
