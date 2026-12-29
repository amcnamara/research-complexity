# A unique colour certificate survives a second path

UNIQUE · [Promise obligation](../../../../../../OBLIGATIONS.md) · Candidate proof · [Lean](Multiplicity.lean)

**Finding.** With exactly three other endpoints the extra source alone certifies the bit unambiguously. It is on the *other* path. In fact the decision problem with one other endpoint reduces to the one with three, with vertex width $`10m+2`$ and locality at most $K+2$. The [stronger construction](lift.md) keeps the same locality for $`K\ge2`$ at width $15m+4$. The [neighbourhood tests](neighbourhoods.md) isolate exactly what is lost for sink witnesses. No time lower bound is assumed or established.

## What the verifier counts

Follow [the control](../../../../../../CONTROL.md) at revision `0672388456494e1a404a210718f85dd660b7e53b`. Each vertex is an $m$-bit string. The two printed maps $S,P$ have at most $K$ input bits per output, for fixed $K\ge1$. Charge all $N$ bits including wiring. Count $`u\to v`$ just when $S(u)=v$ and $P(v)=u$. Require $`s=0^m`$, $P(s)=s$, $`S(s)\ne s`$ and $P(S(s))=s$. Write $`D_t(K)`$ for the promise of a well-formed source-valid instance with exactly $t$ other endpoints, all of one first bit $b$. The required answer is $b$, with either answer allowed elsewhere.

For each claimed bit $c$, guess one $m$-bit vertex $v$, require $`v\ne s`$ and $`v_1=c`$, and test its type. Incoming means $S(P(v))=v$, outgoing means $P(S(v))=v$. A sink has only the first, a source only the second. Take their disjunction for the endpoint test. Check syntax and the source first. These are deterministic polynomial-time checks given the guess, with four map evaluations for the candidate and unrestricted access to the description. Truth table lookups are local, but the equalities compare whole words. There is no sampling, reachability test or verification of the promise. The length can be reduced to $m-1$ guessed bits by supplying the claimed first bit.

For the true bit the numbers of accepting vertex strings are as follows. Every entry for the opposite bit is zero.

| Promise | Endpoint | Sink | Source other than $s$ |
|---|---:|---:|---:|
| $`D_1(K)`$ | 1 | 1 | 0 |
| $`D_3(K)`$ | 3 | 2 | 1 |
| $`D_{2j+1}(K)`$ | $2j+1$ | $j+1$ | $j$ |

Indeed $S$ bijects vertices with outgoing edges onto vertices with incoming edges, with inverse $P$. Removing the intersection deletes loops, cycle vertices and path interiors from both sets. Isolates were in neither. Thus if there are $j$ additional sources, there are $j+1$ sinks. The known source begins one finite path since a first repetition would give it a predecessor or give an interior vertex two predecessors.

Consequently each **separate exact promise** lies in $`\mathrm{PromiseUP}\cap\mathrm{coPromiseUP}`$. Choose the sink test at one and the extra-source test at three. A second unambiguous verifier for known $t$ guesses a strictly increasing list of $t$ other endpoints in $tm$ bits, or just the $j$ extra sources in $jm$ bits if $j\ge1$. Distinctness and the promised count ensure completeness of the list. For three, the increasing pair of sinks also works in $2m$ bits.

On the **untagged union** of one and three the sink test gives one or two witnesses and the endpoint test gives one or three. The source test misses the one case. Guessing which promise holds does not certify that guess. The same endpoint test can also have arbitrarily many witnesses off either exact promise. Hence this reasoning gives no total-language UP claim and settles no general unambiguity question for the union.

## Which lower-bound steps use uniqueness?

* A deterministic polynomial-time separator on all descriptions would give a verifier with no guess for either promised answer. Trying to exclude short unambiguous certificates already fails on both exact promises. Conversely, excluding every such separator at a fixed $K$ on either promise would put the total NP language “has a red endpoint other than the valid source” outside P. This uses only existential agreement. It would also exclude deterministic polynomial time for a problem unambiguous on both promise sides.
* A local sink test certifies the **terminus of the path from zero** at one. At three the two sinks pass the same test. In the control $`0\to4,\ 5\to6`$ on three bits, the extra source is $5$ and the terminus is $4$. The second path cannot affect the colour. It prevents inferring which sink was reached from its endpoint type.
* Permuting a chosen coordinate into first position and conjugating both maps preserves locality, source and endpoint types. At one, every such instance remains promised and all answers are coordinates of the same sink. A separator of time $T(N)$ would therefore imply a full unique-witness bound of $`m(T(N)+\mathrm{poly}(N))`$ by the coordinate projections. At three, some coordinate separates two distinct endpoints. Its projection leaves the agreement promise. In the control, both remaining coordinates are mixed and setting both free answers to one gives $7$, a loop. Uniqueness is used at **promise preservation across projections**, before any cost estimate for the reconstructed witness.

## A transfer that keeps the colour

Here is a uniform map on printed instances, independent of the bit and the locations of the endpoints. In fact it sends $`D_t(K)`$ into $`D_{3t}(K+2)`$. It retains every original component and inserts one isolated **edge** per other endpoint. Its only additional vertices incident to edges are the two ends of each inserted edge.

Build a straight-line Boolean circuit $C(x)$ testing $`x\ne s`$ and exclusive-or of the two mutuality equalities. Use $4m$ table gates for $S(x),P(x),P(S(x)),S(P(x))$, then $2m$ coordinate equivalences, three binary reductions of length $m$ (two conjunctions and one disjunction of input bits), one exclusive-or and one conjunction. Thus there are $`g=9m-1`$ gates of fan-in at most $`\max(K,2)`$. An empty list of reduction gates at $m=1$ passes through its input. Write $z$ for the $g$ proposed gate bits in evaluation order. Let $`F_x(z)_i`$ apply gate $i$ to its named input bits of $x$ and earlier bits of $z$. It updates all gates in parallel. By induction along the circuit there is exactly one fixed vector $`z^*(x)`$, with last bit $C(x)$.

The new vertex is $`(x,a,h,z,d)`$, where $a,h,d$ are single bits. The first bit is still $`x_1`$. Write $`B(x)=(x,0,0,0^g,0)`$. At tag $a=0$ let the successor be $B(S(x))$ and the predecessor $B(P(x))$. At tag $a=1$ use

```math
\begin{aligned}
S'(x,1,h,z,d)&=(x,1,1,F_x(z),\neg z_g\land\neg d),\\[0pt]
P'(x,1,h,z,d)&=(x,1,0,z,d).
\end{aligned}
```

There are no edges between tags. Both proposals at tag zero land in the base, so *both* ends of every mutual edge there are canonical. This retains exactly the old graph on $B(x)$, including its valid all-zero source. A mutual edge at tag one must start at side zero and end at side one with the same $x,z,d$, by the backward proposal. The forward proposal then requires

```math
z=F_x(z),\qquad d=\neg z_g\land\neg d .
```

The latter has no Boolean solution when the output is zero, and forces $d=0$ otherwise. This proves both directions, including inconsistent assignments. The added path has source and sink of the original endpoint colour. Every answer projects to an old answer. Mixed colours also remain mixed.

The width is $`m+g+3=10m+2`$. Each new data bit reads the tag, the old map inputs for that bit and the corresponding data bit. Gate bits read the tag and one gate's inputs. The final check reads three bits. Thus $K+2$ suffices, including $K=1$. There are two maps of this width with at most $K+2$ names and $`2^{K+2}`$ table bits per coordinate. The resulting length is $`O_K(m\log(m+1))=O_K(N)`$ in the fixed-width format. Tables can be printed by enumerating the constant-size supports, in deterministic polynomial time on the description. No vertex search is used.

In particular a polynomial-time separator for three at $K+2$ would give one for one at $K$ by precomposition, with parsing and a default answer on malformed inputs. The same implication holds for polynomial-size circuits by hardwiring the polynomial-time translation and using the target sizes up to the linear length bound. Therefore **a lower bound for one transfers to three** in the respective model. This proof does not transfer a lower bound in reverse, hold locality numerically fixed, or prove hardness of the initial family.

## Verification and comparisons

[Multiplicity.lean](Multiplicity.lean) proves the cardinalities from the two maps, singleton conclusions, uniqueness of the gate trace and the full mutual-edge equivalence. It uses lists with the newest gate first, so the head is the output. The edge theorem even permits arbitrary list lengths as inputs. Every incident list has the circuit length. Gate arities, size accounting, colour projection and complexity consequences are hand arguments. With Lean 4.19.0, `#print axioms` reports `propext`, `Classical.choice` and `Quot.sound` for the counting results, and only `propext` for `fixed` and `edges`. Replay from the checkout with its Mathlib path.

```sh
file="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-multiplicity/Multiplicity.lean"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$file")
```

* [van Melkebeek and Prakriya, SIAM J. Comput. 2019, section 2.1, p. 985](https://pages.cs.wisc.edu/~dieter/Papers/r-ul-sicomp.pdf#page=7) give the on-promise convention for unambiguous acceptance. No isolation theorem is required here.
* [Ghosh, Goldberg and Hollender, v1, 8 December 2026, Definitions 2.7–2.8](https://arxiv.org/pdf/2612.13114v1#page=8) define Unique-End-of-Line and UPPAD for full search with arbitrary circuits. Their output convention allows a mismatch, so one cannot just pass along isolated vertices. The comparison here uses exact mutual edges and a bit on a promise. We use no search hardness assumption.
* [Liao, Sotiraki and Zampetakis, v1, 8 December 2026, Definition 3.7 and proof of Theorem 3.11, Lemma 3.12](https://arxiv.org/pdf/2612.13413v1#page=10) give the exact convention and the local fixed-point check that flips a failed flag. The construction above uses that idea for the output bit and gate equations for a canonical transcript. It counts the added paths exactly. Their general search completeness statement alone supplies no common colour or multiplicity guarantee.

The comparisons concern definitions and methods. The counting argument is elementary. The reduction is a derivation here with priority and independent review open.
