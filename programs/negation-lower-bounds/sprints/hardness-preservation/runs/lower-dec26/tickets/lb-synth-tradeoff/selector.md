# The selector reaches the linear exponent

**Keep the selector for both targets.** In [CHECK's alternative projection](https://github.com/amcnamara/research-complexity/blob/8566d740546d9d5bfe7312b3cee0c7b141a73901/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-native/review.md#independent-projection-using-a-single-selector), let the block length vary as proposed by the supervisor. The [NATIVE density result](https://github.com/amcnamara/research-complexity/blob/5d1ccff69f6fcab1de43f0f854a6f3cd1ed408cc/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-density/stars.md) already gives the deterministic HC consequence with another choice of constants. Here the same scale survives **pointwise randomized error** and the K3 restriction. This extends the scope of the comparison. The first CHECK verdict concerned the earlier integer claim. [A later review](https://github.com/amcnamara/research-complexity/blob/3ec82927f50057eb83d2066d559fc5f70c8844ea/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-large/review.md) covered the earlier large-block cutoff. Neither verdict covers this extension.

See the [source comparison](comparison.md), [formal coverage and replay](verification.md) and [limits of separate controls](panels.md).

Let $v$ count the vertices at the exposed HALF-CLIQUE input, $`N=\binom v2`$ its independent bits and $n$ the ambient input length. In native HC use $n=N$ on triangular lengths. In K3 use all sufficiently large $n$ and $`v=\lfloor\sqrt{n/8}\rfloor`$, so $N=Q$ in the sprint comparison. In particular $`N\le n\le32N`$. Use the ceiling half for both. Logs are binary.

**Claim.** Under the sparse matching lower bound below, uniformly for all large target lengths and all integer NOT budgets $`q\ge0`$,

```math
\log(s+2)=\Omega\!\left(\max\left\{\log N,\min\left\{v,\frac{N}{2^q}\right\}\right\}\right).
\qquad (1)
```

This is a lower bound for one Boolean output on the entire cube. Count binary AND and OR and unary NOT, even at inputs, once per gate. Constants, wires and fan-out are free. Depth, sharing and redesign are unrestricted. Size $s$ includes the NOT gates. The exact claim is deterministic. The randomized claim allows an input-independent finite distribution on such circuits with success probability at least $`2/3`$ on **each** input, imposing both budgets on **each** outcome. Neither expected resources nor average-input success is asserted.

## Why sharing a selector works

Use the [fixed three-slot hosts and certificate](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L76-L178) of CSLib Frontier (CF). For each sufficiently large $m$, the increasing test $`g_m`$ on $m$ bits asks for a perfect matching in a subgraph of a chosen bipartite host with $`h=\lfloor m/3\rfloor`$ vertices on each side. Each row has at most three neighbors and three bit slots. Ignore invalid slots and trailing bits. Valid chosen partners must be distinct. This is the precise seed of `matchingSeed_hard`, which excludes zero-NOT tests of charged size at most $`2^{\lfloor m/c\rfloor}`$ for one integer $`c\ge1`$ and every sufficiently large $m$. With free constants the same statement holds after increasing $c$ to absorb at most two gates. No uniform host selection is assumed.

Take $`3\le m\le\lfloor v/8\rfloor`$ and either half threshold $k$. Use

```math
R=\left\lceil\frac{v}{8m}\right\rceil,\quad
S=\left\lceil\frac{v}{8}\right\rceil,\quad
u=k-h-1,\qquad b=RS.
```

Create one independent set of $S$ selectors and $R$ groups of $`3h`$ slots each. Join two slots only within a group, for distinct rows and distinct valid partners. A selector's edge to a valid slot asks for that bit in the block indexed by the group and selector. All other selector-to-slot edges are zero. Join a clique of $u$ fillers to the core. Leave unused vertices isolated. All these labels are fixed before seeing the inputs. They use no complement, and every used bit has a distinct unordered edge.

A passing block supplies its selector, a full matching of slots and all fillers. Conversely any $k$-clique uses at most one selector and at most one slot per row. It cannot contain any isolate. Since $`u+h+1=k`$, all those counts must be attained. The slots belong to one group, even when $h=1$, and the common selector sees one valid flag per row. Thus all required flags come from the same block. This realizes exactly the OR on simultaneous block inputs. An unused bit of a block is simply ignored by the OR.

The vertex and copy inequalities hold **up to linear lengths**, since $`u\ge0`$ and

```math
3hR+S\le mR+S\le v/4+m+1\le\lfloor v/2\rfloor,\qquad
b\ge\frac{v^2}{64m}\ge\frac{N}{32m}.
\qquad (2)
```

The charge for the row vertices is once per group. Charging once per block would lose the factor $S$. Within a block even two distinct useful bits have incident edges. An induced matching of those edges is impossible. This is why a limit for disjoint induced matchings of data **positions** cannot be applied here. Independence concerns the input **pairs**.

For K3, set the first recursive child high, the second low and the ignored bits low. The [fixed equation (6) and endpoint check](https://github.com/amcnamara/research-complexity/blob/11a835b0a8bb8b8ef4708daabf84cbff2baceab1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth/bound.md#restricting-the-fixed-output) give exactly the ceiling predicate on the $N$ unordered pairs, including at odd $v$. These constants work for every coin fixing. Compose the two projections before charging any circuits.

## Two extractions

**Exact.** Take $`m=\min\{\lfloor v/8\rfloor,\lfloor N/(32\cdot 2^q)\rfloor\}`$. Whenever this reaches the seed onset, (2) gives $`b\ge2^q`$. Substitute the labels for free. [Cruz, TR26-361, Theorem 2](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2) applies because $`g_m(0)=0`$. With $a$ binary gates and $`d\le q`$ NOTs, one seed has a positive circuit of size at most $`a+\max\{d-1,0\}\le s`$. This proves $`s\gt2^{\lfloor m/c\rfloor}`$ with the free-constant exponent. Arbitrary downstream dependence on the first inverted signal is allowed by that theorem.

**Randomized.** Instead take

```math
m=\min\bigl\{\lfloor v/8\rfloor,\lfloor N/(192\cdot2^q)\rfloor\bigr\}.
```

Now $`b\ge6\cdot 2^q`$ whenever the seed length is large enough. Convert free constants once for a total charged bound $`s'=s+2`$. Apply [Artsemyeu's finite vote theorem](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/PackedNegations.lean#L174-L205) to the **ambient** predicate. If the vote cost were at most the charged seed threshold, we would have $`b\le6(2^q-1)`$. Hence

```math
2^{\lfloor m/c\rfloor}\lt P(s'+q+1)+40(P+1)^3+6,\qquad
P=1024(n+1)2^q .
\qquad (3)
```

Here the right side is polynomial in $`s+2`$ with absolute degree. To see this, every edge of HC is essential, witnessed by a planted $k$-clique through that edge and deletion of the edge. These pairs lift to K3. On each pair both answers are correct with probability at least $`1/3`$ by the union bound on common coins. Thus each of the $N$ edges must occur in the output cone with probability at least $`1/3`$. A connected cone with $a$ binary gates and any number of unary gates reads at most $`a+1`$ distinct inputs by counting incoming wires. Summing over the edges gives $`N\le3(s+1)`$. Also $`q\le2^q\le N`$ when (3) is used. This proves the asserted polynomial bound and $`\log(s+2)=\Omega(m)`$. Fixing one coin and assuming it works everywhere would not prove (3).

In either calculation the rounded minimum is bounded below by $`\min\{v,N/2^q\}/192-1`$. When it falls below the fixed onset, that inner minimum is bounded by an absolute constant. The essential-edge argument always gives $`\Omega(\log N)`$, including at larger budgets and the transition where $`N/2^q`$ is comparable to $`\log N`$. This proves (1) with one constant independent of $q$.

## Formal coverage

[Selector.lean](Selector.lean) applies the matching certificate and actual CF packing interface at revision `377e003c2f0a2316cacab66131eab604dc40ad76`. It proves `packs`, `capacity`, `compose` and `vote`. These include the labelled clique, both half roundings, the capacity inequality at all allowed block lengths, composition with a supplied projection, the seed bound and the strict vote inequality. CF's `clique_slots` pads by mapping surplus names back to core names. Equal images cannot be adjacent. That implementation allows repeated wires, whereas the isolated-vertex version above proves the stronger no-repetition property by hand. The formal vote uses charged size and any output with the stated projection. The K3 equation itself, free-constant conversion and asymptotic deductions are hand arguments.

Use the [previous CF setup](https://github.com/amcnamara/research-complexity/blob/11a835b0a8bb8b8ef4708daabf84cbff2baceab1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth/bound.md#verification-and-replay) with the ticket directory changed to `lb-synth-tradeoff`. From the isolated `frontier` directory run `lake env lean --trust=0 -DwarningAsError=true "$ticket/Selector.lean"`. The four axiom reports use only `propext`, `Classical.choice` and `Quot.sound` or subsets. This is a local formal derivation, separate from independent review and literature priority.
