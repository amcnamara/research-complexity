# Which bits of the digit count would suffice?

CLOCK · [Realization](../../../../../../OBLIGATIONS.md) · [Column algorithm](schedules.md) · [Row obstructions](rows.md) · [Arithmetic](Leading.lean)

**Exact recovery requires less information than the whole digit factor under the following sufficient test.** With the bit length supplied, keep enough leading bits that the retained integer bounds the history count. For the existing path-preserving universal clock, $j+1$ leading bits suffice at the time for tally $j$. Even a polynomial unary procedure supplying $`\lceil w^\epsilon\rceil`$ leading bits for one fixed rational $`\epsilon\gt0`$, together with the length, would give a one-query reduction of every unary path count to the original coefficient. I do not have such a procedure.

The [exact algorithm](schedules.md) takes $`2^{2w+O(w/\log w)}`$ bit time. Explicit schedule enumeration is superpolynomial. [The separate row tests](rows.md) rule out polynomially many continuation-preserving classes, exhibit exponential joint matrix ranks, and disprove specific averaging identities for the fully summed scalar. They leave open unrestricted polynomial time for the leading bits, the full factor or the original spectrum decision.

## One coefficient and a rounded denominator

Use the literal one-isolate compiler, the same indexed tags and the original product of fields. At positive $`n=2cw^2`$ let $`C_n`$ count labelled simple subcubic graphs on $[n]$ on which exactly half the singleton markings satisfy the fixed sentence. By [the mass argument](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md), with $`H=H_{w-1}`$ the number of indexed accepting histories at exactly $w-1$ steps,

```math
P=C_n/n!=A_w H,\qquad A_w\ge1. \qquad (14)
```

This identity is an inherited premise for the normalization. Each graph is counted once. An existence-only compilation would not justify (14).

Let $b$ be the binary length of $`A_w`$, and supply $b$ and the first $`\min(s,b)`$ bits as an integer $a$, with $`s\ge1`$. Set $`u=2^{\max(0,b-s)}`$ and $`D=au`$. If $`s\ge b`$ the factor is exact. Otherwise it suffices that $`H\le a`$. Then

```math
H=\left\lfloor\frac{P}{D}\right\rfloor . \qquad (15)
```

Indeed $`D\le A_w\lt D+u`$ and $`Hu\le D`$, so $`DH\le P\lt D(H+1)`$ for $`H\gt0`$. At zero the formula is immediate. More generally, any positive certified lower bound $D$ with $`A_w\lt(1+2^{-j})D`$ suffices if $`H\le 2^j`$. Thus the leading-bit condition can be relaxed to a one-sided relative approximation. The use of $D$ here denotes a denominator, independent of the letter names in the other files.

For any fixed finite table, take an integer $`B\ge2`$ bounding the number of indexed choices at one step, including the terminal stop. There are at most $`B^w`$ accepting histories. Taking $`s=1+w\lceil\log_2 B\rceil`$ works since a prefix of length $s$ has value at least $`2^{s-1}`$. In contrast, $`A_w`$ itself has $`\Theta(w^2)`$ bits by [the digit bounds, (3)](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md#an-explicit-lower-bound-without-the-transfer-matrix). The exact coefficient and the factorial have $`O(n\log(n+2))`$ bits by recording at most three neighbours per labelled vertex. Constructing the unary size, reading the coefficient, forming the factorial and doing both divisions cost polynomial time in $w$ at fixed $c$. Computing either supplied quantity is a separate charge.

**Arithmetic sharpness.** On the abstract promises $`H\le2^j`$ and positive integral factor, $j+1$ bits always work. For any $`j\ge2`$ let $`t=2^j`$. The factors $`(t-1)(2t+3)`$ and $`t(2t+3)`$ both lie in $`[2t^2,2t^2+4t)`$, so they have equal bit length and identical first $j$ bits. With history counts $t$ and $t-1$ respectively, the products agree. This is an ambiguity for those arithmetic promises alone. No two different truths at one fixed compiler size are assumed.

## Stronger bound for the unchanged universal machine

Use the [specified implementation](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/precision.md#a-coarse-answer-on-the-same-fixed-sentence) of the [universal clock](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). There is one guess path per tally, deterministic parsing, one accepting simulation path per legal sequence of chosen row indices, a forced hold until the exact time and one accepting stop. As in [SYNTH's multiplicity conventions](https://github.com/amcnamara/research-complexity/blob/4a70f20aa09be422c22b8b3af738978037c16c1a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-moments/coefficient.md#one-fixed-complete-coefficient), identical-effect indices remain distinct. Use only the original sentence for this machine.

At $`w=T(j)+1`$ the time is $`T(j)=2j+3+(j+2)^d`$ with the original fixed $d$. Only one word $y$ has the binary numeral $1y$ for $j$. No other tally can accept at that time. If the input fails to parse the count is zero. On a valid word $`y=f(e)f(x)1^a`$ with $`f(v)=1^{|v|}0v`$, the inner test has at most $`2^a`$ moves. Here $a$ is the exponent field. With $r$ instruction rows in $e$, branching is at most $`\max(1,r)`$. Earlier accepting leaves add no further choices. Thus for $`H\gt0`$,

```math
\log_2 H\le 2^a\log_2\max(1,r)
\le 2^a|e|\le 2^{|y|}\le j. \qquad (16)
```

The unary row count in the header gives $`r\le|e|`$. Thus $`s=j+1=O(w^{1/d})`$ suffices. The strictly increasing clock can be inverted by integer search and a missing time has no history. This uses no alteration of the timer. To see the scale of (16), fix an inner table with two indexed identical blank stay loops at the initial state and one transition to its accepting halt. Keep the inner input empty and vary only $a$. It has $`2^{2^a}-1`$ accepting paths through the inclusive deadline, from the geometric sum over the number of loops. Here $`j=\Theta(2^a)`$. This tests the path-count bound, without asserting that an algorithm must extract that many leading bits.

## A one-query consequence with padding

Write $`\#\mathrm P_1`$ for the functions counting accepting paths of polynomial-time nondeterministic machines on unary inputs. For any fixed rational $`\epsilon\gt0`$, let $`L_\epsilon(1^w)`$ return the bit length and the first $`\min(b,\lceil w^\epsilon\rceil)`$ bits of $`A_w`$. Under (14) and the preceding implementation convention,

```math
\left(C\in\mathrm{FP}\ \land\ L_\epsilon\in\mathrm{FP}\right)
\quad\Longleftrightarrow\quad
\#\mathrm P_1\subseteq\mathrm{FP}. \qquad (17)
```

All function inputs in (17) are unary. For the reverse direction $C$ counts one path per guessed adjacency table satisfying the fixed graph test, and $`A_w`$ counts one per guessed legal digit decoration. Guess each bounded field by a fixed binary code and reject unused codes. Both tests are deterministic polynomial time on the guesses. Exact evaluation of $`A_w`$ supplies its prefix.

For the forward direction, take any unary counting machine with binary choices. Encode a larger fixed table of choices by fixed-length binary indices with invalid indices rejected if necessary. Let $`v=\mathrm{bin}(m+1)`$ be canonical and $`\ell=|v|`$. A fixed inner table $e$ reads $`1^\ell0v`$ from the start of its input tape, ignores the rest, writes $`1^m`$ on fresh work space and simulates the source without duplicating choices. It can stop accessing the input right after those $`2\ell+1`$ symbols. Choose an integer $K$ so that all branches fit in $`2^{K\ell}`$ transitions, including setup and $m=0$. This choice is independent of any ignored suffix.

Now use the inner word and allowance

```math
x=1^\ell0v0^{L\ell},\qquad a=K\ell,\qquad
y=f(e)f(x)1^a,\qquad \mathrm{bin}(j)=1y .
```

Here $L$ is a fixed integer with $`2Ld\epsilon\gt K+1`$. This only chooses ordinary words for the existing universal machine. The number of accepting paths is at most $`2^{2^{K\ell}}`$. Since $`j\ge2^{2L\ell}`$ and $`w=T(j)+1\ge j^d`$, we have $`w^\epsilon\ge1+2^{K\ell}`$. Thus (15) recovers this source count from the one exact coefficient at $`n=2cw^2`$ and the supplied prefix. Also $`|y|=O_{e,K,L}(\ell)`$, so $j,w,n$ and writing the unary query are polynomial in $m+2$. All postprocessing is polynomial by (14)–(15). In particular **if** the prefix function is in FP, the fixed original coefficient is complete for unary path counts under polynomial-time one-query reductions with arithmetic postprocessing. The hypothesis on the prefix function remains open.

[SYNTH, equations (1)–(2)](https://github.com/amcnamara/research-complexity/blob/4a70f20aa09be422c22b8b3af738978037c16c1a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-moments/coefficient.md#one-rule-for-data-one-rule-for-the-reference-count) adds a second branch at size $n+2$ giving an exact reference proportional to $`A_w`$. The present argument keeps that branch absent, so a second evaluation there would return zero. We isolate the precision that would suffice in its place. A bare yes/no test at size $n$ cannot implement (15). For the distinction between path counts and census functions compare [Goldsmith, Ogihara and Rothe, v1, Theorems 3.4–3.5](https://arxiv.org/pdf/cs/9809002v1#page=9). Their Theorem 4.2 concerns lists containing the exact answer with fixed cost exponents. Our condition asks for a short high-order part of a single auxiliary integer.

## Verification and comparison

Run `python3 -B leading.py` here. It checked 133,120 integer instances of (15), applied it to the first five computed digit counts, and reproduced the ambiguity for $j$ from two through 100. [Leading.lean](Leading.lean) verifies the integer division step, given the product after factorial division and the prefix bound. From the repository root use the pinned Lean 4.19.0.

```sh
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-digits
(cd lean && "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true "../$here/Leading.lean")
```

The printed axioms are `propext` and `Quot.sound`. The compiler premise, clock multiplicities, cost accounting and padding implication remain hand arguments. Independent review and priority remain open.

I searched the program and historical indexes for indexed histories, carry transfer, equitable partition, weighted automata and leading bits of unary counts. The historical and DOI vectors were stale. The local academic graph covered the November 2026 S2AG CS v2 snapshot, July 2026 Crossref matches and arXiv release 316 with changes through 25 December 2026. I searched Kari–Culik and weighted automaton titles and checked reference and citation results for arXiv `1410.1572`, `1312.4126`, `2112.09387`, `cs/9809002` and the publication identifiers linked here and in the two companion records. I sampled the large Oseledets citation list. Some searches, including Rhin's DOI and the preprint of Siefken, had no usable local citation trail. The Lean index also requested a refresh.

The analogue in [Durand, Gamard and Grandjean, v2, Theorem 5](https://arxiv.org/pdf/1312.4126v2#page=8) is positive entropy of the earlier tileset. [Labbé, v3, introduction](https://arxiv.org/pdf/2403.03197v3#page=2) compares that system with a different family of Wang shifts. Positive entropy of all decorations does not determine the number of multiplier words or the multiplicity of each. [Siefken](schedules.md#why-few-schedules-pass-the-test) supplies the rotation precedent, [weighted quotients and matrix ranks](rows.md#exponentially-many-distinct-one-step-weights) the general tests. The finite open-boundary counts, examples and conditional arithmetic above use the compiler's particular digit and carry sets. No priority inference follows from gaps in the searches.
