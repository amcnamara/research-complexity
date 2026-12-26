# What rejection with all unused sites high can force

**Candidate for [copies](../../../../../../OBLIGATIONS.md).** One linear positive map passes the two extreme tests on **every path system** under its chosen realizations with all discarded copies high. A second linear map accepts **every logical yes input** and passes both tests on a sufficient separated family with arbitrary accepting discarded inputs. Neither gives the full identity. There is a sharp change when the **tester** chooses the ordinary flags. Even one word per system can then force a full product on smaller sides with constant total density. The unrestricted linear-size question stays open.

## The same slots at both extremes

Fix $`0\lt\delta\lt1`$, $`b=\lfloor\log_2 h\rfloor`$, $`t=\lfloor\delta h/b\rfloor`$ and the [same three-slot matching sequence](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots). Write $`G=F_h(P)`$ for one map into the $`3h`$ slots. Count each binary AND or OR gate of $P$ once. Allow constants, wires, unrestricted depth, fan-out and sharing. The open question asks for size $`O_\delta(h)`$ and equality

```math
G(x_1,\ldots,x_t)=\bigwedge_{i=1}^t F_b(x_i)
```

on the **entire product** of $`3b`$-bit words, including simultaneous high flags in a row. Fix a retained set $R$ and give every other copy an accepting input. On the retained copies keep the [designated sites](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md#sites-with-fixed-names) free and call all other flags ordinary. Use the [sparse family](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-linear/sparse.md) of $`m=\lfloor hJ^3/D_0\rfloor`$ vertex-disjoint paths of lengths 1 through $`L=\lceil C_0J\rceil`$, where $`D_0=\log_2 b`$, $`J=\log_2 D_0`$ and $`C_0`$ is a sufficiently large fixed constant. A realization is an ordinary word giving exactly the conjunction of the endpoint disjunctions on **all** retained sites.

For a fixed realization and fills, increasing $G$ equals that conjunction throughout the site cube if and only if it accepts with just one chosen endpoint per pair high, for all choices, and rejects with one pair low and **everything else on the retained sites high**, for every pair. Every positive dominates a first word and every negative lies below a second word. [The finite proof](Trace.lean) includes sites that never occur at an endpoint. It is essential to keep $P$ fixed across the two tests.

In [the earlier adverse example](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-distributed/tradeoff.md#first-failed-physical-requirement) one unused high site could restore a physical matching. Here both constructions use a fixed physical perfect matching, with just one of its edges controlled and every edge outside it absent. All tested positives use that same matching. Every tested rejection isolates the very same left vertex.

| Fixed positive map | Systems and ordinary words | Discarded copies | First failure |
|---|---|---|---|
| [Routing network](network.md) | Every system, one selected realization per system and retained set | High, or the [mask condition](flags.md#arbitrary-retained-half), after keeping at least $`k=\lfloor\delta h/(2b)\rfloor`$ copies | Changing ordinary program flags can restore the matching or suppress it |
| [Local check of a deficient set](sound.md) | Every [separated system](sound.md#claim), with one selected local realization and the smaller realizations specified there | Arbitrary accepting fills, even when acceptance needs sites | Setting the start address to null hides a logical rejection |

The first construction moves both endpoints with a [common affine walk per path](walk.md), [bounds the simultaneous loads](load.md) and [obtains every setting from actual ordinary flags](flags.md). In particular arbitrary concentration of the paths in a few copies is allowed. Two adverse checks distinguish its promises.

* With all copies retained, choose a programmed system and leave one whole pair low. Raise every spare control flag. The logical root obstruction still holds, since these extra edges miss its reserved labels. Every packet is high. Every bypass is enabled and the physical matching accepts.
* In the packet graph take the designated output set and choose the same number of real input blocks. Use disjoint paths between these sets. Discard those blocks, at most a quarter of the copies, and keep at least $k$ elsewhere. The discarded copies can accept using loops with **all** packet, mask and extra flags low. Their blocks emit zeros. Along each chosen path the payload and all header groups still needed stay zero, even at merges, because arrivals combine by AND. At a hop only the exhausted group is replaced by ones. Thus every designated payload is zero regardless of the retained program. Both endpoint selectors and all bypass flags are disabled. The physical answer rejects even with the retained sites high on a logical positive.

The second construction checks exact successor addresses with positive gates. Its low records certify the absence of a permutation on the original labels. Arbitrary accepting copies cannot cause a false rejection. Separation means all path vertices in each copy occupy different scaled boxes. [The count in (11)](separation.md#selecting-the-systems-after-the-restriction) ensures enough such paths after a common restriction.

A useful control combines **all systems**, arbitrary accepting discarded words and acceptance of every logical yes input at a larger gate cost. In [the same checker](sound.md#checking-records-by-positive-gates) take singleton boxes. Each point has constantly many options and possible successors. Every disjoint system is now separated. The low-record proof and the constant number of required per-point controls are unchanged, while the $L$ layers visit every point at cost $`O_\delta(hJ)`$. This comparison identifies where the displayed construction spends more than the allowed linear budget.

## The cut still costs every pair

Allow any fixed positive density of retained copies in the stated domains. Forbid any graph $E$ of $`O_\delta(hD_0^6)`$ endpoint pairs. Choose words on which the **one controlled slot** is correct on the whole site cube. Allow redesign of the slot functions there and any cut, using independent bits for cut signals. Let $M$ be the number of retained sites, $`q_E`$ the size of a common circuit on them for all nonconstant remaining slot sections over those words and all independent settings, and $`r_E`$ the worst minimum number of satisfying pair pins needed to freeze the actual cut vector for arbitrary nonendpoint values. Then [equation (10)](separation.md) gives

```math
q_E\le MJ/64\quad\Longrightarrow\quad r_E=m.
```

In particular the [necessary bound (15)](https://github.com/amcnamara/research-complexity/blob/0f2129d3f7ecaaa081d29e5725ab6c32fb3fee09/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-cuts/avoid.md#choice-of-tests) holds for $`q_E=o(hJ)`$ even ignoring the exceptional slot charge. One free OR contradicts the simultaneous rank restriction after freezing. This claim is about the tested words where this slot is correct. The earlier distributed example allowed any choice of words in its cut bound but failed the high-background test.

## What a stronger tester obtains

The following implications use only order comparisons. They keep the same physical map and every shared gate, with **one fixed restriction** of its input. In each case the conclusion is

```math
G\big|_{\mathrm{pins}}=\bigwedge_{i=1}^{T} F_{b'}(y_i),\qquad
b'=C\lfloor r/K\rfloor^2=\Theta(b),\qquad Tb'=\Theta_\delta(h),
```

where $`r=\lfloor\sqrt{b/C}\rfloor`$, $C$ is the original split count and $K$ is constant. There is no promise on the simultaneous smaller words.

1. **One tester-selected word per separated system.** [Equation (18)](selection.md) needs arbitrary accepting discarded fills at only **one positive system**. In every negative test the discarded copies are high. Each maximal negative of the smaller graph can be [repaired through either of two sites](repair.md#what-the-extra-routes-implement). Replacing one dummy path by that pair identifies the failed copy. The missing dummy identifies which maximal negative to put in its ordinary flags. Thus no system needs two realizations. With no exclusions $`T=t-k`$.
2. **How local can that choice be?** On the original disjoint paths even [one rule per copy](local.md) suffices. For separated paths the least order of other copies a rule needs to inspect to force this recovery is [equation (22)](coordination.md), $`\Theta(J^2/\log_2 J)`$ without exclusions and $`\Theta(J^2)`$ in the worst case over sparse exclusions. An inspection reads one copy's local system and retained status. With too few inspections, [the local CNF (21)](limits.md#too-few-local-negative-words) passes every selected test and accepts every logical yes input but cannot contain the smaller product by wires. Its size is only bounded by $`h^{1+o(1)}`$.
3. **Every realization on one fixed retained set.** [Bypass one dummy loop](fixed.md) instead of changing copies. All discarded inputs can be fixed high. With all copies retained and no exclusions $`T=t`$. In contrast, [counting positive terms](limits.md#fixing-the-discarded-inputs-high) shows why one word per system with high fills cannot force this recovery by monotonicity alone.

On each recovered factor with all others fixed to accepting inputs, [the accepting trace bound (16)](traces.md#consequence-of-testing-every-realization) requires exponentially many minimal observed slot vectors or exponentially many distinct proper unions at OR gates, measured in the smaller side. The [simultaneous loss sum (17)](traces.md#a-simultaneous-restriction-and-what-it-does-not-bound) still allows extensive reuse across factors.

## Remaining implication

Even all these site tests leave inputs outside their domain. For example, OR the logical product with the AND of all designated sites. This passes every test but accepts when all sites are high and every ordinary flag low. Equivalently one could OR that last conjunction into every physical slot of any passing map for linear extra cost. This observation alone supplies no linear-size passing map for the universal tests.

The missing step is to prove a cheap cut or an incompatible sharing requirement for **arbitrary** positive preprocessing on the full product. The reductions preserve order of side and density, with a constant loss in side. Neither construction settles that step or changes the K3 or native HC negation budget. [Proof and finite checks](verification.md) and [source comparisons](comparison.md) state the coverage. Independent review of these results and priority remain open.
