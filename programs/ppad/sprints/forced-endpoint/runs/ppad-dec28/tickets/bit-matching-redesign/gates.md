# Global rematching requires linear physical size on some easy colour inputs

**Candidate for [sharing](../../../../../../OBLIGATIONS.md).** There is a family of full locality-two prints of length $N$ and width $m$ on which the forced colour costs $\Theta(m)$ gates and producing reciprocal partners on the fixed enlargement costs **$`\Theta(N)`$**, even allowing a logarithmic number of valid survivors and a completely different matching on every print. Here $N=\Theta(m\log m)$. The bounds compare minimum sizes of unrelated nonuniform Boolean DAGs. All gates have binary AND, binary OR or unary NOT type. Constants, input wires, wiring and fan-out are free. Each physical gate counts once. Both tasks have polynomial size on this family.

The lower bound persists if the matching circuit also gets a small shared summary **of arbitrary computational cost**, including outputs of arbitrary colour separators. Reading original data directly, passing it as gate operands or routing it into address fields are distinguished below. The result rules out a sublinear production argument in this model. It leaves polynomial production for general inputs open.

## The fixed task

Use [the bank](../bit-paired-agreement/bank.md) at `ec4bed5d04b931fa4f0b88ee57220096652af982`. For every old $m$-bit vertex $y$ adjoin an edge $a_y\to b_y$, with the old graph and distinguished source unchanged. The three names $y,a_y,b_y$ all project to $y$. A plus is a sink. A minus is a source other than the distinguished one. Each party proposes a mate on the opposite side, accepting exactly reciprocal proposals with the correct roles. One may disable a proposal. Use $m+c$ bits per output, including the fixed tags and any enable bit, with $c=O(1)$. All proposals are on actual tagged names. Any decoding of a shorter representation is part of the circuit.

Require at most $R$ unmatched names and that they all project to actual old answers. There is at least one because the plus side exceeds the minus side by one. There are no designated pairs. The surviving names can be old or new, on either side. An old answer may be matched even when its bank copy survives. On the [printed family](prints.md) take any integer $1\le R\le C\log_2(m+1)$ for fixed $C$.

## From arbitrary partners to scalar tests

At each tagged name, check its role and proposal, and if appropriate the opposite role and reverse proposal. Accept just the unmatched pluses and minuses. Report the digit fields of its projection. These tests meet the requirements of [the erasure argument](transport.md). Only two old role checks are needed, including in the case of invalid or disabled proposals. This costs at most $h=2$ questions about product membership since the bank roles are fixed and the tests of old names have the form (1). If helper implementations use more such questions include all of them in $h$.

For example suppose beyond an arbitrary $b$-bit shared summary each proposal makes at most $p$ adaptive bit reads and $h_0$ membership tests. Allow any number of the common Boolean questions of the specified observation model. With $k=\lceil\log_{3/2}(8R)\rceil$ equation (2) gives

```math
r\le 12\cdot 2^b k\,(3+2h_0+2p/t).
\qquad (5)
```

This conclusion uses no estimate on the number of distinct proposal circuits or labels across the names. They can even be chosen separately for every name before seeing the input. It requires correctness under the common legal replies.

## Counting physical gates, including the direct output wires

Take a single joint DAG at this width. Give it a local tagged argument and the original print. The two output vectors can share any gates. Allow $b$ additional bits depending arbitrarily on the print, common to all evaluations, entering as ordinary wires. The value of $x$ in the construction may also be given in full. First count only the $g$ physical gates of the joint DAG outside the summary. If the summary is implemented inside the DAG one may instead count the whole DAG and take $b=0$.

At most $2g$ distinct print bits enter gate inputs directly. **This observation alone misses direct output wires.** Fix a valid print and evaluate the forward circuit at the $2^m$ bank sinks. At least $2^m-R$ of them have accepted proposals and these outputs are distinct, since each opposite name has a single reverse proposal. For large $m$ this is more than $2^{m-1}$. If fewer than $m$ of the $m+c$ output positions varied with the local argument, there would be at most $2^{m-1}$ possible values. In particular at most $c$ positions can be direct print wires. Apply the same argument to the reverse map on the bank sources. Shared wires can be counted just once. A direction bit in a single common map works by fixing it separately for the two directions.

Thus all evaluations together use a **fixed** support on at most $2g+2c$ raw address bits outside the summary. This includes computation on the print before the local input is used. A direct output of an intermediate value has already paid for the gates producing it. The scalar tests now use this support and at most two membership tests. By (4),

```math
2g+2c\ \ge\ t\left(r-36\cdot 2^b k\right).
\qquad (6)
```

For $2^b\log(R+1)=o(r)$ this is $\Omega(N)$, even if the summary was free. In particular it holds with $b=0$ for **every** Boolean implementation taking the full print. No bound is placed on depth, number of paths, reconvergence, total gate uses or how often a print bit is reread. If complete separator circuits or helper verifiers occur inside this implementation, count their physical gates in the same way. A separately wired circuit per print would have a different support and is outside the claim.

## Attaining the order by changing pairs

Here is a redesign using the whole input. Decode the two parity groups of each slot and the colour bits, at cost $O(rt)$. In every nonstar slot there are two free positive digits and one free negative. Pair the free negative with the larger free positive, leaving the smaller positive. At a star pair $N_0,N_1$ with $P_1,P_2$ respectively and leave $P_0$. For a free word change the first digit paired by this **new** rule. It stays first paired on the other side, so this gives reciprocal matches on all old answers except one positive word. A negative word always has a paired position. Match every bank pair to itself, meaning add the return $b_y\to a_y$. This leaves exactly one genuine projection.

For actual names, read the digit positions by the fixed projection of (1). On valid arguments the selected mate's full name is $w_x(v')$ for the resulting free word $v'$. Form it by evaluating the fixed all-star template at that word and the given colour inputs. This takes linear size in $m$ beyond reading $x$. Indeed the ordered array and its three evaluations have linear size, the second circuit has linear size and the shifted principal word uses fixed positions. A full equality check against the canonical encoding and a check of the free digits can also be included. The sign tests, prefix flags, two output vectors and tag multiplexers require $O(m)$ additional gates. The bank return uses no stored list of bank pairs. Thus the total is $O(N)$ even including both directions, validation and preparation. This is a size witness on the synthetic family.

## Which separator calls this rules out

For ordinary physical gates (6) needs no assumption on any separator. For free observations in (5), one may ask arbitrary Boolean predicates of old answers, with a common rule as in [the erasure argument](transport.md#common-answers). The rule can change with $x$ and answer the varying original colour perfectly while disclosing nothing about the slots. There are two relevant quantifiers.

* A black-box transfer justified for **every** legal sequence of mixed replies must handle this rule for all its predicates, including ones generated at different local vertices. A call that reads the print in order to generate the predicate pays for those reads. A predicate with direct uncharged access to the original input would allow constant-in-the-witness questions carrying arbitrary input information.
* For a polynomial stock of predetermined polynomial-size predicates, the common answers can actually be realized by a **single polynomial-size separator**, conditional on the question's separator hypothesis. For this lower bound fix one $x$ at each original width. The matching must work there too. Hardwire one common bit per predicate at that $x$, simultaneously for all address choices. The following implementation makes the required image unambiguous.

For the latter claim take the usual labelled projection on the old answer graph, or on a polynomial tuple of independent copies via the [signed product](../bit-pair-advice/calibration.md#a-product-for-all-the-predicates-at-once). For exact inputs in the tuple version, use a positive copy of each vertex and a negative copy of each nonzero vertex. Pair a positive tail to a negative head at each mutual edge and pair an isolate to its own negative copy. The distinguished source has no incoming edge and has an outgoing one, so free copies project precisely to $E$. The first matched coordinate then gives the signed product and the rank construction there gives an ordinary graph. Evaluate the predicate at its answer and use [the label compiler](../bit-agreement/two.md) to print it with that first bit. All steps are polynomial in the full source print length and explicitly charged tuple and predicate descriptions.

Tag each such call with the full original print and the stock index, using fresh inert bits $z$ with predecessor output zero and successor output $z$ AND the stored bit. Every incident word has those coordinates zero. Pad to a common strictly increasing polynomial width per source width with zero outputs. The printer is polynomial size including every name, parameter and metadata table. A circuit at the target width reads the tag, checks the source family by extracting the parameters and reprinting, checks $x$ against the hardwired value and verifies the exact labelled print by regeneration. On a match return the stock bit. Otherwise use the assumed separator. Equal inputs require the same reply. The patch is correct because the stock bit is attained for every eligible source with that $x$, so it is forced whenever the labelled graph is unanimous. This argument permits polynomially large hardwired tables and pays for comparison and regeneration. It gives no efficient universal patch over an exponential stock of succinct predicates. Arbitrary calls on other graphs still have their ordinary gate price or must cross the stated shared summary.

In particular no transformation can uniformly obtain a sublinear physical partner circuit merely from the cheap varying colour on this family. There is no superpolynomial obstruction here. The polynomial all-width separator hypothesis on its own still lacks a proof of polynomial matching production on **all** prints.
