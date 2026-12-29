# Exchanging the missing row forces a linear number of probes

UNIQUE · [Promise obligation](../../../../../../OBLIGATIONS.md) · Candidate · [Lean count](Exchange.lean) · [Finite checks](check_exchange.py)

**Result.** In the whole-pointer black-box model a deterministic transformation from exactly three agreeing answers to exactly one needs $`\Omega(2^k)`$ input probes somewhere in checking a single target answer, including construction and decoding. Here $k$ is the input vertex width. The target can have arbitrarily many vertices. This holds even when correctness is required **only** at three. The proof also gives a black-box separation for the full search question in [Ghosh, Goldberg and Hollender, v1, open problem 1](https://arxiv.org/pdf/2612.13114v1#page=3).

The input here is an oracle for an arbitrary graph. A transformation reading an explicit fixed-locality description has different access. In particular this result does not exclude an unrestricted polynomial-time map in the [sprint model](../../../../../../CONTROL.md).

## Model and bound

A query names a vertex and returns **both** proposals. Use the exact mutual-edge and valid-source conventions of [CONTROL.md](../../../../../../CONTROL.md) at `4d1c3607bf86bf5f8f434a0b12447af2f5a9acb2`. Width $`k\ge4`$ gives $4n$ vertices with $`n=2^{k-2}`$. The known source $`s=0^k`$ is blue. Missing proposals are self. All nontrivial edges in the proof are reciprocal proposals. Two self proposals give a loop and no answer. Write $`D_j^b`$ for exactly $j$ other endpoints, all of first bit $b$.

Allow an arbitrary finite set of names. For each name a deterministic test accepts or rejects, and on acceptance labels the name red or blue. All computation and name length are free. Tests may adaptively query at most $d$ distinct input vertices per name, counting all input-dependent preprocessing. Nothing input-dependent is supplied free. We require the following.

* On every $`D_3^b`$ input exactly one name accepts, of colour $b$.
* On the single-path controls below at least one name accepts. There is no requirement on its identity, uniqueness or colour there.

Then

```math
4d\ \ge\ n+1. \qquad (1)
```

The second requirement will follow from **totality of the underlying target**, even though its uniqueness promise is not imposed on these controls. It would be false for the verifier that accepts only an additional source. That verifier is unambiguous on the exact-three promise and accepts nothing on the controls.

## Proof

Assume $4d\lt n+1$. Choose $n$ active red vertices $R$, leaving $n$ spare red and $2n-1$ spare blue vertices besides $s$. Put $`A=R\cup\{s\}`$. For every permutation $f$ of $A$ with $`f(s)\ne s`$, put $`t=f^{-1}(s)`$. Use the graph $`I_f`$ with arrows $`x\to f(x)`$ except for the deleted arrow $`t\to s`$. Give all spare vertices loops. The cycle of $s$ opens into a path from $s$ to $t$. All other cycles remain intact. Thus $`I_f\in D_1^1`$.

Choose one accepting name on each control, solely for the counting proof. Write $Q(f)$ for the active vertices probed in this test, including $s$ if probed. The complete probe set, including probes to spares, has size at most $d$. Two completions force facts about this particular test.

1. Join two unqueried spare red vertices by a single directed edge, replacing their loops. This gives $`D_3^1`$ with every observed reply unchanged. Therefore the chosen name reports red.
2. If $t$ was unqueried, append one unqueried spare blue vertex to $t$ and join two other unqueried spare blue vertices by a detached edge. This gives $`D_3^0`$ with the identical transcript, contradicting the red report. Thus $`t\in Q(f)`$.

There are enough unused vertices because $`d\le n/4`$ and $`n\ge4`$. In both arguments unchanged replies preserve the whole adaptive run by induction. No fixed choice of the control's accepting name across different controls is needed.

For every $`r\in R\setminus\{t\}`$, write $u=f(r)$ and exchange rows $t,r$ in $f$ to form $g$. Thus $g(t)=u$, $g(r)=s$ and the two controls have the same first step from zero. The map $`(f,r)\mapsto(g,t)`$ is an involution of these ordered choices.

Call $(f,r)$ hit when $`r\in Q(f)`$ or $`u\in Q(f)`$. **Each exchanged pair has at least one hit.** If $u=t$, the first control probes $t$. If $u=r$, the second probes $r$. These cases account for deleting next to the original sink or deleting a loop.

In every other case, remove the single edge $`r\to u`$ from $`I_f`$. Equivalently remove $`t\to u`$ from $`I_g`$. The resulting graph has sources $s,u$ and sinks $t,r$. It lies in $`D_3^1`$ whether the removed edge was on the original path or in another component. The only changed records from the first side are at $r,u$, and from the second side at $t,u$.

If neither side is hit, both accepting tests replay on this one graph. Unique acceptance forces their names to coincide. Determinism for that name forces their probe sets to coincide as well. But the first test probes $t$ while the second avoids it. This proves the hit claim.

For each $f$ there are $n-1$ choices of $r$. At most $d-1$ are hit directly, since $t$ is already probed and excluded as a choice. At most $d$ more are hit through the injective map $`r\mapsto f(r)`$. Summing over all controls and using the involution gives $`n-1\le2(2d-1)`$, proving (1).

## Consequence for three to one

Suppose a transformation first spends $p$ probes, then supplies deterministic target pointers at cost at most $q$ probes per evaluation, with up to $e$ more probes to decode the bit on a proposed answer. The target dimension is fixed or determined by the preprocessing. This covers copying, reversals, products, extra tags and arbitrary new components whenever the indicated evaluations respect those budgets. We allow unrelated off-promise behaviour. Queries can be capped and malformed outputs totalized with default values, preserving all promised runs.

Use target vertex labels as names. Check a nonzero endpoint with the two compositions in at most four evaluations. To enforce totality on controls, include one distinct failure name that accepts on invalid syntax or a failed source check, using at most three evaluations. If the source is valid some genuine other endpoint exists by finiteness and the degree bounds. If it fails, the failure name suffices. Its arbitrary colour is immaterial. On every promised instance this extra name rejects and the sole endpoint has the required bit. Thus

```math
4(p+4q+e)\ \ge\ n+1. \qquad (2)
```

This proof uses no bound on the number of target components or possible names. For a direct colour map without preprocessing it gives $`16q\ge n+1`$. A version with separately generated proposal bits must charge for the whole pointer needed in a composition. A reduction may concentrate its work in constructing the instance or in decoding. The bound accounts for either choice.

## Full search and the external question

[Ghosh, Goldberg and Hollender, 8 December 2026, v1, Definitions 2.5, 2.7 and 2.8](https://arxiv.org/pdf/2612.13114v1#page=7) use promise-preserving many-one reductions with a decoder from any target solution. Their End-of-Line accepts a failure of the outgoing composition or, away from zero, of the incoming one. All our source graphs have mutual edges with self defaults, so exactly the other endpoints satisfy this disjunction. Any reduction from full End-of-Line to Unique-End-of-Line would restrict to these inputs. Take the first bit of its decoded source solution. The answer must be the common bit on both sides of the exact-three promise.

For that target convention check the disjunction itself, still with four evaluations. The failure name need check only malformed syntax or failure of $`P'(0)=0\ne S'(0)`$. With this syntax, a failed first edge makes zero a solution. Otherwise the source path gives a solution. Thus totality holds on all the controls, and (2) applies.

This yields two precise interpretations of the black-box conclusion.

* **Decision trees.** Use [Göös et al., v3, Definition 4](https://arxiv.org/pdf/2205.02168v3#page=13) with the added promise-preservation condition. For a target pointer table with vertex width $h$, a depth-$a$ tree per output bit gives a whole target proposal in at most $ha$ source probes, even if every source-bit query obtains both full pointers for free in that probe. A depth-$a$ decoder costs at most $a$. Both $h$ and $a$ would have to be polynomial in $k$ for a polylogarithmic-cost reduction on a source table of $`2k2^k`$ bits. This violates (2) for large $k$. The same argument handles polylogarithmically many probes to generate a succinct target circuit that itself makes polylogarithmically many probes per evaluation. These are deterministic many-one reductions.
* **A single Boolean oracle.** Relativize circuit evaluation and both reduction algorithms by the same oracle. Give each $k$ a disjoint block of Boolean strings encoding the two proposals bit by bit, for example $`1^k0`$ followed by the $k$-bit vertex, one direction bit and a $k$-bit output index. A fixed pair of oracle circuits of size polynomial in $k$ reads the corresponding pointers. Enumerate all pairs of deterministic polynomially clocked oracle machines for construction and decoding. At each stage take $k$ larger than all frozen string lengths and large enough for (2) to defeat the machines' polynomial budgets. Answer every non-block query by earlier frozen values or zero. One oracle bit from the new block costs at most one whole-pointer probe. The construction, the size of any well-formed output circuits, their evaluation cost and the decoding on any target vertex are polynomial in $k$. Use ordinary explicit circuit encodings with polynomially many pins. Hence some normalized exact-three block defeats this pair, by an invalid target, a promise failure or a wrong decoded answer. Fix that block and freeze all strings through a bound on the lengths read in this stage, including the whole block and all possible target evaluations and decodings. Such a finite bound exists uniformly by the clocks and circuit lengths. Later stages cannot repair this failure. Set any remaining entries to zero. Relative to this oracle, full End-of-Line has no such reduction to Unique-End-of-Line.

This gives the separation direction asked for in open problem 1 under the specified black-box models. It leaves the ordinary classes and the unrestricted explicit reverse map open. A qualitative separation for the **full** search problem can also exploit unambiguous verification on the total input domain. The point here is the linear bound from only the exact-three promise, where an unambiguous bit certificate already exists.

## Coverage

[Exchange.lean](Exchange.lean) checks the involution and the finite inequality $`|A|\le4d`$. Its premises are the read budget, inclusion of $t$ and equality of the two probe sets in the double-miss case. The completion and replay proofs supplying these premises, as well as the reduction and oracle consequences, are hand arguments. Lean 4.19.0 reports `propext` and `Quot.sound` for `involution`, plus `Classical.choice` for `exchangeBound`. [check_exchange.py](check_exchange.py) checks the pointer identities for $n=2$ through $6$, including non-power-of-two tests after relabelling. It covers 24,328 directed exchanges. Neither check is an independent review.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-to-one
python3 -B "$d/check_exchange.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Exchange.lean")
```

**Attribution.** The [earlier comparison](../bit-multiplicity/neighbourhoods.md) at `f746d64c662297dab05abf44cc17dbcdb4a3ecfd` treats fixed-radius views around named endpoints. Here a test can jump to arbitrary vertices and name anything. The [known-source construction](https://arxiv.org/pdf/1902.07657v3#page=30) of Goldberg and Hollender, JCSS 2021, Theorem 14, takes subsets of sources and sinks. At subset size two it has a unique starting pair here, but writing that pair requires the hidden extra source. The argument above prices arbitrary replacements in the pointer model. [The earlier verifier bound](../../../../../../../../branches/first-read-colors-for-adaptive-verifier-witnesses.md) at `4d1c3607bf86bf5f8f434a0b12447af2f5a9acb2` uses bounded multiplicity across the entire domain. We only have uniqueness on one promise and existence on different controls. Priority remains open.
