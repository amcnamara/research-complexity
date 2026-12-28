# What the two placements cost

This checks the [quantitative steps of the supervisor proof](https://github.com/amcnamara/research-complexity/blob/0c141c4b33b586246b516f41aa5c7b40288d9293/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-191842-unique-witness.md#a-small-enough-network-for-the-hard-matrix). All logs here are binary. Use $M$ for the matrix, $R$ for its row count, $B$ for the number of guest vertices plus edges and $N$ for the first skeleton order. The guest counts resources needed for the projection. The separator receives only input wires and constants.

## Quantitative rank input

**External.** For each sufficiently large integer $n$ set

```math
 m=\lceil n^{3/2}(\log_2 n)^2\rceil,\qquad
 d=\lceil\log_2 m\rceil,\qquad R=dn,\qquad p=dm .
```

Use the binary expansion of the dimension $n$, length $m$ Reed–Solomon evaluation code over $`\mathbb F_{2^d}`$. Fix a binary output basis and the labels of all $p$ binary coordinates. The required external lower bound on the monotone gate cost $D$ of full row rank on subsets of these $p$ columns is

```math
 \log_2 D \ \ge\ \Omega\left(
 \frac{m^{1/3}\log_2\log_2 m}{(\log_2 m)^2}
 \right). \qquad (1)
```

I checked Cavalar, Fabris, Mukhopadhyay, Srinivasan and Yehudayoff, [arXiv:2512.19515v1, full row rank definition](https://arxiv.org/pdf/2512.19515v1#page=6), [Lemma 4.13](https://arxiv.org/pdf/2512.19515v1#page=28), [Corollary 4.15 and final estimate in the proof of Theorem 4.16, printed page 28](https://arxiv.org/pdf/2512.19515v1#page=30). The zero left kernel definition resolves the possible ambiguity for a tall submatrix. The binary expansion is coordinatewise. Inputs are individual binary columns, with no requirement to select whole field symbols together. The theorem headline alone gives an unspecified lower-order exponent, insufficient for the displayed log factors. Constants can be propagated in a binary monotone circuit, and an additive $`O(p)`$ for inputs is negligible in (1).

**Cross-check of the scale.** In the paper's [Theorem 4.3](https://arxiv.org/pdf/2512.19515v1#page=23), use distance threshold $`D_0=m-n-1`$ and dual threshold $`T_0=n-1`$, both strictly below the distances in Corollary 4.15. Then $`D_0\gt 2R`$ eventually. The base of the lower bound up to a positive constant is $`D_0/(R\sqrt{T_0})=\Theta(\log m)`$. Its exponent is bounded below by a constant times $`\sqrt{T_0}/\log p=\Theta(m^{1/3}/(\log m)^{5/3})`$, which suffices for (1). This computation tolerates a fixed change of log base in the length formula. I take the monotone lower bound as an input. I have not verified the underlying lower-bound proof.

## Does the hard matrix have the right network?

A lower bound for some unrelated matrix of these dimensions would leave an embedding gap. Here the code itself gives the needed size. I checked the following version of the additive evaluation argument against [Lin, Chung and Han, arXiv:1404.3458v2, Section II, Lemma 1 and formulas (2)–(6)](https://arxiv.org/pdf/1404.3458v2#page=2). Their normalization divides each subspace polynomial by a nonzero scalar. The unnormalized version suffices and the recursion below proves the cost directly.

Take a nested sequence of binary subspaces $`V_0\subset\cdots\subset V_d`$ of dimensions $`0,\ldots,d`$ in the field. Write $`S_j(X)=\prod_{a\in V_j}(X-a)`$. Starting at $`S_0=X`$, add a vector $b$ outside $`V_j`$ to the basis. The next product splits into the old product and its translate. Inductively,

```math
 S_{j+1}(X)=S_j(X)S_j(X+b)
           = S_j(X)^2+S_j(b)S_j(X).
```

Squaring and addition preserve additivity in characteristic two. Thus $`S_j`$ is constant on each coset of $`V_j`$. For $`0\le t\lt 2^d`$, multiply the $`S_j`$ indexed by the set bits of $t$. This gives a monic polynomial of degree $t$. The first $n$ products are a triangular basis of the polynomials of degree less than $n$, even when $n$ is not a power of two. Evaluation is injective since $`n\le m`$ and the points are distinct. In the fixed binary output basis the resulting matrix differs by an invertible operation on **rows**. Every labelled column subset retains its rank. Select the hard source coordinate in this new basis. No particular old coordinate has to stay hard.

Start with $`2^d`$ coefficients, padding after the first $n$ by zeros. On a coset of $`V_j`$ write the polynomial as $`f_0+S_{j-1} f_1`$, splitting the coefficient array in half. On each of its two child cosets substitute the constant value $c$ of $`S_{j-1}`$ and recurse on $`f_0+c f_1`$. At dimension zero the remaining scalar is the evaluation. Retain the original $m$ locations in order. At every level there are $`2^d`$ coefficient updates, each a fixed linear map of two field elements. Each of its $d$ output bits uses at most $`d+1`$ input bits, hence $`O(d^2)`$ binary additions and wires per update. The coefficients of the maps are fixed off-line. Since $`2^d\lt 2m`$, the $d$ levels cost $`O(md^3)`$ including raw uses of signals.

Fork trees have linear size in total uses, including repeated operands. Give separate endpoints to all $R$ inputs and $p$ outputs. Delete dead internal sites, keep any necessary constant sources and subdivide parallel edges with private relays. A genuine input cannot vanish entirely since the map is injective. The result is a simple acyclic network with undirected degree at most three and $`B=O(md^3)`$. The network determines local constraints on slopes. Its additions and forks are never free gates inside the Boolean circuit.

The [finite control](network.py) compares complete images with the ordinary monomial basis by exhaustive evaluation over fields of orders eight and sixteen. At triples $`(2^d,n,m)=(8,3,5),(8,4,8),(16,3,11)`$ the two images have respectively 512, 4,096 and 4,096 common words. The same coefficient label changes its word in 448, 4,032 and 3,840 cases. This checks truncation, padding and the need to distinguish a change of basis from preserving the individual coefficient labels.

## The size comparison

Set $`\ell=\log_2 P`$, $`u=\log_2\ell`$, $`w=\log_2 u`$. Choose the largest available length $`m\le\ell^3 u^6`$. Successive lengths have ratio tending to one by the formula including the ceiling. Hence $`m\sim\ell^3u^6`$, $`\log_2 m=3u+6w+o(1)`$ and $`d=\Theta(u)`$. Now

```math
 B=O(\ell^3u^9),\qquad \log_2 R=O(u),\qquad
 \log_2 D=\Omega(\ell w).
```

Indeed the cube root contributes $`\Theta(\ell u^2)`$ and the denominator in (1) is $`\Theta(u^2)`$. The remaining $`\log_2\log_2 m`$ tends to infinity. For each fixed $`a\gt0`$, the [extracted inequality](review.md#account-for-every-shared-gate) would give $`D\le R(P^a+1)-1`$ with log at most $`a\ell+O(u)`$, impossible eventually. This rules out **fitting** $`Q=2^k`$ disjoint copies if a separator of size at most $`P^a`$ with $k$ NOTs exists.

## Why the two losses differ

**External.** I checked [Chuzhoy and Nimavat, arXiv:1901.09349v2, expansion definition and Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3). For a fixed degree bound and fixed edge expansion $`0\lt\alpha\lt1`$, a host of order $t$ contains as a minor every simple graph of size at most $`c_0t/\log_2 t`$ for a positive constant $`c_0`$. Decrease the given expansion to $`\min(1/2,\alpha_{\mathrm{given}})`$. Size counts vertices **plus** edges. The theorem allows disconnected guests. Only existence is used. No randomized algorithm, distribution or error is introduced.

For a simple subcubic guest choose one joining edge per adjacency in a minor model. Each connected branch set has at most three attachment points. Join them by a tree inside that set. Three distinct points have a median with internally disjoint arms, including the case of a zero-length arm. If a point repeats, center there. With two or fewer points choose an attachment as center if available. This produces a subdivision. Other host edges remain free on addresses. Compose minor models **before** this step if an intermediate graph has larger degree.

**Packed skeleton.** With $`q=2^{32784}`$, $`L=\Delta+1`$ and $`A=(4L+2)q^3`$, use $`N=\lfloor v/(10A)\rfloor=\Theta(v)`$. In the [pinned graph](https://github.com/amcnamara/research-complexity/blob/3b08d31999346ead42f6f26b64432e6cfdf6d510/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-uniform-host/proof.md#build-the-two-address-graph-before-seeing-any-set) choose at each socket the all-zero tuple. Each cycle edge and link has a private zero-value tree giving a path between the chosen leaves. A tree leaf cannot be internal to a path between other leaves. Thus those paths meet only at the prescribed endpoints. Contracting socket cycles recovers the skeleton as a minor for every allowed shape and matching. This uses no expansion of the completion core.

Take $`t=\lceil C\ell^3 u^{10}\rceil`$, which lies between $`\lceil\log_2 N\rceil`$ and $N$ eventually. Since $`\log_2 t\sim3u`$, choose one sufficiently large constant $C$ so $`B\le c_0t/\log_2 t`$. Each induced graph has degree at most $\Delta$ and edge expansion at least $h$ by the simultaneous packing hypothesis. Apply the minor theorem to these disjoint graphs separately. Their number is at least $`\rho N/t`$. Disjointness persists on composing with the single skeleton model. Consequently the separator requires

```math
 2^k \gt \rho N/t,\qquad
 k \ge \ell-3\log_2\ell-10\log_2\log_2\ell-O_a(1).
```

Here the packing is part of the assigned hypothesis for the supplied first skeleton. To assert existence separately one can assume the [earlier packing theorem](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/packing.md) for some fixed parameters. This does not establish existence for every prescribed $\Delta$. Given the skeleton, the tuple graph has at most $`AN`$ vertices since there are at most $`LNq^3`$ tuples, $N$ anchors and at most $`3LNq^3+N`$ tree interiors, using the leaf counts. Its order plus deficit costs at most $`5AN`$. The slack can be filled with costs eight and five by choosing up to four disjoint edges modulo five and then isolates. The resulting deficit $r$ is even and at least half of $v$. For $`J=1000\Delta`$, put $`b=\lfloor r/(J+1)\rfloor`$. On a connected bounded-degree core skeleton of order $b$, start each cycle at length $`J+(\deg\bmod 2)`$. The remaining length is even and at most $`b+J\le 2b`$ eventually, so add two places on distinct cycles as needed. Place links consecutively and match the two halves of each even unused interval of length at least four. This gives simple chords. The connected core receives every request, at least one per noncore vertex. These existence checks do not restrict which of the admitted connected completions can be used. Fix everything including the first charged core vertex before budgets.

**Any four-regular expander.** Apply the same minor theorem just once to the disjoint union of $Q$ guests. It fits if $`QB\le c_0v/\log_2 v`$. Thus

```math
 2^k \gt \frac{c_0 v}{B\log_2 v},\qquad
 k\ge\ell-4\log_2\ell-9\log_2\log_2\ell-O_a(1).
```

Here $`v=P/16`$ and $`\log_2 v=\ell-4`$. The extra loss comes from the log of the whole order. No simultaneous packing or special completion is used. In each case the constants may depend on the fixed graph parameters. The argument holds at every sufficiently large order, also when there is no circuit at the cap.
