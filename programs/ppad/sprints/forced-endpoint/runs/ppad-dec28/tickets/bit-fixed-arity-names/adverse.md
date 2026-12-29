# Necessary list length and spread at fixed arity

Take the [same parameters](printer.md#scales) and [promised measure](clock.md#distinct-promised-mass). We test **every** list of products in this split against all permitted sets of errors. One fixed core suffices. The bounds allow repeated indices, repeated prints, and even different core encodings by index. They apply to the clean-majority guarantee, with no assertion that a particular computation makes precisely these errors.

## Paying for a mark

Use at most $M$ terms on just the first field of each of the $2k$ records. Mark all backgrounds in the loop slice satisfying any chosen term, at every promised core. These terms themselves give the positive implication with zero pins. For counting, relax all loop and anchor restrictions except the two initial zeros at the origin, keeping three distinct ordered names per record. In this larger sample space each first name has exactly $`128(k-1)(k-2)`$ completions of the record. The first names are independent and uniform across records.

It suffices that each term pass with probability at most $`e^{-2m^\epsilon}`$ in this comparison space. As in [the binary calculation](../bit-paired-exclusions/adverse.md#budget-for-a-marking) at `5f6cba3b3760eef17c89f1a0002e2fb7c4fa29a7`, even the union over all cores then has promised fraction at most

```math
(2F_n)^{2n} M F_k^{2k} e^{-2m^\epsilon}/B_m
\le 2^{-\gamma m-2(\log_2 e)m^\epsilon+O(n\log m)}
\le 2^{-\gamma m-m^\epsilon}.
```

All thresholds below are eventual at fixed arity. Use natural logs except where indicated.

## Lower bound for all lists

Partition the first fields into $`b_0=\lfloor 2k/h\rfloor`$ disjoint batches of $h$, dropping leftovers. Each batch has $`q=k^h`$ equally weighted ordered words. Put $`f=\lceil2q m^\epsilon/b_0\rceil`$. If a list has length

```math
J_0\le \frac{q\ln(q/(2f))}{-\ln(1-1/(2M))},
```

color the indices independently and uniformly with $2M$ colors. At a particular color and batch, for symbol multiplicities $`c_1,\ldots,c_q`$, the expected number missing is at least

```math
\sum_{j=1}^q(1-1/(2M))^{c_j}
\ge q(1-1/(2M))^{J_0/q}\ge 2f
```

by convexity. The missing indicators are independent across symbols since the corresponding sets of indices are disjoint. A Chernoff bound and a union bound give probability at most $`2M b_0 e^{-f/4}=o(1)`$ of fewer than $f$ missing in any such test. Fix a successful coloring.

For each color allow in every batch just the projected words of that color. Equivalently one may strengthen this conjunction to all projections on at most $h$ of the first fields. Either choice contains the color class, with comparison probability at most $`(1-f/q)^{b_0}\le e^{-2m^\epsilon}`$. The $M$ largest classes cover at least half the indices. Hence any universal strict-majority guarantee needs

```math
J=\Omega_{\epsilon,h}(M k^h\log m).
```

In particular no polynomial degree independent of $h$ can work across all fixed arities. For a proposed fixed degree take a fixed $h$ exceeding it. The same argument rules out a polynomial number of copies if the permitted arity tends to infinity, however slowly, since relations of that one fixed smaller arity eventually remain permitted. These deductions concern this product model and the order of quantifiers in [the claim](evidence.md#claim).

## A shared name appearing in many constraints

The next two obstructions do not restrict list length. In each, draw $M$ terms independently. A per-index chance at least $`(2M)^{-1/2}`$ of passing one term gives expected covered fraction at least $`1-\exp(-\sqrt{M/2})\gt1/2`$. Fix a choice attaining at least this expectation.

Let $`p_0=(1-e^{-2})^h`$, $`f_0=\lceil4m^\epsilon/p_0\rceil`$. Draw $`f_0`$ disjoint uniform $h$-sets of labels by sampling without replacement. Require that none occurs in full among the $2k$ first-name slots. This is a conjunction of arity-$`h`$ relations on distinct slots. For example, a forbidden set containing a given name tests that same name in combination with every choice of the other $h-1$ slots.

For each choice of sets the comparison probability is at most $`O(\sqrt k)(1-p_0)^{f_0}\le e^{-2m^\epsilon}`$. To see this, draw independent Poisson counts of mean two at the $k$ labels. The sets have independent probabilities $`p_0`$ of being fully present. Conditional on total count $2k$ the counts have exactly the multinomial law of first fields. The conditioning event has probability $`\Theta(k^{-1/2})`$ by Stirling.

Suppose each print uses at most $u$ different first names, with

```math
u\le k\big(\ln(2M)/(8f_0)\big)^{1/h}.
```

At each draw conditional on any history, the chance of a fully present set in that print is at most $`(u/(k-hf_0))^h\le2(u/k)^h=o(1)`$. Thus its probability of passing is at least $`\exp(-4f_0(u/k)^h)\ge(2M)^{-1/2}`$. The alphabet may change completely from print to print.

## A directed chain reusing fields

Write $g_0(c)$ for the first successor name at position $c$. Let $`C=16(h+1)`$, $`a_i=C^{-i}`$ and $`f_1=\lceil4m^\epsilon/a_h\rceil`$. Draw a uniform set of $`f_1`$ labels and require the image $`V=g_0^h([k])`$ to avoid it, here renumbering the background positions locally. For every possible path of length $h$ to a forbidden label prohibit its conjunction of equalities. Collapse repeated fields and omit inconsistent paths. This uses only permitted relations.

Under the comparison law $`g_0`$ is a uniform random function. If $`|V|\le a_h k`$ then for some $`0\le i\lt h`$ there are sets of respective sizes $`\lceil a_i k\rceil,\lfloor a_{i+1}k\rfloor`$ with the first mapped into the second. Use the successive image sets up to the first such shrinkage, taking a subset of the former and enlarging the latter as needed. The probability for fixed sets is at most $`a_{i+1}^{a_i k}`$. Using $`{k\choose j}\le(ek/j)^j`$ for both choices, the log of the union bound at this step is at most

```math
k a_i\left(1-\ln C+\frac{1+(i+1)\ln C}{C}\right)+o(k)\le -ka_i
```

eventually. Thus this small image has probability $`\exp(-\Omega_h(k))`$. Conditional on its size the image is a uniform subset by invariance under simultaneous permutations of positions and names. Therefore for any fixed forbidden set the comparison probability of passing is at most $`\exp(-\Omega_h(k))+\exp(-a_h f_1)\le e^{-2m^\epsilon}`$.

If every listed print instead has

```math
|V|\le k\ln(2M)/(8f_1),
```

a random forbidden set misses its image with probability at least $`\exp(-4f_1 |V|/k)\ge(2M)^{-1/2}`$ by successive draws. This detects any such small reachable set even when it moves with the print. In particular, using a bounded number of layers that always reach a sufficiently small closed anchor set within $h$ steps would fail. The [new depth](printer.md#entry-supply) grows with the fixed arity.
