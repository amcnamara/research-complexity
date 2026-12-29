# When can separate bits select one endpoint?

**Finding.** A full selector immediately gives the common bit. Reading that bit on all coordinate swaps reconstructs an endpoint for every legal completion **exactly in the unique-answer case**. With multiple answers, even a single deterministic completion can give individually witnessed bits whose concatenation is a loop. The [adaptive test](observations.md) gives a stronger obstruction for decoders with limited access to the printed graph.

The [two colour embeddings](colour.md) give the separate PPAD consequence. Full selection retains exact search on either promised side alone. Deciding the bit on that same side is constant. This comparison does not decide whether a general reduction from selection to the two-sided promise exists.

## Two different quantifiers

Write $E$ for the set of genuine endpoints other than the designated source, as in [the model](colour.md#model-and-quantifiers). The exact objective accepts any one of them, including an additional source. If $`\pi_j`$ takes coordinate $j$, then one Boolean completion on a valid description must return an element of $`\pi_1(E)`$. This follows for mixed descriptions too, since both bits occur. A full selector followed by projection therefore works with one call on the original description and $O(m)$ output handling. It need not choose the same type of endpoint on any two inputs.

Consider the reverse proposal on a **promised** input. For each $`1\le j\le m`$, conjugate both maps by the transposition of coordinates $1,j$, including the identity for $j=1$. This fixes zero, transports all mutual edges and keeps the same locality $K$. It gives a new complete description by permuting output records and renaming the inputs, preserving the table argument order. Ask one separator on each description and concatenate its replies. Let $a$ be the resulting word. Distinguish

```math
\forall j\ \exists x\in E:\ a_j=x_j
\qquad\text{and}\qquad
\exists x\in E\ \forall j:\ a_j=x_j.
```

The first is guaranteed. The second is necessary and sufficient for this decoder. It concerns the **bits** being compatible. Even if calls had hidden witnesses, those witnesses themselves need not coincide.

**Exact range.** Across all deterministic completions, possible words are precisely

```math
\prod_{j=1}^m\pi_j(E).
```

Containment follows from the first quantifier. For the reverse, consider any varying coordinate $j$. In query $j$ the endpoints are constant at position $j$, which now holds the original common bit. Every other query leaves position $j$ varying. Thus each mixed query differs from every other one even as a mutual graph. Any prescribed choices at these finitely many mixed strings extend to a single total completion. There is no need to allow two answers on the same printed string.

If $d$ positions vary, the product has size $`2^d`$. It contains $E$, whose size is positive and odd by the degree sum. Equality holds exactly when $d=0$, equivalently $`|E|=1`$. On an unrestricted source-valid input first use the blue embedding and swap its fresh constant coordinate with each old coordinate. Dropping the constant gives the same product criterion.

**Cost and scope.** Use exact deterministic answers with no recognition of mixed queries. Each of the $m$ nonadaptive calls has length $N$ in the fixed-width format, for $mN$ transmitted bits and $m$ returned bits. Even rebuilding each query with sequential scans gives $`O_K(mN^2)+mT(N)`$ time for a separator with all-input time bound $T$. The optional embedding changes each call length to $`O_K(N)`$. Uniqueness makes every call promised. For multiple endpoints, a requirement to issue only promised queries already fails at the first varying position. Allowing arbitrary mixed outputs postpones the error until the first prefix lacking a joint witness. If any polynomial-time separator exists, patching finitely many mixed strings preserves polynomial time and all promised answers. Hence one cannot rescue this decoder by assuming the same polynomial-time machine on every call. This argument does not exclude the existence of a specially chosen completion that works.

## Three answers and a failed prefix

Use the [three-bit control at the starting revision](https://github.com/amcnamara/research-complexity/blob/42aa24a52fe90123a9fdf7eb7d71019900045588/programs/ppad/CONTROL.md#cases-every-proposed-transfer-must-survive). The nonloop edges are $`000\to100`$ and $`101\to110`$. Set each unspecified proposal to self. Full tables have $K=3$. Take the same completion on every input, returning one exactly when there exists a red answer, rejecting invalid descriptions. This is a mathematical example of a completion with no efficiency claim.

| Swapped position | Other endpoints after swapping | Reply |
|---|---|---|
| $1$ | `100`, `101`, `110` | $1$ |
| $2$ | `010`, `011`, `110` | $1$ |
| $3$ | `001`, `101`, `011` | $1$ |

The original prefix `11` is witnessed by `110`. The final bit one is witnessed by `101`. Their concatenation `111` is a loop. A two-bit graph has at most two strings on either side, so oddness prevents such a promised counterexample on fewer than three bits.

**What would suffice instead?** For a realized prefix $p$, let $`E_p`$ contain exactly the original answers extending it. A polynomial-cost transformation on every nonempty $`E_p`$ whose allowed replies are contained in the next-coordinate projection of $`E_p`$ would preserve extendibility by induction. It may freely return either bit when both extensions occur. Without needing the same witness on successive calls, $m$ such transformations of polynomial printed length at one fixed locality would suffice. The transformation must preserve source validity and handle disconnected components. The swaps keep using all of $E$. Neither they nor the fixed-colour embeddings give this additional restriction.

See [adaptive observations](observations.md) for the distinction between relabelling all original endpoints and changing the set on which agreement is required, and [verification and prior scope](evidence.md) for replay.
