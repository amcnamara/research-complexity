# Why looking at every occurrence costs some region size

The [assembly](assembly.md) uses groups of two designated site flags on disjoint connected logical regions. It asks for **every** physical occurrence of one flag to be far from **every** occurrence of the other in the original host. Here is a limitation of that particular test even if we ignore edges that can never occur in a matching.

Take $`b\to\infty`$ with $`(\log b)^2=O(\log h)`$ and $`t=\lfloor c h/(b\log b)\rfloor`$ for sufficiently small fixed $`c\gt0`$. This control assumes the [earlier sufficient construction](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/upper.md), specifically its placement through [the final transfer](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/transfer.md#all-sizes-and-slot-positions). The necessary estimate (7) is independent of that premise. Carry over $`n,N,w`$ from the assembly. Here $`w=\Theta(\log b)`$.

**Claim.** In a modified positive wire projection realizing exactly the same AND of whole copies, any such test with distances tending to infinity has at most $`O(N/\log w)`$ disjoint regions.

Indeed, take $`k=\lfloor(\log_2 w)/6\rfloor`$. In each logical copy list every unordered pair of distinct sites at unit-graph distance at most $k$. The total list has size at most

```math
N(1+8+\cdots+8^k)=O(N\sqrt w)=o(h).
```

There are $`\lfloor\sqrt{h/C}\rfloor^2=\Theta(h)`$ physical points. Assign a different point to each listed pair. The transfer uses at most fourteen old indices at each physical point out of more than twenty. For a listed pair with flags $`x,y`$, use three of the unused indices $`a,b',c'`$ at its point. Keep the high twins on all three. In the old cycle cover put $x$ on $`a\to b'`$ and $y$ on $`a\to c'`$. Pin the two reverse arcs high. These stays exist for every pair of indices. Use one color per arc and keep all other external positions of these indices low. Retain the original high internal path pins.

This isolated three-label block always has its loops. Whenever one of the displayed flags is high it can instead take that transposition and the other loop. Thus every tuple has the original output, and each extra occurrence is usable on a matching whenever its flag is high on an accepting tuple. Both new occurrences have a left port on the path of $a$. The distance along that path is bounded by a constant of the fixed sequence. This remains true after deleting pins set low. The construction spends two occurrences and two reverse pins per listed pair in actual slots.

Consequently any pair satisfying the distance requirement must have unit-graph distance greater than $k$. A connected region for it has at least $`k+2`$ sites. Counting the disjoint sites proves the claim. With the same hypothesis, (9) and the greedy step of the assembly therefore have the right order in this regime for a distance test on **all** occurrences.

This example is at the already available density. Its added occurrences are removable without changing the function. The next test is whether restricting to occurrences indispensable for the identity, or to those unavoidable under specific logical pins, can improve the region count. A restriction that removes different occurrences on different tests must justify the common physical charge anew.
