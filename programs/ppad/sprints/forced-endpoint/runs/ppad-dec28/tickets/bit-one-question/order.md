# Choosing the question before the reply

[Models and partition criterion](pairs.md) · [Marked graph argument](marked.md) · [Boolean identities](Order.lean) · [Replay tests](order.py)

## An ordinary equality

Let $U$ consist of the total bit languages obtained from **one unanimous graph**. On every input its polynomial-time constructor must produce a valid-source graph whose eligible endpoints all have the desired first bit. Witnessing an endpoint gives $`U\subseteq\mathrm{NP}\cap\mathrm{coNP}`$. Polynomial-time bits are in $U$ using one edge and loops. Write $`E_{\parallel}`$ for the version of $`E_1`$ with a question fixed before the graph reply. The decoder may still use both replies. Write $`\mathcal A\triangle\mathcal B`$ for the languages obtained by XOR of one bit from each class.

```math
 E_{\parallel}
 = U\triangle\mathrm{NP}
 = E_1\text{ with a unanimous graph on every input}.
```

For the last model, compute the decoder's default $`d_z`$ on a negative answer to the question for bit $z$. Relabel the graph by this bit using the [literal encoding](pairs.md#conventions-and-comparisons). Its new label is unanimous. The event that some eligible endpoint has a positive branch question and a change in the output belongs to NP. Guess that endpoint, verify its incidences by evaluating the proposals and their reverse tests, and check an accepting witness for its actual question. Unanimity of the original bit makes this the right event for every reply. This works even for an adaptive question. In the other direction the XOR is directly available with a question fixed in advance, using a unanimous graph.

For the remaining inclusion, take a parallel machine. On input $x$ let $`r_z`$ mean that graph reply $z$ is obtainable, and $q$ that the one fixed NP question is positive. These are NP predicates. Compute both columns of the final decoder by simulation, $`d_z`$ on no and $`e_z`$ on yes. Consider three cases determined solely by those four polynomial-time bits.

1. If $`d_0=d_1`$, use this constant as the graph label. The flip event is $`q\land\exists z\,(r_z\land e_z\ne d_z)`$. When $q$ holds, every reachable yes output agrees.
2. Otherwise if $`e_0=e_1=c`$, label by $`1-c`$. The event is $`q\lor\exists z\,(r_z\land d_z=c)`$. On yes the answer must be $c$. On no the reachable defaults agree, so the second disjunct detects exactly the need to flip. Both tests enter positively.
3. Otherwise each column takes opposite values on the two bits. Whatever the actual $q$, correctness forbids both bits from being reachable. Relabel by $`d_z`$ and use the event in case 1.

The graph after relabelling is always unanimous. All event tests can be combined into one NP set by using the same polynomial-time case split in the verifier. The proof requires neither determining the reachable set in preprocessing nor certifying a negative answer. By the [normal forms](pairs.md#conventions-and-comparisons),

```math
 T\subseteq E_{\parallel}\subseteq E_1\cap S_1,
 \qquad E_1\cup S_1\subseteq\mathrm{DP}\cap\mathrm{coDP}.
```

These statements also hold with a shared oracle. For adaptive $`E_1`$ the actual column can depend on the graph bit. In the [marked example](marked.md#one-finite-block), a mixed graph on a marked block receives opposite truth values on the two branches. Case 3 would then infer unanimity incorrectly.

## A certified default that the graph cannot supply

Use the shared Boolean oracle convention of [the first separation](marked.md). All targets below have value zero outside $`1^m`$ for $`m\ge3`$. In a block with tag 01 and prefix $`1^m0`$ after the tag, a type bit selects either two banks $`X_0,X_1`$ or one bank $Y$. The former type uses a bank bit, then an $m$-bit cell index. The latter uses just the index. Each bank therefore has $`2^m`$ cells. Exactly one cell in the two $X$ banks together is marked. Write $b$ for its bank. Independently $Y$ is empty or contains one mark. Define the answer of language $H$ to be

```math
 b\oplus [Y\ne\varnothing].
```

The default has unambiguous certificates for both values, and the flip has an unambiguous yes certificate. Thus $`H\in S_1^O`$ for any such oracle, even with these extra restrictions.

Fix one proposed $`E_1^O`$ implementation of $H$, with a polynomial clock for the full machine and another for the NP verifier on the questions it can write. Hold the rest of the oracle fixed. Suppose it works for **every legal filling** of one sufficiently large block.

* First leave all three banks blank. This is only a device to pin some queries. Even here construction must give a well-formed source-valid graph. Otherwise preserve its construction transcript and source checks, including $`P(S(0))`$, by placing the unique $X$ mark away from the inspected cells. This gives the same failure on a legal filling.
* Therefore there exists an eligible endpoint $u$ on the blank by degree parity. Fix any one and its first bit $z$. Record every oracle call used for construction, source checks and verifying this particular endpoint. For the last test one can evaluate $`S(u),P(u),P(S(u)),S(P(u))`$ and compare the results with $u$. Record also the generation of the question given $z$ and both deterministic postprocessing simulations for hypothetical no and yes. Let $d$ be the output on no. A skipped question can be treated as having two identical outputs.
* Put a single $X$ mark in bank $`b=1-d`$ outside these reads, leaving $Y$ empty. On this legal block $u$ remains eligible with the same bit, the same question and the same table. The output must differ from $d$. Consequently the question must have an accepting verifier path, and the yes output must equal $b$.
* Put one mark in $Y$ outside **both** the original reads and those on this accepting path. The latter may have inspected the new $X$ mark. Every answer on both transcripts is preserved, the same endpoint is eligible and the question is still positive. The required answer has changed to $`1-b`$. This contradicts correctness for the frozen reply, irrespective of new endpoints and new paths.

For explicit accounting, bound the recorded deterministic reads by $`p(m)`$ and accepting-path reads by $`q(m)`$. Polynomial clocks may truncate all runs, including on hypothetical replies and the auxiliary blank. Complete missing decision outputs arbitrarily on timeout, leaving a malformed construction as a failure. A polynomial bound on printed width and wiring makes the constant number of circuit evaluations polynomial, including oracle arities. The verifier clock is composed with the question-length bound. Hence $`2^m\gt p(m)+q(m)`$ suffices. The selection of $u$ is existential in the argument. The candidate receives only its bit. There was no assumption that the construction had to expose the hidden bank, keep a particular orientation or preserve any given graph.

## The price of a unanimous starting bit

Use tag 10 and the same unary prefix. The two types here are graph rows as in [the marked construction](marked.md#one-oracle-and-one-total-language) and a single $Y$ bank as above. Always use a single path from $`0\to1`$ with loops elsewhere and allow at most one independent mark in $Y$. Define $K$ to be its terminal first bit XOR $`[Y\ne\varnothing]`$. This belongs to $`E_{\parallel}^O`$ even with a unique eligible endpoint, and hence to $`S_1^O`$.

Suppose a deterministic default $d$ and NP flip event $J$ give $K$ for every legal filling. Start with empty $Y$ and answer the default computation's row reads by the [unread-tip adversary](marked.md#the-path-lower-bound-for-the-literal-first-bit). Fix a whole row at the first access to any of its bits. After at most $`p(m)\lt2^{m-1}-2`$ calls, complete the path with terminal first bit $`1-d`$. This is a legal input. There must be an accepting path for $J$. If $`2^m\gt p(m)+q(m)`$, a fresh $Y$ mark preserves both computations and changes the required answer. This defeats every one-query orientation, including constant outputs and choices made after arbitrary polynomially many direct oracle probes.

## Simultaneous consequences

Give tag 00 to the language $M$ of [the marked construction](marked.md), tag 01 to $H$ and tag 10 to $K$. Default to one-edge paths, the first cell of $`X_0`$ and no optional markers. Interleave the following three effective enumerations, all with polynomial clocks.

* For $M$ use triples of NP oracle verifiers for the two values of the default and the flip.
* For $H$ use every graph constructor with its question generator, postprocessor and NP oracle verifier.
* For $K$ use pairs of deterministic default machines and NP oracle verifiers.

At each stage take $m$ larger than all previously frozen lengths and sufficient for that stage's inequalities. All strings in the new block are fresh. With all other unfrozen blocks set to their legal defaults, some legal filling defeats the proposed machine. Choose one by finite enumeration, evaluating all relevant paths and, for the graph machines, all eligible replies. Freeze all strings up to a length containing this whole block and every possible oracle question at this stage, including on verifier paths and hypothetical histories. This can be done by clock bounds. Preserve complete legal assignments whenever only part of a default block is frozen, by leaving its remaining cells at default. Use zero on unused strings. This defines one recursive oracle $O$, since lengths increase without bound and every stage is effective. All machines can query all tags.

The following statements therefore hold **at once**.

```math
\begin{aligned}
 K&\in E_{\parallel}^O\setminus T^O,\\[0pt]
 M&\in E_1^O\setminus S_1^O,\\[0pt]
 H&\in S_1^O\setminus E_1^O .
\end{aligned}
```

Thus $`T^O\subsetneq E_{\parallel}^O\subsetneq E_1^O`$, and the adaptive graph class and the single-valued strong class are incomparable. Their union is strictly below $`\mathrm{DP}^O\cap\mathrm{coDP}^O`$. Indeed, choose $M$ on prefix zero and $H$ on prefix one, rejecting the empty string. The complementary difference representations combine by the prefix test. Membership of the combined language in either smaller class would put both restrictions there by prefixing. This gives no equality claim for the intersection. The tally examples themselves take one advice bit per length, so this argument concerns uniform computation. All strict comparisons in this section are relativized.

## Verification

[Order.lean](Order.lean) checks both the unanimity and XOR assertions for the parallel decoder with `by decide`. The theorem `columns` has no axioms. The final positive-event contradiction `flip` uses `propext`. The choice of supports, extraction of an endpoint, resource bounds and oracle stages are hand arguments. [order.py](order.py) checks all 96 nonempty reply profiles for the parallel problem. There are 44, 20 and 16 valid profiles in the three cases respectively, including 16 mixed profiles overall. With banks of size four, at most two pinned cells and one accepting-path read, it checks 536 first changes and 21,504 replays. In 1,792 replays the accepting path reads the new $X$ mark. These are finite support checks. Use Lean 4.19.0 with the [same setup](pairs.md#verification).

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-one-question
python3 -B -Werror "$d/order.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Order.lean")
```
