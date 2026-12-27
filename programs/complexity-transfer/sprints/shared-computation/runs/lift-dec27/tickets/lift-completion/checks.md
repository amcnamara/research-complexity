# Verification of the completion test

[Findings and remaining problem](result.md) · [External comparisons](prior.md)

## Replay

From the checkout root, with the repository Lean toolchain and the existing sibling mathlib build, run

```bash
ticket=programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-completion
bash "$ticket/verify.sh"
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

[The script](verify.sh) supports the environment variables LEAN and MATH_PROJECT for the Lean executable and the math project directory. It uses a temporary build directory inside this ticket. The run used Lean 4.19.0 at 6caaee842e94 with mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b, trust level zero and warnings as errors. The Python runs use only the standard library with assertions enabled. The two Lean files have no local imports from other tickets.

## Formal coverage

* [Kernel.lean](Kernel.lean) proves the squared signed-rectangle estimate from positive linear forms, orthogonality, unit row norms, opposite signed restrictions and the weighted column norm hypothesis. It includes Bessel and Cauchy–Schwarz, allowing zero norms. The result named paired takes the unflipped and flipped terms as its two sums. In the application pair by toggling the tested coordinate, allowing a zero weight on the flipped side above the cutoff. The result named partition proves $`\beta\le L D`$ for $`D=\Delta^2`$ from the two partition sums, nonnegativity and the individual squared inequalities.
* [Scores.lean](Scores.lean) proves the column-space bound underlying (18). Given a dictionary of size $r$ for the total, a dictionary of size $a$ for one score, and a list of $n+1$ nonzero possibilities separately in every column containing all its total values, the normalized score lies in a common space of dimension at most $`a\binom{r+n}{n}`$. Lists may be padded by repetition. The proof interpolates the reciprocal in the span of degree $n$ products of the total dictionary augmented by the constant, indexed by symmetric multisets. For (18) use column bases, $n=t-1$, and sum over scores.

The axiom printouts for LiftCompletion.paired, LiftCompletion.partition and LiftCompletion.Scores.normalized each report only propext, Classical.choice and Quot.sound. Neither file assumes a theorem about the ticket's circuits. The identification of the orthogonal functions and their mask norms, partition and protocol constructions, singular value deduction, graph reductions, probabilistic estimates, nonuniform examples and extensions beyond the stated algebraic lemmas are handwritten. The checks here are by the author. There is no independent verdict on this result.

## Finite tests

* [replay.py](replay.py) checks two independent three-position parities, a nonuniform mixture on a non-affine union, and a five-position parity, all in six positions. It checks moments through orders two, two and four respectively. It exhausts masks of sizes zero through three and every choice of the wire bit classes used for the public cut. It checks the actual prefix partitions, the absence of deleted wires during descent, the rail identities and both the flat and linearly tapered squared estimates, with **6,860** leaf checks. The rational tapers need not be the optimal real taper. For the product example with one star, fixed-mask rejection is $1/2$ and adaptive acceptance is $3/4$.
* [overlap.py](overlap.py) checks the independent proof forest identity and unique joint path construction through five stages, with rank of the difference matrix doubling from two through 32. It exercises column interpolation and all branches of the distinct-label protocol on 72 seeded covers and one additional maximum-drop case. In 266 runs a legal label was returned without an active copy. This confirms why the stronger support condition in (30) is material.
* [costs.py](costs.py) checks the extra-use compression at every nonempty partial input on the six sites, including one graph with four extra internal uses. It checks proof reach, the prefix code of rejecting choices and the survival bounds at 10,240 further mask choices from rejected base columns with zero or one star.
* [guards.py](guards.py) checks 1,116 two-list identities. It compares suffix certificates with the distances to common sinks on 512 pairs for each of ten suffix lengths. The matching totals start at 1,280 for length zero and decline to 512. The script also checks the product prediction identity with 281 repeated copies on 36 pairs, and compares copied and identified terminals on 1,536 guarded pairs. Their mean counts are $17/16$ and $2$. It checks the disjoint products charged for each label and the two separate lists.

The comparison to the supervisor's pinned script is given [with the assignment bound](ambiguity.md#setting-and-input-from-the-supervisor). The two triple tests can use different sign conventions for even parity. Negating the sign encoding swaps the conventions without changing the model. Finite tests support the accounting and expose different notions of ambiguity. They are not evidence that a polynomial robust circuit exists.
