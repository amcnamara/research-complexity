# The prescribed name alone can require almost log length NOTs

**Stronger candidate, with an external sparse matching premise.** Use the [same lengths, no intervals and gates](live.md#the-interface). A circuit need only output the **one-hot shallowest legal weight on no inputs**. It can be wrong on every yes. It need never output the answer, a word, a rank, a positive comparison or its working depth. Let $B$ be fixed and let its size be at most $`n^B`$, with $q$ NOTs. The following hold for both native HC and fixed K3 at all their sufficiently large lengths.

* Under lower-median priorities,
  $`2^q=\Omega_B(n/\log n)`$, hence $`q\ge\log n-\log\log n-O_B(1)`$. The same holds for the **single** live aggregate failure bit at depth two for HC or six for K3, or the corresponding rightmost pivot failure bit.
* Under any input-independent depth order with a unique minimum on every interval, let $p$ count distinct depths in the [window](live.md#any-desired-ceiling-in-a-long-interval). Then $`p\,2^q=\Omega_B(n/\log n)`$. This also holds for a joint circuit for the live failure bits. Thus a polynomial positive scheme for those bits needs $`p=\Omega_B(n/\log n)`$. The latter conclusion already follows from the small construction below and the sparse premise alone.
* Each test here uses a subcube consisting entirely of no inputs with one common legal name. On it the scalar output and a free name together cost zero gates. Even a full circuit's NOTs **on such a face** can be charged by this argument if it is required to supply the prescribed name.

The degree can depend on the fixed ordinary exponent $A$ in the conditional simulation problem. No ordinary upper bound for HC or K3 enters this proof. This strengthens the method obstruction in [live.md](live.md) beyond circuits using positive tests. It leaves the scalar budget open.

## External inputs and an exact count

We use these two inputs separately.

1. For some fixed $`\lambda\gt0`$ and every sufficiently large $r$, there is a fixed bipartite host on two shores of size $r$ with at most three edges per vertex whose matching bit $g$ on the actual edge variables needs positive size $`2^{\lambda r}`$. This is the nonuniform [Cslib Frontier degree-three theorem, lines 92–107](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L92-L107), with [the gate and promise definitions](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Definitions.lean#L42-L89). A circuit on the host edges decides the all-pairs promise just by reading those coordinates. Charging all input nodes and both constants adds at most $`r^2+2`$, absorbed by decreasing the positive exponent. The host admits a perfect matching since otherwise a constant suffices. Thus $`r\le\ell\le 3r`$ for the number of edges. Both $g$ and $`g^*(x)=1-g(\bar x)`$ vanish at zero and have the same positive size by gate duality.
2. In the larger construction use [Sheshadri v2, Lemma 18 and proof, pp. 31–32](https://arxiv.org/pdf/2608.07611v2#page=31). On $u$ vertices with $`k=\lceil u/2\rceil`$, the edge bits can be restricted to give an OR of $`\Omega(u^2/\ell)`$ independent copies of $g$ as the predicate of a $k$-clique. Here $`\ell\to\infty`$ is polylogarithmic in $u$. Matching has polynomial ordinary size, and the fixed host costs only constants. One can also use one constraint part per row with up to three allowed incident edges, requiring different right endpoints and the corresponding flags. Crucially, **the graph never has a clique larger than** $k$. This extra fact follows from the construction, beyond the bare OR identity. In the notation of the proof, a clique omitting control vertices uses at most $`2M`$ data vertices. Otherwise it meets only one control graph, takes at most $`2M+1+p_{\rm loc}`$ control vertices for $`p_{\rm loc}`$ constraint parts and at most $`2\ell`$ data vertices. Thus it has at most $`T=2M+1+p_{\rm loc}+2\ell`$ vertices before joining the clique of size $`k-T`$ and padding with isolates. Each free flag is an individual graph edge.

Here is the deterministic cost transfer, a form of the known OR argument in [Sheshadri, Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30) and [the native audit](https://github.com/amcnamara/research-complexity/blob/93befbf9a8b9a266f076c9021e3482284191a891/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native/panels.md). If a size $S$ circuit with $q$ NOTs computes the OR of $a$ independent copies of a bit vanishing at zero with positive size greater than $S$, then

```math
2^q\ge a+1. \qquad (2)
```

Order the attained words of NOT inputs lexicographically in topological order. Under a coordinate increase the first differing NOT input can only rise, since all earlier NOT outputs stay fixed. At a fixed transcript the positive test for “larger transcript or same transcript and output one” costs at most $S$. Freeze all NOT outputs to the complements of the guessed inputs. Start with the frozen output and fold in the frozen NOT inputs backwards by OR at a guessed zero and AND at a guessed one. The first discrepancy decides the result, and with no discrepancy the actual output survives. One binary gate replaces each NOT.

Start at all zeros. With previous blocks fixed to rejecting values and later blocks zero, vary one fresh block. If no rejecting assignment strictly raised the transcript, the positive test at the starting transcript would be exact for this block. Every rejecting assignment would tie, and every accepting one would either tie with output one or raise the transcript. This contradicts the size assumption. Fix a rejecting assignment that raises the transcript and proceed. Thus $a$ strict rises are necessary, proving (2). This reasoning uses positive variables throughout and a single joint circuit.

For the polynomial claims take $`r=\lceil C\log n\rceil`$ with fixed $`\lambda C\gt B+3`$ for $`B\ge0`$. The seed is harder than even $`S=n^B+2n+4`$ eventually. That budget includes ORing the one-hot outputs for all names of depth greater than $d$ to obtain $`[e\gt d]`$. Equivalently AND the live failure bits at depths up to $d$, either aggregated by depth or individually. Indeed on a no input the first feasible depth forces a zero if it occurs by $d$, and every earlier test must report failure. Values after the first hit have no effect. These operations cost no NOTs. A binary name can be handled by also charging the shared complements of its bits or, if both signs are supplied, by positive decoding. The bound as stated uses one-hot names.

## One fixed live dyadic pivot

Keep the HC order $v$, maximum permitted clique size $H$ and outside deficit $b$ of [the length conventions](live.md#the-two-length-conventions). Put $`u=\lfloor v/32\rfloor`$ and $`k=\lceil u/2\rceil`$. Use the restricted graph $G$ of the second input above on $u$ vertices. In the **original** HC graph take the complete join of the following three blocks, so every cross edge is present.

* The variable graph $G$.
* A fixed clique of size $`H-k-1`$.
* An independent set of size $`R=v-u-H+k+1`$.

Every input is a no. If $G$ has a $k$-clique then any new edge in the independent set would make a clique of size $`H+1`$. Thus every no extension still misses at least $`\binom R2`$ edges. If $G$ has no $k$-clique, one may add all $`\lfloor R^2/4\rfloor`$ edges of a balanced complete bipartite graph there while retaining a no. Keep $G$ unchanged. This accounts for the complete cost of filling the weight gap.

Let $d=2$ for HC and $d=6$ for K3. The rightmost pivot has deficit $`D_d=\lfloor(n+1)/2^{d+1}\rfloor`$. For all large lengths

```math
b+\binom R2-\lfloor R^2/4\rfloor+\binom u2
\ \lt\ D_d\ \lt\ b+\binom R2
\ \le\ b+\binom R2+\binom u2\ \lt\ D_{d-1}. \qquad (3)
```

Divide by $`v^2`$. Since $`R/v\to31/64`$ and $`b=o(v)`$, the five limits in order, with common denominator $16384$, have numerators $969,1024,1922,1930,2048$. For K3 this uses $`8v^2\le n\lt8(v+1)^2`$.

Hence all initial weights lie strictly between the previous rightmost pivot and $`J=n-D_d`$. No earlier depth can be reached and every other pivot at depth $d$ is too far left. By (3) and interpolation, failure to reach $J$ equals the $k$-clique predicate on $G$. Thus the single live failure, the aggregate failure and the decoded later-depth bit all equal the OR of $`\Omega_B(n/\log n)`$ independent seeds. Equation (2) applies even on this constant-answer face. With $q=0$ there is also a direct size bound $`2^{\Omega(\sqrt n)}`$ under the first input alone. In place of the packing, for $`r=\lfloor u/16\rfloor`$ take one part per row with one vertex per host edge in the row, plus an anchor. Join vertices of different rows just when their right endpoints differ. Use the input flag from the anchor to the corresponding vertex. A clique of size $`r+1`$ is exactly a perfect matching, and none is larger. Join $`k-r-1`$ clique vertices and add isolates, which fits since $`3r+1+k-r-1\le u`$. The same inequalities give the single live comparison.

## Any order with a unique shallowest weight on intervals

Choose $J$ and $`L=\lceil W/p\rceil`$ as in [the prefix argument](live.md#putting-the-comparison-first), so $`[J-L+1,J)`$ contains only deeper weights. Write $`d=\delta(J)`$ and $`D=n-J-b`$. We show $`L=O_B(2^q\log n)`$. The case $`L=O_B(\log n)`$ is immediate. We can therefore assume $`L\ge 8r`$.

**Short gaps.** For $`L\le v/64`$ use $`a=\lfloor(L-1)/(4r)\rfloor`$ disjoint copies of the following missing graph. For each of $r$ rows use a triangle with one designated vertex. Add $r$ independent column vertices. The only further possible missing edges join the designated vertices to columns along the fixed host. Each is missing precisely at a zero of the corresponding input bit. There are $`4r`$ vertices. Independence is exactly $`2r`$ since all columns and a nondesignated vertex of each triangle work. At least $`2r`$ edges must survive on a no extension retaining this bound, with equality exactly for a perfect matching, by the endpoint-cover argument in [the variable block](live.md#any-desired-ceiling-in-a-long-interval). Such a matching has to use every designated vertex for the columns. The two other vertices of each triangle can pair. Equality in this copy is therefore equivalent to a perfect matching in its missing host edges. Its initial edge surplus over $`2r`$ is at most $`r+3r=4r`$.

Use the same fixed cliques from (1) with $`t=2ra\le v/16`$. All $a$ copies together occupy $`2t`$ vertices. Independence is already saturated so the fixed cliques cannot lose edges. All feasible weights lie in $`[J-4ra,J]`$ and $J$ is reachable precisely when **all** copies have the indicated matching. Hence $`[e\gt d]`$ is the OR of $a$ copies of $`g^*`$, even as a single live failure at $J$. By (2), $`2^q\ge a+1`$. This implies the asserted bound on $L$. For the positive-only claim at any larger gap one can just use a single copy with $`r=\lfloor\min(L-1,v/64)/4\rfloor`$. Its exponential size forces $`L=O_B(\log n)`$.

**Long gaps.** For $`L\gt v/64`$ take $`u=\lfloor\sqrt L/8\rfloor`$, $`k=\lceil u/2\rceil`$ and use the packed graph $G$ again. Here $`u^2=\Theta(L)`$ and $`\log n=O(\log u)`$, so the same fixed degree and seed length apply. Join $G$ to a complete multipartite graph on $`v-u`$ vertices with $`H-k`$ parts and **exactly** $`D+1`$ missing edges. All inputs are no.

To check existence, let $`c'=v-u-H+k`$ and choose the largest $s$ with $`\binom s2\le D+1-c'`$. Write $`z=D+1-c'-\binom s2\lt s`$. Use one part of size $`s+1`$, $z$ triples, $`c'-s-2z`$ pairs and $`H-k-c'+s+z-1`$ singletons. As in the fixed-clique calculation these give exactly the specified part, vertex and edge counts. For large lengths $`v/32\le s\le v/8`$ by the window bounds, and $`u\le v/128`$ since $`L\le W`$. Thus the pair count is at least $`v/2-u-3v/8`$, and the singleton count is at least $`s-4`$ by the rounding of $H$ and $k$.

Initial weights lie in $`[J-1-\binom u2,J-1]`$, strictly above $`J-L`$. If $G$ has a $k$-clique, every part must remain independent, so $J$ and all higher weights are impossible. If it does not, add a balanced complete bipartite graph within the largest part, still a no. This gains $`\lfloor(s+1)^2/4\rfloor\gt1+\binom u2`$ edges and permits interpolation to $J$. An even shallower **higher** weight might also become available in this case. This is why we decode $`[e\gt d]`$ by the whole prefix in this step. It equals the OR of $`\Omega_B(L/\log n)`$ independent copies of $g$. Apply (2).

Together the two cases give $`W\le pL=O_B(p\,2^q\log n)`$. For a general order the conclusion uses one fixed circuit for the name or all required tests with shared NOTs. The claim about an individual dyadic comparison uses (3) directly. In all the constructions the all-ones setting of the free bits gives a common upper no word, so the weight of that word suffices for the free-name control.
