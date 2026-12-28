# A cost even when the decision can choose its local filter

Use the [literal model and new negative set](price.md) and the [pinned construction of words](host.md). The following is a limitation on recovering locally surviving labels. It charges an actual shared implementation, regardless of size. We then exhibit a different cheap decision on the examples.

## Output requirement of the method

Allow any **fixed catalogue** of up to $`2^{P^{4/5}}`$ filters. A filter partitions the vertices arbitrarily into blocks of at most $`b=\lfloor\ell/40\rfloor`$ vertices. In each block it accepts an arbitrary subset of the joint slope and right-side labels, fixed before the word. It keeps a witness if every block accepts. Include the vacuous filter if desired. The selection among filters on the actual input is entirely unrestricted.

For each tested negative with a unique witness, one allowed filter must keep that witness. The implementation exposes a bit for each possible nonidle label at each site. On a given word use **some** such successful filter, which need not be identified. Require the following of the bits.

1. Keep every label that survives [the local test](host.md#no-sound-supported-label-deletion-on-small-regions-can-recover-the-witness), including the filter conditions on every block contained in a queried set. One may demand extendibility on **all** domains up to $`w_0`$, including every small region in the previous test. Even giving the test the correct primary edges and right sides in these examples is allowed.
2. A kept label must satisfy its own star. One may instead apply the indicated [partial-address pruning](host.md#partial-addresses) before both rules.

Intermediate choices can be arbitrary. The kept bit has polarity **one for kept**. Producing both rails in particular provides this bit. In the joint model require the bits only at the reached rank, as increasing functions given by the common DAG. In the ordinary model they may be arbitrary outputs or wires in the same serial circuit. Sharing, auxiliary signals and work on the rest of the cube are unrestricted. This method includes reconstructing exact locally pruned lists before elimination. It permits changing filters after every input change, and takes no separate payment per filter.

For every such catalogue, at every sufficiently large order these requirements alone force

```math
m,\ 2^k\ \ge\ \Omega\left(\frac{P}{(\log_2\ell)^2}\right)
\qquad\Longrightarrow\qquad
k\ge\ell-2\log_2\log_2\ell-O(1)
```

in their respective models. In particular the method cannot reach $`\ell-\log_2\ell+O(1)`$ NOTs on $Y$, even with a larger polynomial exponent. The lower conclusion about **arbitrary** separators remains the [pinned bound by inclusion](price.md#at-the-literal-cap). A decision can avoid the required bits.

## Simultaneous choice of the true slopes

Fix $F$ against the prescribed address masks and templates as in [the construction](host.md#why-the-address-tests-do-not-find-these-words). Choose independently in each of the $t$ pieces a uniform $p$ in [the coset](blocks.md#a-second-selection-of-edges). These bits fix the true witness, independently of the pins.

For one filter make an interaction graph on pieces, joining two if a block reads labels in both their physical subdivisions. The maximum degree is at most $D=O(Lb)$ by the number of sites per piece, $`L=\lceil\ell^3\rceil`$. Color greedily with $D+1$ colors. Within one color condition on every choice outside that color, using the true labels there. For a piece in that color call it restricted if **some** block meeting it would fail on some possible setting of its $p$, with all other pieces fixed as indicated. This status is determined without the draws in the color.

If restricted, at least one pattern of at most $4b$ edge bits of $p$ makes a block fail. A uniform affine space projects uniformly onto its image. Thus with conditional probability at least $`2^{-4b}`$ the true witness fails that filter in this piece. Different pieces of the color are independent. If at least half the pieces are restricted there is a color with at least $t/(2(D+1))$ restricted pieces. A union bound over colors gives

```math
\Pr[\text{filter keeps the witness and restricts at least half}]
\le (D+1)\exp\left(-\frac{t2^{-4b}}{2(D+1)}\right).
```

The negative exponent in magnitude is $`\Omega(P^{9/10}/\ell^7)`$. Thus the bound sums to less than one over the whole catalogue. Fix a single $p$ for which each successful filter leaves **more than half the pieces unrestricted**. All words with these choices have the same true witness. There is no union bound over the possible pin sequences.

### Survival in an unrestricted piece

Keep the true labels everywhere else. In that one piece use the partial strategy with a chosen unpinned mark flipped. The conditions inside a filter block read at most $4b$ edges of this piece. By [the coset projection](blocks.md#projection-of-the-coset), on the block these altered labels agree with the true labels for **some** setting of $p$ in its coset. Indeed $`5(4b)\le\sqrt n`$ and $`40(4b)\le\lfloor\alpha n/2\rfloor`$ eventually. All right sides are unchanged. By the definition of unrestricted the block accepts. Different blocks may use different completions, since the partial assignment itself obeys every queried predicate. The same strategy still restricts and extends. Its assignments need never use a global solution for the flipped mark.

Thus each successful filter leaves ambiguity on $`\Theta(P)`$ sites through the reserved marks, **after all the stated tests**. In each unrestricted piece every unpinned ordinary mark also retains its indicated second choice. The earlier [uniqueness count for filters](https://github.com/amcnamara/research-complexity/blob/734e3d9dc0b1589e21c03a0d8abe9962444f58ce/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-hidden-layout/filters.md#the-filters-being-compared) asked whether exactly one true witness is kept. In this construction even the vacuous filter has that property on every word. The difference is the need to recover possibilities from local evidence.

## Charge a chain in the same implementation

Start with no pins. So long as fewer than $M/4$ marks have been pinned, inspect the implementation on this input. Whichever successful filter justifies its kept bits, more than $M/2$ ordinary marks lie in unrestricted pieces, since we used identical lists and mark counts throughout. Choose an unpinned one there. At its specified occurrence the kept bit for the flipped label must be one. Now make its pin. The word increases and that same bit must be zero by its star alone, regardless of the next filter. This remains true after the allowed address pruning by the translated partial strategy. Repeat. The argument still works if up to $M/8$ of these ordinary mark positions may be skipped on the **keep** requirement at any word, as long as any asserted label must obey its star.

In a joint circuit the rank cannot decrease and cannot stay the same on any step, by monotonicity of that rank's kept-bit outputs. In an ordinary circuit order the NOT gates topologically. Their input vector is lexicographically nondecreasing along every increasing chain. Up to the first difference earlier outputs are fixed, and the deciding input is a monotone circuit after that substitution. With identical input vectors every kept bit would likewise be nondecreasing. Hence **every** step strictly increases the vector. This pays for the entire adaptively chosen sequence using a single count of at most $`2^k`$ vectors, even when only one rank's answer is required and even for unrestricted fan-out.

### Optional tighter rate

With the additional [Chuzhoy–Nimavat v2 Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) as an explicit input **only here**, use $`n=\lfloor c L/\log_2 L\rfloor`$. The skeleton pieces have fixed expansion reduced to at most one half, bounded degree and order $L$. The simple subcubic graph of size $O(n)$ counting vertices and edges fits their minor bound for small fixed $c$. Within each disjoint branch set take a tree joining the at most three terminals and join their median to them, allowing repeated terminals. This gives the required subdivision with no path-length assumption. All subsequent calculations, including the detour and the block degree, are unchanged. Now $`M=\Theta(P/\log_2\ell)`$ and the display improves to $`k\ge\ell-\log_2\log_2\ell-O(1)`$. This optional premise has no role in the three-premise circuit lower bound or the preceding barrier.

## A check against overinterpreting the lower bound

For the entire displayed family, including **all** $F,p,A$ with the constructed $R$ held fixed and even all address translations, one NOT and $`O(P\ell^3)`$ gates suffice against $U$. The decision can use the known homogeneous spaces $`L_u(\varnothing)`$ before any pin. It never recovers the pin pattern.

At each vertex choose one known primary edge, a request for exterior sites and a core edge in the core. Group all local slope vectors with a one on that edge into cosets modulo $`L_u(\varnothing)`$. Call a coset available if some vector in it has **some** constant right side on the star. Compute removal of a vector and right side by OR of all violating ports, and of a coset by AND of all its removals. These are constant-size increasing tests. Every example has exactly one available coset at each vertex by (2) of [the construction](host.md#the-words), even with pins. Address translations preserve the slope choices.

Accept immediately if some site has no available coset, by positive gates. Accept also if any site has two or more. For that use one NOT on the AND over sites and distinct coset pairs of the OR of their two removals. On the remaining inputs both rails of every coset choice are known by ANDing removals of the other choices and using the removal of this one. Take a fixed linear quotient map per site with kernel $`L_u(\varnothing)`$, and compute the observed quotient coordinates in both rails.

The global linear map from shared slopes to these quotient coordinates is injective. Its kernel is exactly the zero matched difference space proved in [the subcubic graph](blocks.md#a-graph-of-binary-edge-labels). Off $R$ read the shared slopes directly at an endpoint since all elements of the coset agree on each such position. On each separate piece fix a linear left inverse for the map from its own edges of $R$ to the site quotients there after subtracting the off-$R$ contributions. The restricted map is injective by the same kernel calculation. The matrix has dimensions $O(L)$, so two-rail XORs cost $`O(L^2)`$ per piece, or $O(PL)$ total including off-piece work. On inconsistent quotient data any returned shared slopes suffice.

Finally form at each site the possible parity values on the actual enabled tuples for its recovered slope vector, by AND with the slope choice and OR over tuples. Add these possible sets by two-wire binary parity recurrence. Accept if zero is possible. Any supported row produces total zero for **any** shared slopes, so no positive fails. On a negative in this family the true slopes are recovered by injectivity. Their right sides are forced and total one, also after arbitrary address translations by cancellation. Rejection follows. This cost is far below the cap and uses no guess about a surviving local option other than its coset.

Thus recovering all locally viable alternatives can be substantially more expensive in NOTs than deciding the very same examples. This last decision relies on a **known** family of spaces with trivial matched kernel. The count of true witnesses by itself gives no such family to the circuit.
