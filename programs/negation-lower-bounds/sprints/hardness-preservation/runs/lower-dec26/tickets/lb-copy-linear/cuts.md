# Which joint positive circuits does the tradeoff exclude?

Use the [parameters and sections](sections.md) of (2). All counts here refer to one circuit for all slots. No uniformity or depth bound is required. Logs are binary.

## An unconditional charge on gate sections

For each binary gate $g$ of the given preprocessing circuit let $`d_g`$ be the number of distinct nonconstant sections, over all settings of the other flags $u$. Include gate outputs which are wires as functions of $z$ if they occur among these sections. Count the gate once, independently of fan-out. Put $`S=\sum_g d_g`$.

**Necessary bound for any implementation of (2).**

```math
S=\Omega_\delta(h\log\log b).
\qquad (6)
```

In particular, a linear number of positive gates with bounded mean number of sections cannot restore this density. This allows all designated inputs in every support, and some gates may have unbounded numbers of sections.

Indeed, in topological order choose one realizing control word for each nonconstant section of the current gate. Its two predecessors under that word are constants, site wires or previously realized sections. At most one additional binary gate is needed to construct the new section in the common circuit on $z$. Different sections can use different realizing words since only their functions of $z$ are required. Thus $`q\le S`$. Also $`A\le S+M`$ since any additional nonconstant output directly from an input must be a site wire. If $`s=1+S/h`$, then $`\log p=O_\delta(s)`$, $`\log H=O_\delta(s)`$, so (3) gives $`\log b\le 2^{O_\delta(s)}`$. This proves (6). If all gates have at most $d$ nonconstant sections, the ordinary gate count must therefore be $`\Omega_\delta(h\log\log b/d)`$.

Even if the internal gates have many sections, consider a linear joint computation of **all output sections** on $z$, so $`q=O(h)`$. Then $`p=O_\delta(1)`$ with constants also depending on that linear bound. Inverting (3) gives

```math
\log(2+A/h)=\Omega\!\left(\frac{\log b}{(\log\log b)^2}\right).
\qquad (7)
```

Indeed this holds immediately if $`T\ge\log b`$, and otherwise $`\log(2+T)=O(\log\log b)`$. The next version tracks how widely the alternatives must be distributed.

## Removing shared signals at the cost of positive certificates

Choose any list of internal signals to cut. In the remaining circuit replace all outgoing uses of a cut signal, including outputs, by one new independent control bit for it. Use $v$ for these controls. Let $q$ now count a common positive computation of the nonconstant sections of this **remaining output map** on $z$ as $`(u,v)`$ vary. Assume $`q\le Ch`$ for a fixed constant $C$. Here $C$ refers to a gate budget only. For each integer $`B\ge2`$ let $`e_B`$ count distinct remaining slot functions with more than $B$ nonconstant sections. As before, many slots may read one such function.

Let $r$ be a bound on the following cost, in the original circuit before cutting. For any $u$ and any site word $`z^*`$, there is a subset of at most $r$ of the sites high in $`z^*`$ such that keeping just these sites high forces **all cut values** to stay as at $`z^*`$ when any other high sites are lowered. Such a subset is a positive certificate relative to $`z^*`$. Zero values need no protection by monotonicity. The bound can use the size of a union of certificates, counting each site only once.

One sufficient way to obtain $r$ is to take the cut signals in topological order. For each one, hold the earlier cut values fixed and pay for a positive certificate just in its local incoming computation. The union suffices by induction. Alternatively if the two inputs to each cut gate are also covered by the same common computation of sections, after applying [the restriction](ranks.md) those two inputs need at most two free sites per gate for fixed controls. In this alternative use twice the number of cut gates in place of $r$ below. Only certificates **after** that restriction are needed for the proof.

**Necessary tail bound.** Along any sequence with

```math
\log B=o\!\left(\frac{\log b}{(\log\log b)^2}\right),
\qquad
r+e_B=\Omega_{\delta,C}\!\left(\frac{h}{\log B}\right)
\quad\text{is necessary}.
\qquad (8)
```

To prove it, suppose the ratio in this lower bound tends to zero on a subsequence. Apply the restriction for the remaining circuit just as in (3). The retained fraction $`1/p`$ is now bounded below by a positive constant. Increase $B$ to at least a sufficiently large fixed constant if necessary, which only decreases the tail count and changes $`\log B`$ by at most a constant factor. Use $B$ in the candidate location proof, omitting the $`e_B`$ functions. The eligibility loss is at most $`3h/B+O(Bh^{5/8})`$, and $`B=b^{o(1)}`$. In (4) use $`k=O_{\delta,C}(\log B)`$ with the same spectral condition. Thus (5) yields $`\Omega_{\delta,C}(h/\log B)`$ disjoint regions, determined before choosing $`(u,v)`$.

Fix $u$ for that experiment. Let $`z^*`$ respect the preset site values, give both choices of every group value one and set other still free sites low. Use the actual cut values on $`(z^*,u)`$ as $v$. Pin both members of each group meeting a certificate high. This removes at most $r$ groups. All unpinned choices now range independently **below** $`z^*`$ with the same cut values. Therefore the remaining circuit at $`(u,v)`$ is correct on this entire cube. Every omitted slot function there is constant or unary, costing at most one further group each by pinning as in (5). In particular it is unnecessary to guess the cut values before deciding the logical regions.

We retain $`\Omega_{\delta,C}(h/\log B)`$ groups at physical distance $`\Omega(\log b)`$. The [distance theorem](https://github.com/amcnamara/research-complexity/blob/98ac821476a2e1ad3c602bb1266d63fc5047cba1/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-rate/layers.md) would give $`\log b=O_{\delta,C}((\log B)\log^2(2+\log B))=o(\log b)`$, a contradiction. This proves (8).

## Consequences for a linear budget

In particular, one cannot attain (2) by computing an arbitrary linear-size positive family on the sites and then using the remaining flags to select one of boundedly many of those functions per distinct slot signal. We may also omit any $`o(h)`$ gates with bounded positive certificate cost each, provided the stated section conditions hold after cutting. This includes a shared OR over arbitrary controlled site wires, even if every physical slot downstream uses it differently.

More generally if $`r=o(h)`$, bounded mean of $`(\log(2+d))^{1+\epsilon}`$ over distinct remaining slot functions is impossible for every fixed $`\epsilon\gt0`$, where $d$ counts nonconstant sections and the common circuit still has $`q=O(h)`$. Indeed $`e_B=O(h/(\log B)^{1+\epsilon})`$ and one can take $`\log B\to\infty`$ sufficiently slowly to make $`r\log B=o(h)`$ and satisfy (8)'s growth hypothesis.

The charge (6) does not by itself give a superlinear bound on ordinary gates. A single binary operation can have many conditional functions. The premises on the remaining map and on the certificates in (8) are separate.
