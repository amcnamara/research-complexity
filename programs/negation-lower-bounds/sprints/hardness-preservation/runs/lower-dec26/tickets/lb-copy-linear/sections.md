# How many functions can the controls select?

Fix $`0\lt\delta\lt1`$, $`b=\lfloor\log_2 h\rfloor`$ and $`t=\lfloor\delta h/b\rfloor`$. Use the [designated bipartite matching sequence](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots) throughout. The physical side is $h$ and there are three slots per left vertex. Suppose the joint positive map $P$ obeys

```math
F_h(P(x))=\bigwedge_{i=1}^t F_b(x_i)
\qquad (2)
```

on the entire product of the $t$ independent $`3b`$-bit cubes, with no promise about simultaneous flags. Padded and ignored positions have their original meanings. The allowed implementations of $P$ are nonuniform binary AND and OR circuits with constants and wires free, counting each gate once, with arbitrary fan-out, sharing and depth.

Use [one designated bit per logical point](https://github.com/amcnamara/research-complexity/blob/8a2525724f08ee13f43a2150bc692458259e28ba/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md#sites-with-fixed-names). Write $`n=\lfloor\sqrt{b/C}\rfloor^2=\Theta(b)`$ for the number of points per copy, with $C$ the fixed split count. Write $z$ for the $`M=tn=\Theta_\delta(h)`$ designated bits and $u$ for **every other input**. A section of a signal is its Boolean function of $z$ after fixing all of $u$. Different choices of $u$ can give the same section.

## Two costs

Let $q$ be the size of **any one** binary positive circuit on $z$ whose available signals include every nonconstant section of every slot of $P$. The circuit has no control inputs. It can be designed jointly for all slots, with free reuse of internal signals and site wires. Let $A$ count the distinct nonconstant sections per distinct slot function of $`(z,u)`$, summed over those functions. Thus a shared output read at many physical slots contributes just once to $A$. Identical sections of two different functions can share their implementation in $q$.

Use binary logarithms. Set

```math
p=2^{2+\lceil8q/M\rceil},\qquad H=2+A/h,\qquad T=p^2\log(pH).
```

**Necessary tradeoff.** Every such representation of (2) satisfies

```math
\log b=O_\delta\!\left(T\log^2(2+T)\right).
\qquad (3)
```

Only this section circuit needs a size bound in the argument. A chosen implementation of $P$ may have arbitrary additional computation on $u$. Neither cost is automatically bounded by the number of gates of $P$.

## Retain a common set of candidate locations

Suppose (3) fails and pass to a sequence with the ratio of the left side to the displayed scale tending to infinity. Thus $`\log(pH)=o(\log b)`$. Write $`Z=KpH`$ for a sufficiently large constant $`K\ge2`$ to be chosen depending only on $`\delta`$ and the fixed construction. Use $`B=\lceil Z^8\rceil`$. For any such fixed $K$, $`B=b^{o(1)}`$.

Apply the [restriction lemma](ranks.md) to the circuit of size $q$. Leave at least $`M/p`$ free sites. All other site values can stay pinned in every subsequent regional test by [the unused-label argument](https://github.com/amcnamara/research-complexity/blob/437c4098495da2e42c8ce3a408ab69abd0acde14/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/summary-support.md#why-sites-may-be-pinned-in-advance). In detail, at an unchosen point keep loops at the two reserved labels and give the first of them no other incoming edge. Its possible extra outgoing site arc can then never be used. Other labels at this point can still route the logical test.

For **every** $u$, every signal feeding the physical slots is now constant or a wire from a single free site. Keep a list of all such possible wire origins at a signal as $u$ varies. Divide the distinct slot functions into two classes.

* Set aside a function with more than $B$ possible origins. There are at most $`A/B`$ such functions, however many slots they occupy. Their effect will be removed after fixing $u$.
* At each actual physical edge fed by any remaining function, mark both ends as candidate locations for each of its at most $B$ possible origins. A site may have no such locations. Use infinite distance for a pair of sites if either has none.

There are at most $`3hB`$ site-edge incidences, and at most $`3B`$ possible sites at any physical vertex. Exclude from eligibility any free site incident to more than $`B^2`$ edges, or with a candidate end among the exceptional vertices of [the physical partition lemma](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/local.md). This costs at most

```math
3h/B+O(Bh^{5/8})\le M/(2p)
```

for large $K$ and then large $h$. At least $`t/(4p)`$ copies each have at least $`n/(4p)`$ eligible sites, by counting. Exclusion affects only which sites we choose as endpoints.

## Find distant pairs before specifying the controls

In one such copy use all the candidate ends of eligible sites, at most $`2B^2 n`$ vertices. The [two-stage partition](https://github.com/amcnamara/research-complexity/blob/98ac821476a2e1ad3c602bb1266d63fc5047cba1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-rate/assembly.md#a-partition-for-just-one-copy) applies with part size at most $`\sqrt b`$ and threshold $`D=\lfloor c\log b\rfloor`$ for an absolute $`c\gt0`$. Its first step uses only that the logarithm of the number of vertices is $`O(\log b)`$, here at most $`2\log b`$ eventually. Its second uses nonexceptional ends and $`(\log b)^2=O(\log h)`$. In particular two vertices at distance less than $D$ share a part with probability at least $`3/4`$. For an empty set of ends use the empty partition. Distances are in the entire original physical graph.

We recall how to get enough disjoint regions even at the lower eligible density here. The simple graph of logical unit moves has degree at most eight and expansion at least $`\alpha=1/48`$ through half its order by the [unit-shear estimate](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L363-L375). After deleting at most $`\alpha n/(1024p)`$ points, prune by repeatedly discarding a set of at most half the remaining order with edge boundary smaller than $`\alpha/4`$ times its size in the remainder. Total discard including the initial deletions stays below $`n/(8p)`$. Indeed at the first crossing its size $d$ would be at most $`n/2+n/(16p)\le9n/16`$. The original boundary would be at most $`\alpha n/(128p)+\alpha d/4\le5\alpha d/16`$, whereas expansion gives at least $`7\alpha d/9`$.

In the remaining induced graph start a uniform walk moving with probability $`1/16`$ to each neighbor and otherwise staying. Its mean-zero spectral norm is at most an absolute $`\rho\lt1`$ by [the level-set calculation](https://github.com/amcnamara/research-complexity/blob/98ac821476a2e1ad3c602bb1266d63fc5047cba1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-rate/assembly.md#finding-a-pair-even-after-earlier-regions-have-been-used). Let $`\eta`$ be the eligible fraction there, at least $`1/(8p)`$. Take $`k=O(\log Z)`$ steps with $`\rho^k\le 1/(4096p^2 B^2)`$. By the centered indicator estimate the probability that both endpoints are eligible is at least $`\eta^2-\rho^k\eta\ge 1/(128p^2)`$.

For a fixed independent partition of physical ends let $`a_U`$ be the fraction of this walk's state space consisting of eligible sites with an end in part $U$. Each part has at most $`3B\sqrt b`$ incident sites. Each site touches at most $`2B^2`$ parts. The probability of an eligible pair sharing any part is at most

```math
\sum_U(a_U^2+\rho^k a_U)
\le 2B^2\left(\frac{3B\sqrt b}{7n/8}+\rho^k\right)
\le \frac{1}{512p^2}
\qquad (4)
```

eventually, since $`p,B=b^{o(1)}`$. If an eligible pair is physically closer than $D$, a fixed pair of its witnessing ends shares a part with probability at least $`3/4`$. Average (4) over the independent partition. This bounds the probability of an eligible close pair by $`1/(384p^2)`$. Also exclude coincident logical endpoints, of probability at most $`1/(7n/8)+\rho^k`$ by testing each singleton and summing. This last exclusion deals also with sites having no candidate locations. Thus some walk has distinct eligible endpoints with all candidate locations at distance at least $D$.

Use its visited points as a region and remove them. Repeat until the deletion threshold is exceeded. Pool across the retained copies to get at least

```math
m_0\ \ge\ c_1 M/(p^2\log Z)
\qquad (5)
```

disjoint connected regions, with $`c_1\gt0`$ independent of $K$. The choices so far do not depend on a particular setting of $u$.

## Pay once per shared signal

Set $u$ for the [independent regional disjunctions](https://github.com/amcnamara/research-complexity/blob/8a2525724f08ee13f43a2150bc692458259e28ba/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated/switches.md#independent-disjunctions-on-local-groups), with the two chosen names in each region. Every other still free site may now be pinned low. The smaller functions give exactly the AND of those binary ORs. A set-aside function now uses at most **one** of these sites, since the restriction was common to all sections. Drop any pair it touches by pinning both names high. This keeps the same $u$ and all the other groups' tests, regardless of how often that function was read. The loss is at most $`A/B\le hH/B\le m_0/2`$ for sufficiently large $K$, since $`M=\Theta_\delta(h)`$ and $`p^2H\log Z/Z^8`$ tends to zero uniformly in $`p,H`$ as $K$ grows.

Each of the remaining $`m\ge m_0/2`$ groups has two essential names, so both must occur on actual physical edges. Every such occurrence is among the candidate locations. The resulting available graph, including all pins left high, still has distances at least $D$ between the sets of ends for opposite names of each group. Increasing unary functions are unchanged wires or constants. Therefore the [unrestricted distance theorem](https://github.com/amcnamara/research-complexity/blob/98ac821476a2e1ad3c602bb1266d63fc5047cba1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-rate/layers.md) gives

```math
D=O\!\left((h/m)\log^2(2+h/m)\right).
```

Since $`h/m=O_\delta(p^2\log Z)=O_\delta(T)`$ for our fixed $K$, this contradicts the choice of the sequence and proves (3).
