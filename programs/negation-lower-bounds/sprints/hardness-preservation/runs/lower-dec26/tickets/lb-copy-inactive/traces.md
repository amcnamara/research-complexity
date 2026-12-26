# A charge visible on accepting inputs alone

[The exchange](repair.md) lets us vary full smaller matching words using the universal tests. We can count gates on **accepting words only**, even though the obstruction to correctness uses rejecting words. Many gates could respond in different ways to a single failure while behaving identically whenever all factors accept.

## A positive simulation from traces

Suppose a positive binary DAG on $n$ variables feeds the slots of an arbitrary increasing Boolean function. Denote the composite by $f$. Fix any nonempty set $Y$ of accepting inputs. For each signal $g$ take its trace

```math
A_g=\{y\in Y:g(y)=1\}.
```

Let $u$ count **distinct** proper traces of OR gates whose two child traces are incomparable by inclusion. Omit the trace $Y$. Let $d$ count distinct slot traces other than $`\varnothing`$ and $Y$. Let $p$ count the **minimal** slot vectors attained on $Y$ under coordinatewise order. Repetitions of a trace, even at unrelated locations in the DAG, cost nothing in these counts. Write $`w=n+u+2`$.

There exists a positive binary circuit on the same variables with size

```math
O\!\left(w^4+wp\right),\qquad p\le 2^d,
\qquad (14)
```

that accepts $Y$ and is below $f$ everywhere. Thus it computes $f$ exactly if $Y$ contains every minimal true input. The entire original DAG can be used to **prove** correctness. Only traces on $Y$ enter the count.

**Constraints.** Make one index for each input, for each of the $u$ traces and for both constants. Give index $i$ its set $`S_i\subseteq Y`$ and bit $`z_i`$. For any trace $A$ put

```math
H_A(z)=\bigwedge_{i:A\subseteq S_i} z_i .
```

This is increasing with respect to inclusion of $A$. For inputs and constants start $z$ at the supplied bits. Start all other entries at one. For every OR with incomparable children of traces $B,C$ take the index $i$ for its union, using the one index for $Y$ when appropriate. Impose

```math
z_i\le H_B(z)\lor H_C(z).
\qquad (15)
```

Distribute the OR. This adds just inequalities $`z_i\le z_j\lor z_k`$ for all $`B\subseteq S_j`$ and $`C\subseteq S_k`$. Even if many gates with the same union have different child traces, there are at most $`w^3`$ triples in total. Equal traces at an input and an OR can have separate indices. In fact take **all** triples with $`S_i\subseteq S_j\cup S_k`$. They include the required inequalities and preserve every membership vector.

**Settling the bits.** At each step AND each old bit with every right hand side for it, all at once. Any strict step makes a further bit low. After $w$ steps all constraints hold. This is an acyclic positive circuit with $`O(w^4)`$ gates. Denote the final vector by $z$. For $`y\in Y`$ the vector of true memberships $`[y\in S_i]`$ starts below or equal to the initial vector and satisfies every constraint. It stays below $z$. In particular $`H_A(z)=1`$ whenever $`y\in A`$ on that input.

On **any** input $x$, evaluate each signal conceptually as $`H_{A_g}(z)`$. This value is at most the actual signal at $x$, by induction in the original DAG.

* At an input or a constant the meet contains its own index, which can only have decreased.
* For AND, the parent trace lies in both child traces. For comparable OR, the parent trace equals a child trace.
* For an incomparable OR, the meet contains its union index. Inequality (15) applies there, including the case of union $Y$.

Hence every conceptual value is exact on $Y$. Just identifying gate outputs with the same trace without enforcing (15) could lose the inequality on a rejecting input.

**Output.** For each minimal observed vector take the AND of the conceptual values for its high positions. OR these $p$ terms. This accepts $Y$ since every observed vector dominates a minimal one. A true term implies that the actual slot vector dominates a vector attained on $Y$, hence $f$ accepts by monotonicity. Expand **each term** to a single meet over at most $w$ indices, removing duplicates before building any gates. This costs $`O(wp)`$. Only the $d$ nonconstant slot classes distinguish observed vectors. This proves (14). The final function itself is never assumed easy. See [the comparison with fusion](comparison.md#charging-traces) for the underlying method and [the finite verification](Closure.lean) for the simulation of the gates.

## Consequence of testing every realization

Apply (12) to $`G=F_h(P)`$. Fix **any** one smaller block, setting all others to **any** accepting inputs. For the exact identity one can also use a full block at the original side. Write $\ell$ for the side under consideration and choose $Y$ to be all accepting inputs of that block. The [matching bound](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots) with its [review](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-matching/review.md#descent-and-the-fixed-host) gives a fixed $`c\gt0`$ such that

```math
2^{c\ell}\le O\!\left((3\ell+u+2)^4+(3\ell+u+2)p\right).
\qquad (16)
```

Here $P$ still has arbitrary sharing across blocks and slots. The same conclusion holds using only the minimal accepting words for the traces. In particular, for all large $h$ at least one of the following holds in **each** such context.

* There are at least $`2^{c\ell/2}`$ minimal observed slot vectors, hence at least $`c\ell/2`$ distinct nonconstant slot traces.
* Proper incomparable unions in the preprocessing have at least $`2^{c\ell/5}`$ distinct traces. Each such union has an accepting witness where both children are low and two more accepting witnesses where opposite children alone are high.

In the second case this count is a positive power of $h$ even after (12). A map controlling just one physical edge has $`p=1`$ because its observed slot vectors are totally ordered. For example, in [the local checker](sound.md) a change to one smaller input affects only $`O(b)`$ local gates before the final conjunction. It cannot satisfy all the universal tests. This exclusion allows arbitrary numbers of additional gates which are constant on accepting inputs and change on rejecting inputs.

## A simultaneous restriction and what it does not bound

Let $`T=t-k`$ after the exchange, let $s$ be the size of $P$, and include the $`3h`$ slot positions in addition to the gates when counting changes. Start with all $T$ smaller blocks high. Visit them in any order. At step $i$ use the earlier accepting choices and leave all later blocks high. Choose an accepting input for block $i$ maximizing the number $`B_i`$ of gates and slot positions falling from one to zero. Each signal only decreases over the entire sequence. Therefore

```math
\sum_i B_i\le s+3h.
\qquad (17)
```

For $`s=O_\delta(h)`$, a majority of these contexts have $`B_i=O_\delta(b)`$. At each step (16) still holds. If $`p\lt 2^{c\ell/2}`$ for a fixed positive fraction of all steps, select one actual gate per counted union there. Some one gate must serve at least $`\Omega_\delta(2^{c\ell/5}/b)`$ different blocks by summing incidences and dividing by $s$. This rules out small incidence across such contexts even when fan-out is unbounded.

Furthermore, in each step with both small $p$ and small $`B_i`$, under **any** probability law on accepting words the sum of the probabilities of a low output at these selected gates is at most $`B_i`$. Every selected gate starts high because its trace is nonempty. At least half of them each have low probability at most $`2B_i/u`$.

The sum in (17) does not count all the gates that could drop on **different** accepting inputs. For example, on words with one high bit in each of $a$ pairs, take the OR of one chosen bit per pair, for all $`2^a`$ choices. Only one such OR is low on each word. Building also the nonempty prefixes of all these ORs incurs just one low prefix of each length on that word. Thus many different proper unions can coexist with a small maximum number of simultaneous losses. This example concerns the counting inference alone. It supplies no matching identity.
