# A small circuit for a failed prediction and the cost of trusting it

**Claim for [uniform](../../../../../../OBLIGATIONS.md).** With fresh computed wires every false transcript has a small semantic separator. Even printing the gates takes one deterministic polynomial clock. Certifying that they work, with a short proof checkable in polynomial time on all transcripts, is equivalent to $`\mathrm{NP}=\mathrm{coNP}`$. Getting such a proof deterministically in polynomial time on every failure and checking it is equivalent to $`\mathrm P=\mathrm{NP}`$. These are equivalences about a specified transcript. Choosing which transcript to use, orienting an entire length and answering one promised query have different quantifiers.

## The representation changes the result

Use the [ordinary agreement pair](https://github.com/amcnamara/research-complexity/blob/790b23967a1880989666a6c128dd671d731a0c2f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-source-scope/agreement.md) of End-of-Line. Write $R(I,w)$ for the polynomial-time witness check. On valid graphs the convention is $`P(0)=0\ne S(0)`$ and

```math
R(I,w)=[P(S(w))\ne w]\ \lor\ [w\ne 0\ \land\ S(P(w))\ne w].
```

Use the fixed dummy on malformed relation instances. Only typed queries $u=(I,C)$ count. The permitted bits are those attained by the printed Boolean circuit $C$ on valid witnesses. A bit is forced if it alone is permitted.

As in the [two orientations test](https://github.com/amcnamara/research-complexity/blob/58993f26b86f6bc2466f4e1cef4517f77de63f77/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-orientations/orientation.md#exact-proposed-use-of-the-gates), let a transcript give a bit $`b_u`$ per distinct query. It may use several lengths, both tests, arbitrary computations on earlier replies and predicates acting jointly on tuples. Fix the actual printed requests and the proposed answers, coalescing equal requests with identical replies. Conflicting replies to the same request are excluded. The two sets on the **same** raw product space are

```math
V=\prod_u\{w_u:R(I_u,w_u)\},\qquad D=\prod_u\{w_u:C_u(w_u)=b_u\}.
```

The product is over external queries. Inside one predicate each repeated wire has its actual value. Distinct queries on the same instance allow separate choices of witness, even for complementary predicates. Mixed inputs impose no further constraint. Thus $`V\cap D=\varnothing`$ exactly when at least one proposed answer is unattained. Call this event a miss. Even an adaptive transcript has the same criterion once fixed, since attainable replies along that branch can be extended to a reply function. For an empty transcript the empty tuple lies in both sets.

Allow acyclic Boolean gates with arbitrary fanout and fresh computed values, including any mixing across queries. Count the entire description including constants, indices and all dependencies. A separator is zero everywhere on $V$ and one everywhere on $D$. For a list, take the OR of its outputs. A fixed finite field also works with a nonzero test on each entry. On Boolean inputs arithmetic AND by multiplication and NOT by subtraction from one give the same small single output over any field. The verification upper bounds below use Boolean circuits or exact gates with polynomial-time evaluation.

**Printing theorem.** Write $V(w),D(w)$ for the two membership circuits. Either of

```math
H(w)=\neg V(w),\qquad H'(w)=D(w)
```

is a separator exactly on a miss. Indeed on an intersection point the two obligations contradict each other for *every* circuit. With no intersection both displayed circuits work. In the first case one extra NOT suffices given the joint verifier wire. Building from scratch uses the verifier circuits once per query and a linear number of combining gates. The second case uses the supplied predicate gates and bit tests. All costs including addresses are polynomial in total transcript length, including generation by unrolling a fixed verifier clock. Neither printer even needs to know whether there is a miss. Wire definitions must be evaluated or enforced. Permitting inconsistent internal values would change the two sets.

This also applies on the original [affine examples](https://github.com/amcnamara/research-complexity/blob/58993f26b86f6bc2466f4e1cef4517f77de63f77/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-orientations/orientation.md#an-ordinary-graph-with-many-actual-answers), directly, without adding [the helpful second query](https://github.com/amcnamara/research-complexity/blob/58993f26b86f6bc2466f4e1cef4517f77de63f77/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-orientations/layouts.md#a-single-layout-mixing-a-correct-query). Terminal monomial support after substitution cannot give a physical size lower bound here. Inlining an arbitrary network of derived predicate gates only changes the charged input or construction cost. If the network is already a DAG, no expansion into a formula is needed.

## A fixed pair of tests and an ordinary varying predicate

On $k+1$ bits, $`k\ge1`$, let $`G_k`$ have successor setting the low bit to one and predecessor clearing it. Every even vertex goes to the next odd vertex, with self proposals on missing sides. The source has a reciprocal edge to one. Each odd vertex fails the forward test and every positive even vertex fails just the reverse test. Zero passes. Hence $`R(G_k,w)=[w\ne 0]`$. These are also non-isolated endpoints. There are $`2^{k+1}-1`$ answers, with no fixed bound on their count.

Write $w=(a,z)$ with $a$ the **high** bit and $z$ a word of width $k$. Put $`e=(0,0^{k-1}1)`$. On all predicates on these graphs take the tests

```math
T_0(G_k,C)=C(e),\qquad T_1(G_k,C)=C(0).
```

The first works uniformly at every length. Constant predicates give the two anchors. For a supplied circuit $F$ on $k$ inputs print

```math
C_F(a,z)=[(a,z)=0]\ \lor\ (a\land F(z)).
```

The profile is always $01$ and its complement gives $10$. Under the second orientation a prediction of one on $`C_F`$ misses exactly when $F$ is unsatisfiable. Indeed $e$ gives zero, and a satisfying $z$ gives a valid witness $(1,z)$ of colour one. Otherwise only the source gives one. Both $V$ and $D$ are nonempty. In the satisfiable case both colours occur, so even adding the complementary query with its predicted bit leaves a joint intersection.

Include also the graph with the sole edge $`0^d\to1^d`$, self proposals on missing sides and loops elsewhere, $`d\ge2`$. On this separate recognized printing let both tests evaluate at $`1^d`$. For the auxiliary predicate $`[y=1^d]`$, both sets fix $`y=1^d`$. Give all queries the same polynomial length by a unary payload length, delimiter, payload and trailing zeros. This retains the earlier complement trick and permits arbitrary other gates mixing the two inputs. On the transcript containing the main query and this auxiliary, $`H(w,y)=[w=0]`$ works exactly on unsatisfiability. On these graphs it uses the complement of the main verifier only. No missing shared wire can explain the difficulty.

## Three verification statements

1. **Miss on the supplied transcript** is $`\mathrm{coNP}`$-complete by the reduction above and the simultaneous witness for the complement. This includes transcripts with predictions generated by the displayed fixed programs. Additional correctly answered external requests cannot destroy an existing intersection provided replies agree on repetitions.
2. **Validity of a submitted circuit** is also $`\mathrm{coNP}`$-complete. A single assignment can refute either obligation. The reduction above already works with the prescribed small circuit. There is a stronger promise version for unrestricted submissions. Fix the main predicate to $`C_*=[w=0]`$ and keep the wrong prediction one and the same true auxiliary. This is a forced input with a known miss. Submit $`H_F(w,y)=C_F(w)`$ instead. It covers $D$ and vanishes on $V$ exactly on unsatisfiability. Thus even advance knowledge that *some* separator works leaves a hard check for a particular submission.
3. **Any sound proof format** with polynomial-length complete proofs and a single deterministic polynomial-time verifier for miss exists exactly if $`\mathrm{NP}=\mathrm{coNP}`$. Necessity follows by guessing the proof in item 1. Sufficiency follows by membership in $`\mathrm{NP}`$ under that equality. One can include the printed $H$ and check its syntax against the printer. The same equivalence holds for extra proofs of validity in item 2. This is the [Cook–Reckhow criterion, Proposition 1.4 and its consequence for tautologies](https://www.cs.utoronto.ca/~sacook/homepage/cook_reckhow.pdf#page=3) applied to the explicit events. It places no lower bound on a particular derivation calculus.

If one deterministic polynomial clock must both find and verify a proof on every yes input, truncate at that bound and reject a failed verification. Soundness gives a decision procedure, hence $`\mathrm P=\mathrm{NP}`$ by item 1 or 2. Conversely under that equality the events are in $`\mathrm P`$, so a verifier can decide and use an empty additional proof. The equivalence permits choosing the proof format. It gives no unconditional separation.

## Where the obstruction ends

If the main predicate is **promised forced** and the only issue is rejecting its opposite label under that promise, any valid witness of the other colour suffices. On these graphs $e$ even supplies one immediately. This check would be unsound as an unconditional refutation on a mixed query. The first reduction uses exactly that distinction. The second reduction concerns a specified submitted circuit, even when the label is known.

Also, for these tests a *different* easy query such as $`C_*`$ can reveal the bad coordinate at the same length. Thus item 1 alone says nothing hard about **finding some** failure anywhere at a length. A transfer using that freedom needs a separate argument. All results above hold unconditionally on the indicated printed subdomain, with all predicates permitted. Extending the two tests identically by a given full uniform separator off the recognized subdomain preserves them. Existence of that extension on the full pair is a premise.
