# What is published, what transfers and what was checked

## Receiving prediction

At intake the [PROOF record](https://github.com/amcnamara/research-complexity/blob/5b96ec44e5187fe6bc0bb1149ad25057889f4b44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-heads/record.md) at `5b96ec44e5187fe6bc0bb1149ad25057889f4b44` predicted that the squared-logarithmic gap and fixed crossings agree for **polynomial-time translation**, while each fixed power gap agrees with arbitrary rereads for that translation problem. Its [stationary reflection argument](https://github.com/amcnamara/research-complexity/blob/7be3c90d3bfa98fcb51e232a3c2546e0284ea21c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-space/proof.md#what-the-equivalence-leaves-open) explicitly identifies the missing deterministic proof-producing program if one assumes length alone. The assigned tests were a late first error and description constants without a supplied clock. No further length verdict was supplied. I recorded this baseline before testing the transfer. The starting checkout was `cc5fbc431068aac2128d3ac24c832a4007c87125`.

## Exact published comparison

**Length versus translation.** Chen and Flum, [CSL 2010 publication](https://link.springer.com/chapter/10.1007/978-3-642-15205-4_18), [Pr998, March 2011 PDF, §§2–3](https://ddd.uab.cat/pub/prepub/2011/hdl_2072_169261/Pr998.pdf#page=3), use the shortest accepting run on positive instances and allow the uniform exponent function to be arbitrary. Their length inequality bounds the simulating system's minimum proof length in terms of the competitor's proof length. A polynomial-time translation has to **produce** a proof.

[Theorem 8(2), p. 7 of Pr998](https://ddd.uab.cat/pub/prepub/2011/hdl_2072_169261/Pr998.pdf#page=7) says

```math
\mathrm{Opt}(\mathrm{TAUT})\quad\Longleftrightarrow\quad
p\text{-}\mathrm{Acc}_{\le}\in\mathrm{co}\text{-}\mathrm{XNP}_{\mathrm{uni}}.
```

The problem on the right uses **positive** nondeterministic blank acceptance through unary $n$. Consequently its complement, **absence**, gets the short accepting branches. Guessing an accepting run already gives a short recognition of presence. No nondeterministic answers are flipped in the length proof. Theorem 8(1) instead concerns p-optimality and deterministic $`\mathrm{XP}_{\mathrm{uni}}`$. Their [Theorem 6(2), pp. 6–7](https://ddd.uab.cat/pub/prepub/2011/hdl_2072_169261/Pr998.pdf#page=6) is a general antecedent for splitting monotone slices according to whether a first failure exists.

The [September 2012 text on halting, Theorem 34](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=31) gives the deterministic comparison using a **negative** halting question. Its term “polynomially optimal” means p-optimal. The theorem numbers here belong to the specified texts. This agrees with the [earlier unrestricted SYNTH comparison](https://github.com/amcnamara/research-complexity/blob/d91c3f54d1cefa8b5bd9fd57161531cd0f215f97/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth/comparison.md) at `d91c3f54d1cefa8b5bd9fd57161531cd0f215f97`. That record's separate claims about inspection at exactly one time or closure under changing descriptions are unnecessary. All these length criteria use a bound including every smaller time.

A single polynomial per machine is equivalent here to some exponent function of code length. For each fixed length take the maximum over its finitely many codes and absorb constants using a base at least two. This neither computes the function nor supplies a different recognizer for each code. All queries include the cost of writing unary bounds. A branch allowed to guess an unbounded string can also be capped by a computable, possibly enormous exhaustive decision procedure for the actual predicate, running in parallel. On an affirmative exhaustive answer accept, on a negative one reject. This preserves shortest positive times up to polynomial simulation overhead without finding an exponent. It does not give a polynomial bound on all branches.

## Checking the unrestricted tape convention directly

For this ticket $`N_\infty`$ is exactly the unrestricted criterion above. One can see the machine match without treating different step counts on different tape models as equal.

* From $`N_\infty`$, take ordinary transducers with supplied polynomial clocks. A blank machine guesses a proof length and all its bits, computes the output and checks for error. Here invalid syntax or timeout **is** an error for the unfiltered transducer. For a parsed formula use a consistent assignment to its distinct atoms. All computation is polynomial per fixed description with polynomial storage allowed. The [increasing clock](bounds.md#a-single-error-search) synchronizes each proof length. Use a deterministic target that checks the full accepting-branch certificate of absence through the proposed length, then returns the actual transducer output, with complete branch and fallback as in [the frame construction](bounds.md#a-deterministic-target-checking-a-branch). A clock covering each genuine proof system exists. This gives polynomial length for its outputs.
* In reverse use [exact-time reflection](bounds.md#from-short-proofs-to-absence) with positions zero through $t$ in each row. Unit moves cannot reach further. Output and construction cost are still polynomial per description. Give this producer the common complete branch. If there is never an accepting stop this is a genuine ordinary system. Guess and verify short target proofs through $n$ as in the restricted argument, with surjectivity handling every finite clean prefix of an unsound producer.

Thus the unrestricted equivalence is a published endpoint. The question here is where the restriction on the **competing systems** moves the endpoint. The [delayed-stop construction](late.md) also demonstrates why one cannot infer a clock for a particular recognition procedure from existence of per-description bounds.

## A restricted sequence criterion on the padded language

Let $`U(g)`$ be the [generator assertion](data.md#a-common-language-and-a-common-generator-model) on $Z$. For the identically zero budget, the empty word is the only possible datum. Then every true pointwise query is clean. Ignoring a permanently empty tape, or simulating it by the finite control with its two boundary positions, preserves every transition and work visit. Thus $`A(0)\iff N_2`$. The proof of the generator equivalence includes this budget. In particular

```math
U(0)\ \Longleftrightarrow\ U(\ell)\ \Longleftrightarrow\ N_2,
\qquad \ell(m)=L(m)^2.
```

Here $`U(0)`$ says one $Z$ system provides polynomially short proofs in $`m+1`$ along **each** sequence of members of $Z$ generated deterministically from the scale alone in polynomial time and logarithmic work. Reading the binary scale is equivalent to reading $`1^m`$ for this purpose by counting or simulating the unary head by its position. Negating this statement requires a hard sequence of this kind for **every** proposed system. One fixed difficult target as in [the late-error test](late.md) cannot witness that negation.

[Chen, Flum and Müller, Definition 6.1 and Theorem 6.7(b), TOCT 2014 author text, pp. 13–15](https://basics.sjtu.edu.cn/~chen/papers/toctfinal.pdf#page=13) distinguish failure of efficient production from lack of short proofs on polynomial-time generated sequences. Their theorem covers complete problems at the stated polynomial-hierarchy levels, in particular TAUT. No such completeness is assumed for $Z$, and the generators for $`U(0)`$ have the additional logarithmic work bound. The fixed-power version here allows an extra supplied binary word. It cannot be replaced in this proof by a single sequence obtained by enumerating words with exponential index.

## Dependence on the representation

Write $`\mathrm{NSC}^2`$ for nondeterministic simultaneous polynomial time and squared-logarithmic work on a read-only input. The [padded-language proof](language.md#simultaneous-bounds-for-other-languages) puts $Z$ in $`\mathrm{coNSC}^2`$. Its reduction from each nonempty language of this class can be generated in deterministic logarithmic work. Fix the complement machine, clock and work constant. Print each tableau clause by counters for locations and bit offsets into the input. Revisit the input when required and use an explicit polynomial upper bound for the initial unary padding. The full tableau and its output are never stored. The empty language reduces by a fixed nonmember. This yields completeness under logspace many-one reductions.

[Allender, Chen, Lou, Papakonstantinou and Tang, Theory of Computing 2014, §3, Theorem 3.5 in the body, p. 310](https://theoryofcomputing.org/articles/v010a012/v010a012.pdf#page=14) give the nearby completeness result for satisfiability supplied with a path decomposition of logarithmic-power width, at power two for this class. The [introductory numbering](https://theoryofcomputing.org/articles/v010a012/v010a012.pdf#page=4) interchanges the two theorem numbers. Their [input convention](https://theoryofcomputing.org/articles/v010a012/v010a012.pdf#page=7) supplies a decomposition of the incidence graph. Here the string itself has an ordered subscript restriction, a unary pad and an explicit rule for malformed inputs. No claim about the cost of finding decompositions enters the proof.

**Transport rule.** Define $`U_Y(g)`$ by replacing $Z$ by a nonempty $Y$ throughout the generator assertion, with one fixed fallback in $Y$. If a deterministic logarithmic-work polynomial-time map $r$ reduces $Y$ to $Z$, then $`U(g)\Rightarrow U_Y(g)`$. A common system on framed $`(z,y)`$ checks $`U(y)=r(z)`$, returning $z$ on success and that fixed member otherwise. For a valid generator $f$ of $Y$ compose $r$ with $f$ on the very same scale and supplied word. Simulate each read of $r$ by restarting $f$ to the needed output location. Check the original generator clock and work cap, accounting for fallback, before replay. Polynomial output length keeps the indices logarithmic and the total time polynomial. The resulting generator for $Z$ gives short proofs of $`r(f(m,x))`$. Include $`f(m,x)`$ in the frame to recover the exact string. Thus the distinction between empty and fixed-power data persists as the same question for any nonempty complete representative under these reductions. It is not a claim of a strict separation.

## Checks, sources and status

Run from the repository root with Python 3.10 or later and the pinned Lean 4.19.0 toolchain.

```sh
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-length
python3 -B "$p/checks.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$p/Length.lean")
node graph/github_math.cjs "$p"/*.md
node --test graph/test_markdown_math.cjs
```

[Length.lean](Length.lean) proves that pointwise proofs for each exact time give the through-bound witness under the stated equivalence, that cleanliness is downward closed, that a globally conditional length bound suffices for polynomial total framed guesses at every clean bound, and that the truth-table cost at the delayed example bounds a simulated halt under an alleged clock. Reported dependencies are among `propext`, `Classical.choice` and `Quot.sound`. The choice of proof witnesses in the mathematical lemma is existential. No program for selecting them is obtained.

[checks.py](checks.py) counted 16 exact timer schedules, tested 1,152 name paddings, decoded 1,519 distinct binary tags, and checked 171 prefix decisions including late errors. It exercised 32,768 comparisons of joint and pointwise truth with 11,808 mixed bounds, and 131,328 distinct paired scales. The frame test uses a finite timing fixture and the four-bit character convention from [the pinned string checks](https://github.com/amcnamara/research-complexity/blob/5b96ec44e5187fe6bc0bb1149ad25057889f4b44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-heads/strings.py). Large row counts are symbolic integers. The machine translations, admissibility of the resource estimates and derivation of the noncomputability conclusion are hand arguments.

Searches covered the local program and history indexes for short absence, proof length, crossings, work space, generators and padding. Some local vectors were stale. Title and two-direction citation searches used the S2AG CS v2 snapshot dated 2026-11-10 with CS citing years from 2020 and abstracts from 2018, Crossref-to-arXiv links dated 2026-07, and arXiv 316 through 2026-12-25. I queried the CSL 2010, halting, JACM and TOCT identifiers, both forms where indexed for arXiv 2211.06121 and 2606.01242, and the width literature. The CSL record returned three citing items and no outgoing S2AG references. The 2014 width DOI had no match in the local snapshot. The 2011 preprint record has a different author list, so I used the journal text for the locator above. Online checks of the primary texts supplement that partial search. The precise version links above control the theorem numbering. Coverage of other versions, older citations and later corrections remains incomplete.

**Independent review and priority are open.** The [fixed-crossing](https://github.com/amcnamara/research-complexity/blob/0586ba6aa2219ad8ef1d533ebe930dd4ecc35860/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-rereads/rereads.md), [space](https://github.com/amcnamara/research-complexity/blob/7be3c90d3bfa98fcb51e232a3c2546e0284ea21c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-space/proof.md) and [power](https://github.com/amcnamara/research-complexity/blob/5b96ec44e5187fe6bc0bb1149ad25057889f4b44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-heads/compiler.md) inputs are pinned working arguments. Prior recognition checks do not certify these length deductions. No oracle separation for deterministic translators has been taken as a length separation. No decision by the receiving owner on this transfer has been recorded here.
