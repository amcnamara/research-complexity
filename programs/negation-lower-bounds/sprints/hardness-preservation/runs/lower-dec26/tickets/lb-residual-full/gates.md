# A necessary gate count without an arity restriction on the supplied bits

Count ordinary binary AND and OR gates. For one vector on $m$ source bits with at most $`m-s`$ variable positions, keep only the gates computing that vector. Let $g$ be their number and $l$ the number of **distinct gate nodes** directly supplying at least one of its positions. Direct raw wires and constants are free. A gate that also feeds other gates counts once in $g$, and once in $l$ if directly used. There is no bound on depth or reuse.

**Claim.** After pinning any $C$ source bits, at least

```math
\frac{3s+l-2g}{3}-C \qquad (20)
```

free bits can each be hidden from the entire vector by fixing **at most one other free bit**. A different pin and value may be used per candidate. Each statement is on the full subcube with those pins. The simultaneous use of a positive fraction of these candidates follows separately below.

## One forest for a shared circuit

First propagate constants after the $C$ pins, bypass binary gates reduced to wires and prune unused gates. Do not duplicate gates. Each original terminal gate that disappears costs at least one removed gate. Each such gate that survives still supplies its original position. Thus the new count $`2g-l`$ cannot increase. In the next calculation use $`g,l`$ for these reduced counts. The original right side in (20) will be no larger.

Let $p$ count the distinct free raw bits supplied directly. Then $`p+l\le m-s`$. Among the remaining $`m-C-p`$ bits let $z$ be unused, leaving $`a=m-C-p-z`$ used bits. Count every input occurrence of the binary gates and one output use per distinct terminal gate. There are $`2g+l`$ uses altogether, sourced at the $g$ gates, the $a$ used bits and possibly the $p$ direct raw bits. Every gate and each of the $a$ used bits has at least one use. Denote by $`E_g`$ and $`E_a`$ their respective numbers of uses in excess of one per source, and by $`E_p`$ all uses of the $p$ direct bits as gate inputs. Then

```math
E=E_g+E_a+E_p=g+l-a,\qquad a\ge s+l-C-z. \qquad (21)
```

Let $W$ count the bits among these $a$ with exactly one use. Then $`W\ge a-E_a`$. Call them single occurrences. The other used bits among the $a$ have at most $`2E_a`$ occurrences altogether, since a multiplicity $`j\ge2`$ is at most $`2(j-1)`$.

Cut every internal wire out of a gate with at least two uses, placing a separate formal leaf at the receiving input for each cut wire. There are at most $`2E_g`$ such leaves. This yields a forest of binary expressions, with separate leaves for raw occurrences. No gate is copied. The leaves inserted at cuts serve only to count structure. They are not independent variables of the circuit.

Follow a single occurrence from its raw leaf to the root of its expression. Count it in $M$ if on the path there is a gate whose other child is a raw occurrence. In that case pin the other raw bit to zero at an AND or to one at an OR. This bit is distinct since the initial occurrence is single. The entire path to that gate has no earlier branch or output use, and the bit has no other route into the circuit. Thus the pin hides the bit from the whole vector, including every consumer of the root. It does not matter if the pin affects other subexpressions.

## Where all the other single occurrences can go

For each of the $`W-M`$ remaining single occurrences take the **sibling subtree at its immediate parent**. These subtrees are disjoint. If one were inside another, the inner one's associated single occurrence would also lie in the outer subtree. Its path would have the outer one's raw occurrence as a sibling, contrary to its exclusion from $M$. Distinct siblings here cannot be the same subtree in a forest of occurrences.

Classify these disjoint subtrees in order.

1. At most $M$ contain a single occurrence. Each such occurrence counts in $M$ by the same path argument.
2. At most $`2E_g`$ of the rest contain a cut leaf.
3. The remaining subtrees consist entirely of raw leaves from repeated or direct bits and their combining gates. None is a lone raw leaf, which would put the associated occurrence in $M$. Each consumes at least two of at most $`2E_a+E_p`$ raw occurrences, so there are at most $`E_a+E_p`$ such subtrees.

Consequently

```math
\begin{aligned}
a-E_a&\le W\le 2M+2E_g+E_a+E_p,\\[0pt]
2M&\ge a-2E=3a-2g-2l,\\[0pt]
2M+3z&\ge 3s+l-2g-3C.
\end{aligned}
```

All $z$ unused bits and all $M$ marked single occurrences can be hidden. Since $`3(M+z)\ge2M+3z`$, this proves (20). In particular the direct wire count $p$ and any sharing on the way to the outputs have been accounted for before the forest is used.

## Applying the count

If $`2g-l\le3s-\epsilon k`$ for fixed $`\epsilon\gt0`$, (20) gives at least $`\epsilon k/3-C`$ candidate positions after any bounded number of pins. This is exactly the supply used in [the simultaneous list argument](patterns.md#simultaneous-lists-despite-shared-arguments), with one additional pin per candidate. Take the common list length small enough for all vectors under consideration. The resulting bounded tests replace the tests in [the embedding](embedding.md) and [the comparison](swap.md). Their truth fixes the entire vector against a toggle at the candidate on the pinned subcube, with no long groups to check.

In particular, in any putative exact construction with constant losing score, at least one high word needs

```math
2g-l\ge3s-o(k) \qquad (22)
```

along any unbounded sequence of successful lengths. Here ignore its constant slots, including the at least $s$ ones, and count gates feeding the remaining slots. Otherwise there is a subsequence with a fixed positive shortfall for all high words, so all admit simultaneous masking. The sole extra control needed is the cheap score threshold as in [the previous local reduction](https://github.com/amcnamara/research-complexity/blob/1167e4436ba37a1a27d7ac304337ff5c72258843/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-local/result.md#positive-circuitry-around-the-local-answers). The case with no high word uses a dummy constant observer.

The total preprocessing DAG must therefore have at least $`3s/2-o(k)`$ gates. We take the maximum over words and never sum their potentially overlapping costs. This is a necessary linear cost in $k$ for the unrestricted preprocessing question. It remains far below the allowed $`n^A`$.
