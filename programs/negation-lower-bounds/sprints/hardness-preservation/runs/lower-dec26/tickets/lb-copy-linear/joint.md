# Charging a cut on the same sparse tests

[Counting control sections](sparse.md) and [charging the certificate cost of a cut](cuts.md) can be done for the **same** experiments. This rules out a combination that passes the two separate numerical requirements.

Let $`D_0=\log_2 b`$, $`J=\log_2 D_0`$, $`m=\lfloor hJ^3/D_0\rfloor`$ and $`B=\lceil D_0^2\rceil`$. Choose **any** realization $U$ from [the sparse test](sparse.md) for the prescribed path length bound. In **any** implementation of the exact identity (2), cut an arbitrary set of signals and use independent bits $v$ on their outgoing wires as in [the cut test](cuts.md#removing-shared-signals-at-the-cost-of-positive-certificates).

* Let $q$ count a common binary positive computation on $z$ of every nonconstant remaining slot section with $`u\in U`$ and arbitrary $v$.
* Count by $`e_B`$ the distinct remaining slot functions having more than $B$ nonconstant sections under these same controls. We may identify functions that agree on this domain.
* Let $r$ bound the union of sites necessary to certify the cut values against lowering as in (8), now only for $`u\in U`$. This refers to the original circuit on actual inputs. The certificate can be chosen after the input.

Then

```math
\frac{q}{hJ}+\frac{r+e_B}{m}=\Omega_\delta(1).
\qquad (13)
```

In particular (13) permits an implementation with extensive sharing, arbitrary dependence on all sites and many possible sections in the original map. The obstruction applies when a single choice of realization and cut makes both terms small, even if the remaining gates can be arbitrarily expensive on controls.

## Proof

Otherwise take a subsequence with $`q=o(hJ)`$ and $`r+e_B=o(m)`$. Apply [the rank lemma](ranks.md) to the common computation used in $q$. This keeps at least $`M/p`$ free sites for $`p=D_0^{o(1)}`$. Regardless of $`u\in U`$ and the independent cut bits $v$, every remaining slot is constant or unary on that one cube.

Omit the $`e_B`$ slot functions from the candidate locations. All others have at most $B$ possible origins. Use [the sparse construction of distant paths](sparse.md#proof), unchanged through selecting exactly $m$ paths. Indeed, the eligibility cost uses only $`3h/B+O(Bh^{5/8})`$ and the walk estimate uses only $p$ and $B$. Neither step needs the total number of sections of the omitted functions.

Take the prescribed $`u\in U`$ for this system. In the restricted site cube set every selected name high and all other free sites low. Read the actual cut values $`v^*`$ on that word. Pin both members of every group hit by a positive certificate high. This costs at most $r$ groups and fixes the actual cut values to $`v^*`$ for **every** remaining word. For this same pair $`(u,v^*)`$ each omitted function is constant or transmits one site. Pin both names in each group it touches high. Earlier certificates remain valid, including through chains of cut gates. At least $`m-r-e_B=(1-o(1))m`$ groups remain, with the disjunction product exact on their entire cube.

All their physical occurrences are now in the candidate lists and hence at opposite-name distance $`\Omega(D_0)`$. Applying [the distance theorem](https://github.com/amcnamara/research-complexity/blob/98ac821476a2e1ad3c602bb1266d63fc5047cba1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-rate/layers.md) gives $`D_0=O(D_0/J)`$ as before. This proves (13).

## A joint adverse test

Take the combined [mask outputs](masks.md) and [selector outputs](routing.md) on separate slots. They exhibit both the large count on every sparse family and the simultaneous transmission obstruction with unrestricted controls. For the joint test, however, take the spare guard triples with every selector guard low and its alternative high in each path experiment. This is one admissible $U$. The selector outputs are constants throughout. Cut just the $`a=O(1)`$ aggregate masks $`Q_l`$. Every remaining output is now a constant or one site for each fixed $`u\in U,v`$, with at most one nonconstant alternative. Thus $`q=e_B=0`$ and $`r\le a`$ even though each original mask output can depend on every site. This violates (13) for large $h$.

The unresolved step for arbitrary linear DAGs would be to find a suitable control realization **and** cut in every proposed solution, or to derive another obstruction using the matching identity. The gate budget alone has not supplied that step.
