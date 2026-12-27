# Polynomial proof length and shortest acceptance of absence

**SYNTH · [proof obligation](../../../../../../OBLIGATIONS.md) · candidate for independent review**

**Yes for fixed crossings and for the squared-logarithmic gap.** For arbitrary rereads or a fixed power gap the exact length criterion is optimality for one padded language $Z$. It lies between two blank-machine absence criteria. The two reverse implications remain open.

## What is being compared

Write $`L(t)=\lceil\log_2(t+2)\rceil`$. Keep the [pinned proof model](https://github.com/amcnamara/research-complexity/blob/5b96ec44e5187fe6bc0bb1149ad25057889f4b44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-heads/compiler.md#scope-and-answers). There is a common complete truth-table branch, a fixed tautology on the empty input, and a polynomially clocked custom producer on $1x$. It receives $`m=|x|`$ in binary. It has squared-logarithmic work per tape and squared-logarithmic retreat of variable numbers. The output is a negated flat CNF with canonical binary names. The host enforces all limits, including the last move. Any failure discards the entire output and gives the fallback.

$`O(K)`$ means one unrestricted deterministic polynomial-time surjection $V$ onto TAUT satisfies

```math
\forall D\in K\text{ sound}\quad
\exists p_D\text{ polynomial}\quad
\forall z\quad
\exists y\quad V(y)=D(z)\ \land\ |y|\le p_D(|z|+1).
```

The equality is of exact strings on **every full proof**. $`S_N(K)`$ requires one nondeterministic procedure recognizing that **all** custom outputs through unary length $n$ are tautologies on any description, including unsound ones.

$`N_2`$ requires one nondeterministic recognizer of **absence** of an accepting stop by unary $n$ of a blank nondeterministic machine $M$ with at most $`cL(t)^2`$ visited cells per tape at its actual stop $t$. Each origin counts, and time and work are tested on the same run. $`N_\infty`$ removes the work test. In all three recognition assertions, on true instances a shortest accepting computation must take time polynomial in $`n+1`$ per fixed description. No branch may accept on a false instance. No time exponent is supplied or required to be computable. The recognizer itself has no small-work restriction.

| Access to the custom proof | $`S_N(K)`$ is equivalent to | $`O(K)`$ is equivalent to |
|---|---|---|
| Fixed crossings per cut, both directions together | $`N_2`$ | $`N_2`$ |
| Two forward heads, gap at most $`L(m)^2`$ | $`N_2`$ | $`N_2`$ |
| One two-way head with arbitrary rereads | $`N_\infty`$ | $`\mathrm{Opt}(Z)`$ |
| Two forward heads, gap at most $`\lfloor m^{1/d}\rfloor`$, each fixed integer $`d\ge2`$ | $`N_\infty`$ | $`\mathrm{Opt}(Z)`$ |

The first two rows also work together with a single common target, even allowing the crossing constant in the description. For the last two rows $Z$ consists of $`1^N0F`$ with $`N\ge1`$, where $F$ is a tautological negated flat CNF of bit length at most $N$, names below $N$ and retreat strictly less than $`L(N)^2`$. Write $`\mathrm{Opt}`$ for ordinary optimality in proof **length** against all polynomial-time surjections onto the indicated language.

## Why the first two rows coincide

1. A blank machine can find a bad output using consistent crossing records or the live interval between the forward heads, together with a separate assignment window. An increasing timer converts the proof length cutoff to an exact unary time cutoff. The resulting **absence** assertion is finite soundness.
2. One deterministic target can check a submitted accepting branch of that test. Unary fuel caps compilation, recognition, evaluation and writing the complete output. The proof pays for the choices, fuel, description and source proof. A shortest accepting branch supplies the length bound on sound competitors. This does not compute the choices.
3. Conversely a stationary producer at length $t$ prints a tautology exactly when there is no eligible stop **at** $t$. Guess and check a target proof of each such formula through $n$. If there is never an eligible stop, one polynomial covers all these proofs by global soundness. If a first stop exists at $v$, the only true queries have $`n\lt v`$. Surjectivity covers the finitely many needed proofs even though this producer is unsound. One recognizer works without deciding which case holds.

The [two directions and costs](bounds.md) include zero and the actual-time cap. The [delayed-error example](late.md) shows that even an implementation using one fixed target and otherwise easy stationary producers can have no computable polynomial majorant selector for its shortest accepting times. It is an obstruction to clock extraction for that implementation.

## Where the proof stops

[Exact output histories and padding](language.md) give the ordinary implications

```math
\mathrm{Opt}(\mathrm{TAUT})\ \Longleftrightarrow\ N_\infty
\ \Longrightarrow\ \mathrm{Opt}(Z)\ \Longrightarrow\ N_2 .
```

The left equivalence is [Chen and Flum, Pr998, Theorem 8(2)](https://ddd.uab.cat/pub/prepub/2011/hdl_2072_169261/Pr998.pdf#page=7), with the unrestricted machine match detailed in [the comparison](evidence.md). The earlier [unrestricted SYNTH record](https://github.com/amcnamara/research-complexity/blob/d91c3f54d1cefa8b5bd9fd57161531cd0f215f97/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth/comparison.md) separates their deterministic p-optimality statement from this length statement.

Two questions pinpoint the missing implications.

* **From $`N_2`$ to $`\mathrm{Opt}(Z)`$.** One $Z$ system giving polynomially short proofs along every polynomial-time, logarithmic-work sequence generated from unary scale $m$ suffices for $`N_2`$ and follows from it. Even adding $`L(m)^2`$ bits of two-way read-only data gives the same criterion. Can the same existence assertion hold with up to $`\lfloor m^{1/d}\rfloor`$ supplied bits? That extension is exactly $`\mathrm{Opt}(Z)`$ since a padded computation history then fits.
* **From $`\mathrm{Opt}(Z)`$ to $`N_\infty`$.** With a fixed-power word on an extra read-only tape, recognize absence on that word correctly everywhere, with short time whenever **all** allowed words are clear at that bound. This is equivalent to $`\mathrm{Opt}(Z)`$. Can one recognize absence jointly over all the words with short accepting time? That is equivalent to $`N_\infty`$. Demanding fast recognition on every individually clear word, even at a mixed bound, gives the different criterion $`Z\in\mathrm{NP}`$.

The [supplied-word proof](data.md) establishes these characterizations without an assumption of a strict separation. A finite-soundness test for the two-output history family cannot close the second gap. All sound members of that family agree on every proof.

**Next decision for PROOF.** Test the first extension with a common $Z$ system and unchanged logarithmic generator work. A proof must handle the same supplied word on repeated reads and preserve one bound per generator across all words. Independent review should check this quantifier order and the finite exceptional prefix. [Source audit and replay](evidence.md) distinguish the hand arguments, Lean lemmas and finite controls. Priority and uptake remain open.
