# Cancellation and a free answer on mixed descriptions

These tests concern the [directed change condition](cover.md) and the [source convention](../../../../../../CONTROL.md) at `42aa24a52fe90123a9fdf7eb7d71019900045588`. They do not assume the full promise has an easy separator.

## Two completions on one printed family

Use $`\ell+4`$ vertex bits. First come the three bits of an integer $v$ from zero through seven, most significant colour bit first. Then a tag $t$ and an $`\ell`$-bit payload $z$. The description parameters are bits $b,y,e$ and a word $h$ of length $`\ell`$.

On tag zero, the three-bit maps propose the edges below by matching successor and predecessor proposals. Where a proposal was not specified, use the same three-bit vertex. Set both output payloads to zero. Preserve the tag in both maps.

* Always include $`0\to 1`$ for $b=0$ or $`0\to4`$ for $b=1$.
* For $y=1$ add $`2\to5`$.
* For $y=0,e=1$ add $`2\to3`$ for $b=0$ or $`5\to6`$ for $b=1$.
* For $y=e=0$ add the two-cycle $`3\leftrightarrow6`$.

On tag one, both maps flip the colour and replace $z$ by $`z\oplus h`$, preserving the other coordinates. This is an involution with no fixed point. Its $`2^{\ell+2}`$ two-cycles supply one crossing each way and no endpoints. On tag zero only payload zero can take part in a mutual edge, since both maps erase the payload. Thus the distinguished all-zero vertex is a valid source, all other endpoints have colour $b$ for $y=0$, and both colours occur for $y=1$. In the extra-path case there are three other endpoints of the same colour, including a source.

The first three outputs of either map read at most the tag and three base bits. Each payload coordinate reads at most the tag and the corresponding payload bit. Use these fixed lists even for functions ignoring a slot. This gives $K=4$ and $`N=\Theta((\ell+4)\log(\ell+4))`$ with names and tables. The colour entries of the successor at tag zero on base vertices zero and two expose $b$ and $y$ respectively. The tag-one payload entries on a zero input expose $h$. They are all **raw printed positions**, with no query cost conversion.

On this family $b$ is a completion with zero gates. The two promised colours exclude a constant. For **any** predicate $G$ on the payload parameters, another completion is

```math
b\oplus(y\land G(h)).
```

It costs at most the cost of $G$ plus five AND/OR/NOT gates. Fix $b=0,y=1,e=0$. Every description bit becomes a constant, a bit of $h$ or its negation. Thus any size-$s$ realization of the displayed completion on the family gives $G$ with at most $`s+\ell`$ gates, generating each complemented input once. There are $`2^{2^\ell}`$ choices of $G$. A circuit of size $s$ on $`\ell`$ bits has a description of $`O((s+1)\log(\ell+s+2))`$ bits, so some choices require $`\Omega(2^\ell/\ell)`$ gates. This cost can coexist with a free wire on exactly the same promised rows. No explicit hard $G$ or hard endpoint bit is inferred.

The [separate completion comparison](https://github.com/amcnamara/research-complexity/blob/c1b1dcee1b9f29b9e7d34e4de234cc9865d12077/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-free-completion/completion.md) prices sums of printed-bit conjunctions and distinguishes real from Boolean extensions. Both alternatives here are Boolean and the resource is physical circuit size.

## What happens to a shared predicate?

Feed $G$ to both arms of $`(G\land b)\lor(\neg G\land b)`$. There are four gates above one copy of $G$. The entire expression equals $b$ on every input. In the [hybrid calculation](cover.md), while only gates inside $G$ have been replaced, the root stays $b$ because the two uses change together. A count of gates reached along both paths could charge $G$ twice. A count of indispensable output changes charges nothing for that initial block. Replacing the circuit by the wire $b$ removes all changes.

The other extreme is a test and its physically separate duplicate feeding XOR. Identical exact outputs cancel, yet one copy can change before the other does. For example take two copies of $`1\land1`$ under an approximate AND that always returns zero. With the XOR implementation from the proof, replacing these two gates flips the output twice before any XOR gate can be replaced. A union can record both changes even though their signed sum is zero. In the general upper bound, even deliberate duplication is unnecessary. The construction uses each test once.

## Finite replay

Run `python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/controls.py`. The [script](controls.py) checks all 64 vertices in each of 32 graphs at $`\ell=2`$. It finds eight blue, eight red and sixteen mixed cases and distinguishes all sixteen choices of the payload truth table.

It also checks all eight input rows, all topological orders and all per-gate replacement bits for two small networks. Allowing independent replacement bits on a row includes choices inconsistent with a fixed approximation model. The checks are pointwise implications that also hold under this relaxation.

| Network | Orders | Traces | Traces with a root flip |
|---|---:|---:|---:|
| Shared conjunction feeding complementary arms | 3 | 768 | 620 |
| Two disjoint tests feeding XOR | 9 | 9,216 | 9,060 |

The checks verify locality of every root flip, the signed telescoping equation, the required direction on correct rows and propagation from one designated test to XOR. The asymptotic bounds are hand proofs.
