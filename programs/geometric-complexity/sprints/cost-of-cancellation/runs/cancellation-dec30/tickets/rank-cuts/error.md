# Only one reading needs a growth condition for error

[Coordinate theorem](proof.md) · [Overlapping readings](sketches.md) · hand proof

Here is a strengthening of the error cases of (1) and (7). In both arguments the test family is an affine chart $`w=w_0+A a+B b`$, on which each free feature sees at most one separate argument. On integer dilations $`\lambda w`$ the same separation holds. In the linear-reading case this uses $LA$ and $RB$ for the variable terms, with $LB=RA=0$.

**Claim.** Pointwise error $`o(\lambda)`$ on each fixed ray $`\lambda w`$ suffices, even with arbitrary real-valued features on the right. On the left assume only that differences of each free feature on two fixed rays are $`O(\lambda)`$ along the positive integer dilations. The constant may depend on both rays. It suffices to compare with one reference left argument on the chart. There need be no convergence, local boundedness in the arguments, or uniform error rate. A common offset larger than linear cancels. In particular bounded features can be arbitrary, and linear growth of the values themselves on just that side suffices.

Either side can be the one with controlled growth. In the coordinate construction put the varying negative odd coefficients on the other copy of each active cell if needed, and take directions on the side with the growth bound. On the pinned singleton chart the singleton and its anchor pair agree too. In the linear-reading case interchange the two kernels. This changes neither the tests on identified words nor the domination penalty. The unconditional exact case remains as in the [record lemma](proof.md#a-rank-that-charges-these-operations).

## Center the entire graph

Flatten to one positive part per physical maximum as in the [interval proof](controls.md#2-the-interval-cost-at-a-disjoint-coordinate-cut). Divide all gate values on scaled prices by $`\lambda`$. This divides biases and inputs by $`\lambda`$ and leaves the weights unchanged. Subtract values at a reference $`a_*`$ in the open left box with the **same** $b$. Let $`d_{g,\lambda}`$ denote these normalized differences. Then

```math
 \begin{aligned}
 p_{g,\lambda}(a,b)&=x_{g,\lambda}(a)+\sum_{j\lt g}\alpha_{gj}d_{j,\lambda}(a,b),\\[0pt]
 d_{g,\lambda}(a,b)&=[s_{g,\lambda}(b)+p_{g,\lambda}(a,b)]_+-[s_{g,\lambda}(b)]_+ .
 \end{aligned}
```

Here $s$ is the normalized **full** preactivation at the reference, including all earlier reference outputs. The $x$ entries are normalized differences of the direct left terms including affine skips. The output difference has the affine form $`x_{0,\lambda}(a)+\sum_j\alpha_{0j}d_{j,\lambda}`$. The separate right terms cancel there. For each $a$, the vector $`x_\lambda(a)`$ of $G+1$ direct differences is bounded by hypothesis. No bound on the reference preactivations is used.

## Recover a common left base

Cover the open box by the countably many sets on which $`\sup_{\lambda\ge1}\|x_\lambda(a)\|_\infty\le l`$ for a positive integer $l$, using integer $`\lambda`$. Some such set has closure containing an open subbox by Baire. In that subbox take a countable dense subset $C$ from that set. By diagonal subsequence extraction, $`x_\lambda(c)`$ converges to a vector $x(c)$ for every $`c\in C`$ on the **same** subsequence.

For each rational open ball $V$ in feature space exclude the boundary of the closure of $`\{c\in C:x(c)\in V\}`$. Choose $a$ outside that countable union in the subbox. Take any cluster value $`x_*`$ of $x(c)$ as $c$ approaches $a$ in $C$. It exists by the common bound. For every basis ball containing $`x_*`$, the corresponding preimage in $C$ is dense in a neighborhood of $a$. These choices precede selection of the right tests.

## Infinite offsets do not add records

Now choose the finite list of right prices $`b=c_\sigma-a`$ required for the independent columns, using $`c_\sigma`$ for the negative odd coefficients with the fixed prices absorbed into $`w_0`$. Pass to a further subsequence so that every reference preactivation at every listed right price has a limit in the extended reals. For a finite limit $s$, retain $`p\mapsto[s+p]_+-[s]_+`$. At $`+\infty`$ use $`p\mapsto p`$ and at $`-\infty`$ use $`p\mapsto0`$. For every convergent finite sequence of incoming differences these rules give the true limit. In particular the map at $s=0$ retains both branches.

Induction yields continuous functions $`F_b`$ of the direct difference vector. For all $`c\in C`$ pointwise accuracy on the two rays gives

```math
 F_b(x(c))= h(w_0+A c+B b)-h(w_0+A a_*+B b).
```

Passing to the cluster value gives the same identity at $`x_*`$ with $c$ replaced by $a$. This does not assert convergence of the free features at $a$.

At $`x_*`$ record the three outcomes for finite offsets and the corresponding strict outcomes for the two infinite offsets. Equal records give equal increments in some feature neighborhood, by the same induction as for finite graphs. Use the dense preimage of a basis ball inside that neighborhood and continuity of the **support** to extend equality of the true increments to a neighborhood of $a$. Thus the columns (4) coincide for equal records. The same rank lower bound follows. The proof never interchanges a derivative with a limit of approximating graphs.

The need for centering is visible already in $`[s+p]_+-[s]_+`$ when $s$ diverges and $p$ stays fixed. Taking limits of the two absolute values separately can give an undefined difference. This argument leaves open unrestricted superlinear oscillation on **both** sides with error, and error on a fixed finite price box.
