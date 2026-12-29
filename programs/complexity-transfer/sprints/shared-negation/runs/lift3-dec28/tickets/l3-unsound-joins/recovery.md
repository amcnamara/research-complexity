# Recovering missing local slopes by group parities

**PRIOR · compare · candidate.** This gives a positive circuit for a restricted but layout-independent part of the [short-path supplier](failures.md). At every weight it rejects **all** physical negatives. It handles unknown correlations, including branching and reconvergence. Its sufficient positive condition is that, after an orientation fixed in advance, only a logarithmic number of sites have incomplete incoming affine projections. These sites and their relations are unknown. Other sites can have arbitrary lists, including correlations among outgoing labels. Neither a selected row nor a list of possible global rows is produced.

## The decision

On every socket of the actual all-owner cube keep only the tuple permissions using labels zero and one. Every other enabled tuple and every extra physical one can be ignored. Require all pinned ones. Denote by $`A_v`$ the resulting binary tuple list on the physical input, and by $N$ the socket count. For a positive output the circuit will certify compatible choices from the **affine hulls** of these lists over the binary field. Such a choice is an odd sum at each site and its binary edge marginals agree on both labels. It supplies a successful direct subword and hence rejects all $V$, including off $Q$, by the [direct test](https://github.com/amcnamara/research-complexity/blob/487445313c539bb2e769e060594e1c6f533e2ac6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-reference-unions/regions.md#fixed-installation).

Use a fixed proper four-coloring of this subcubic graph as four successive layers. Orient each edge from lower to higher layer. Write a local tuple as $`(x,y)`$ with incoming coordinates $x$ and outgoing coordinates $y$. Call a vertex deficient if the affine hull of the projections of its enabled list onto the incoming coordinates is not the entire incoming binary space. For the construction an empty list forces rejection.

Fix $k\ge1$. With all lists nonempty and at most $k$ deficient sites, the decision is exact for compatible affine hulls. Thus it covers every stipulated binary row whenever this additional condition holds and all its additions. It may also pass other compatible inputs. On the negative side there is **no** limitation on the number of deficiencies or the presentations. Acyclic orientations with other bounded numbers of layers work with the corresponding price.

## What each check tries to refute

If compatible affine choices do not exist, there are edge bits $`z_e`$ and local constants $`c_v`$ such that

```math
 u_v\cdot x+h_v\cdot y=c_v
 \quad\text{on }A_v,\qquad
 \sum_v c_v=1 .                                             \qquad (1)
```

Here $`u_v,h_v`$ are the restrictions of the **same** $z$ to incoming and outgoing edges respectively. Indeed, the affine image of the product of local hulls under the edge disagreement map omits zero. Take a linear functional equal to one on the image, by extending a basis of its direction space and a representative. Its coefficients give $z$. Varying one local choice shows that the corresponding local value is constant. Conversely the two endpoints cancel on a compatible choice.

Prescribe any $r$ distinct edges in advance. For each of their $`2^r`$ possible bit patterns, make one check against witnesses (1) carrying this pattern. AND these checks. A check may pass a failure having another pattern. Inside a check, the local quantities are computed using positive signals throughout.

## Local tests

Work backward from higher layers. For a given outgoing word $h$ and candidate incoming word $u$, an OR of pairs of present tuples with different values of $`u\cdot x+h\cdot y`$ refutes this candidate. The OR over single tuples of each prescribed value supplies its corresponding constant flag. These are all constant-size positive computations. In particular for each $u$ form a flag that every other candidate has been refuted. Call this a direct flag. It does not ask that $u$ itself be valid.

* With full incoming projection at most one candidate is valid, since the difference of two valid ones is constant on the projected list. Thus some direct flag is set, even if no candidate is valid.
* In the presence of an actual witness and its true outgoing word, every set direct flag must equal the witness candidate. No flag at all need be set at a deficient site.

In the circuit each local calculation is gated by the AND of the outgoing bit flags for its $h$, with a true flag on the empty word. Different outgoing bits can have both values flagged. For each candidate, OR the direct flags over the locally available outgoing words. Input letters, dot products on indices and signs are labels of the construction. No raw input literal is complemented.

## Guess parities of missing values

Use a fixed family of colorings of the $N$ sites into $k$ colors such that every set of at most $k$ sites is assigned distinct colors by some family member. For $`1\le k\le N`$, $`O(e^k k\log(2N))`$ colorings suffice. Independent uniform coloring is injective on any given $k$-set with probability $`k!/k^k\ge e^{-k}`$ by integrating the logarithm. Take a union bound over at most $`N^k`$ sets and fix a successful family. Smaller sets extend to $k$-sets. This is nonuniform existence, with no random input to the decision.

For each coloring group the sites of each layer by color. Pad every incoming word to three bits with zeros in a fixed order. For each group guess the XOR of all its padded incoming words. There are at most $`2^{12k}`$ joint guesses. The guesses are fixed alternatives in the circuit.

At each site allow every directly flagged candidate. Also XOR the group's guess with one directly flagged padded word from **every other site of the group** and keep the incoming coordinates. Allow each result as a recovered candidate. Implement the set of all such XOR values by a table on eight states, with AND for joining choices and OR for possible sums. Build prefix and suffix tables and join them at each omitted position. The empty table product contains zero. If one necessary list is empty that join supplies nothing. The whole layer costs linear size for one joint guess.

Each allowed candidate passes its incident bits as flags to lower layers. For every available local outgoing word and allowed incoming word, flag any refutation, any disagreement with a prescribed edge bit and each present constant value. The calculation for the guess passes if **any** such refutation or disagreement is flagged or if the local constant flags admit a joint choice of even sum. The last test is a two-state XOR table. For one coloring AND the results over all guesses. For one prescribed pattern OR the results over the colorings.

### Why false combinations cannot spoil the test

Suppose (1) holds with this pattern. For **each** coloring use the true group XORs. In backward order all flagged downstream bits, if present, agree with (1). Every available outgoing word is therefore the true one. Every direct flag is correct. Every recovered candidate is correct as well, since cancellation leaves exactly the omitted site's word. If some flags are absent the induction still holds. No true local equation can be refuted. Every flagged constant is the true constant, so an even sum cannot be produced. This guess fails. The pattern check fails and the final AND rejects. The argument made no bound on deficiencies.

Conversely take compatible affine choices with at most $k$ deficiencies. Fix a coloring injective on them and take **any** joint guess and any prescribed pattern. In backward order one can choose an allowed incoming word at each site. The previously chosen incident bits have flags and give an available outgoing word. At a full-projection site some direct flag is set. At the possible deficient site of a group every other site has such a flag, so recovery supplies a word. These choices are used to prove completeness and need not be output. If any resulting equation is refuted, or any prescribed bit differs, the calculation passes. Otherwise all chosen equations are constant and their constants are flagged because each list is nonempty. Summing on the given compatible affine choices makes their sum even. The calculation passes in this case too. The same good coloring works for every guess and pattern.

## Physical scale and what is missing

Everything is a binary AND/OR table of constant cost per site per branch, including the leave-one-out recovery. Counting the layer schedules, pattern checks, all ORs, all ANDs, pins and nonempty-list tests, with no NOTs, gives

```math
 O\left(P+P\,2^{r+12k}e^k k\log(2P)\right).
```

For $`r=\lfloor\ell\rfloor`$ and $`k=\lfloor\ell/3\rfloor`$ this is $`O(P^7)`$ since the exponent before logarithmic factors is $`2+(12+\log_2 e)/3\lt7`$. It is one price across all weights, including both growing widths. One may omit the outside split ($`r=0`$). The split illustrates splitting responsibility among checks. It is not used to count any uniform cost improvement twice. Restricting attention to a list of proposed orders costs the sum of the prices, using an OR of their sound decisions.

The check extends to arbitrary fixed finite local dimension by changing the table constants and the number of bits in the group guesses. A known order with $s$ layers and at most $f$ incoming coordinates per site uses $`sfk`$ guessed bits. The same backward argument with no deficient sites just propagates the uniquely indicated local slopes until a refutation. For a layout with prescribed final equations one can regard the final parity checks as sinks. Alternately start the backward demands by guessing a linear combination of those equations and test the prescribed right-hand contribution. The four-layer bound above uses the socket graph directly.

**A scalable missing case.** Choose a sufficiently small constant fraction of owners and take their full cycles. At each socket on a chosen cycle permit exactly the two consecutive edge labels of one binary word around that cycle and their simultaneous complements, with all other incidences zero. Choose alternating bits around each cycle, with just one repeated adjacent pair at the seam for odd length. Both orientations then give coherent rows with no run of three ones. Choose orientations independently, put zeros elsewhere and pad at unused sockets to any weight in the band. The fixed margins allow the fraction to be positive. Every cycle edge sees both possibilities separately. Nevertheless every acyclic order has a sink on **each** cycle, so at least one site per cycle is deficient on its two incoming cycle edges. Even changing the order freely cannot certify the required bound on their number. The cycles themselves can be checked by two ANDs and an OR apiece, together with the pins and the unused zero tuples. This example defeats the coverage argument. It does not show failure of every computation on the example, or rule out combining other tests. The first missing step is coverage for inputs with many simultaneous correlated incoming restrictions.
