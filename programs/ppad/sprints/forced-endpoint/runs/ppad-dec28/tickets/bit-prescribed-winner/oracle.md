# The prescribed winner cannot always be retained

**Theorem.** There is one Boolean oracle $O$ and one uniform deterministic polynomial-time bit test $`E^O(C,w)`$ for arbitrary printed predicates with that oracle. It rejects nonmembers. Whenever exactly three words pass, it picks one of them and every presentation of the same triple at that arity picks the same word. Nevertheless no deterministic polynomial-time oracle test at a proposed word can both retain that winner on every triple and select exactly one genuine member on every singleton. The same impossibility holds with **pairs alone** replacing singletons, in the very same oracle.

This answers the shared-oracle question negatively. Even the requirement to select **at least one** old member at the smaller size suffices for the contradiction. At that size nothing is assumed about agreement of the proposed repair on different descriptions. The algorithm can inspect the entire presentation, compile new ones, use the old primitive inside them and ask the oracle arbitrary other questions.

The [unsigned-choice theorem](https://github.com/amcnamara/research-complexity/blob/390219167ba0be009429305fcb5c067df08b8cef/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsigned-choice/choice.md) still applies here. It gives a choice at all three sizes with no prescribed winner. It follows that forcing retention is precisely an extra demand at which that shared-oracle implication can fail.

## One table for all descriptions

Use the [earlier length encoding](https://github.com/amcnamara/research-complexity/blob/71b65a854ff34f9147bac7cc334655149b933218/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-joint-small-tags/coupling.md), with a different constraint on the blocks. On input $0z$ the oracle holds one raw bit indexed by $z$ in row $`n=\lvert z\rvert`$. For $`d\ge1`$ the other format has length $`(d+2)^2`$. It starts with one, then a $d$-bit code $c$, then a field of $2d+1$ bits containing the unary word length, a zero delimiter, the word and zero padding. Pad the address to length with zeroes. The total before the last padding is $3d+2$. Length determines $d$ uniquely. Reject malformed addresses, bad padding, words of a wrong width and unused formats with zero.

A self-delimiting code gives a deterministic oracle verifier, public input, arity at most $d$ and unary step limit at most $d$. Allow a canonical padding field. Ill-formed codes have empty accepting set. Abort and reject on timeout or a failed verification. Writing a Boolean query costs at least its full bit length, starting with blank query storage. Thus the set $W(c)$ is determined by lengths at most $d$. Cells over $c$ give the bits at proposals. Require zero for a nonmember or size below three. Require the indicator of a fixed common winner $F(W(c))$ on each exact triple. With four or more members any subset of them may be marked. This gives the [finite model](finite.md) literally. A previous legal prefix through complete lengths extends by choosing the fresh raw bits and filling blocks in increasing order, retaining the table decisions already used. One may also retain extra table entries on any finite set of names.

**Cost of the primitive.** Let $L$ cover a printed circuit, its public input, arity, wires and proposal. Test syntax and membership first. A fixed interpreter evaluating gates in order, checking all indices and writing all oracle arguments, has a polynomial bound $t(L)$, for example $`C(L+2)^4`$ using repeated scans of explicit descriptions and stored gate values. Take the constant large enough for the chosen model. Encode that interpreter with the unchanged description and public input, original arity, and its unary bound as one of the codes above. It has $d=O(t(L)+L+1)$ bits and can be produced along with the address in $`O((t(L)+L+1)^2)`$ steps with sequential copying and padding, or the square of this bound by repeated scans. Ask that one bit if the word passes. This defines $`E^O`$ on every size, including arity zero. The same construction handles explicitly clocked verifiers by a fixed polynomial-time interpreter, charging the unary clock. There is no enumeration of witnesses in the test.

All legal circuit descriptions are covered. In particular a predicate with oracle gates can evaluate a compiled copy of this very test. The length decrease is a property of the oracle block that implements each evaluation. A proposed repair is subject only to one polynomial clock on actual inputs. It may exploit more elaborate syntax, and it need not call this implementation as a subroutine. All of its printing, setup, computation, wire and oracle writes, membership checks, failed trials and decoding are charged. Cutting it off by a claimed clock covers all descriptions, including those outside the size promise. Enumerating machines with all polynomial clocks also covers any such algorithm that has its time bound only on the completed oracle.

## Diagonalization

Enumerate clocked deterministic Boolean oracle machines. Give each a stage for $s=1$ and another for $s=2$. In the basic family $`C_n(z)`$ is the single oracle gate asking $0z$ on $n$ bits. It takes $`O((n+1)\log(n+2))`$ printed bits even listing wire indices. The old row has $`x=0^n`$ marked and, when $s=2$, also $`0^{n-1}1`$. Use the identity injection from the finite lemma. The observer executes the proposed repair on this same description at **all** old names in sequence. This is at most two executions, including their separate setup. There is a polynomial $`H=H(n)\ge n+1`$ bounding their aggregate clock, every address length and all code clocks reachable through it. Enlarge $H$ to include writing and testing the basic predicate and its implementing choice address. The same bound exists for the additional polynomial-size presentations below.

Start beyond the last permanently fixed length and every previously retained name width. Extend through length $n$ with other raw bits empty and the choice rules above. Any new table entries used through this length have name width at most $`\sqrt n`$. Take $n$ so large that earlier retained widths are also at most $`\sqrt n`$. Thus even counting **all** names through these widths, the finite lemma needs only

```math
L=2^{\lfloor\sqrt n\rfloor+1}+2
```

initial names as an upper bound, including the old marks' images. Here $L$ denotes a name count, independent of the earlier printed size convention. The active raw bits have length $n+1$ and have not yet been set.

Between lengths $n$ and $H$ take the raw row first, set all other fresh raw bits to zero and use the levels

```math
(n,n^2],\quad (n^2,n^4],\quad \ldots,\quad
(n^{2^{h-1}},n^{2^h}]
```

cut off at $H$. The clock $d$ of any new cell is smaller than the square root of its address length. It can use fresh choice cells only in earlier levels. The frozen prefix and fixed data are identical in both comparisons. For all sufficiently large $n$ a constant $h$ depending on the machine's exponent suffices, with empty levels allowed. There is no common bound on these constants across machines. The final exclusion bound in [the lemma](finite.md) is a polynomial in $H+L+1$ for that constant. Its logarithm is $`O_h(\sqrt n+\log H)=o(n)`$. We can therefore take $n$ large enough for both worlds to exist.

In those worlds the observer sees the very same answers, including on both pair proposals when $s=2$. If it returned zero on every old name keep the smaller row. Otherwise keep the triple row. In the first case it failed to pick any member of a nonempty set of size $s$. In the second it accepted an old name although the unique required pick is new. This test uses the original predicate, so querying another description for a different small-set behavior cannot evade it. A reply at a nonmember cannot repair either failure.

Freeze the chosen prefix through $H$ and the necessary finite winner entries. Later stages do not affect any of its evaluations. Since lengths increase without bound, this defines one total oracle and a consistent table, extending unused coordinates arbitrarily. The choice of a world is a finite existence argument based on the transcript. It does not require the tested machine to compute which world it is in. No randomness or error is allowed.

## Common labels with genuine pairs

In the same enumeration include stages for the following printed presentations, both old sizes, each bit $b$ and each port $`j\in\{0,1\}`$. These use the [earlier marked-block family](https://github.com/amcnamara/research-complexity/blob/83a856aaffdab7ce7c8d88ea47cf025d5470f572/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unique-free-tags/three.md). Here are the witnesses explicitly.

An active two-vertex block has both successors at port one and both predecessors at port zero. Inactive blocks are two-cycles. The root block is active with port zero as designated source and port one a genuine sink. Each other active block has both a source and a sink. No inactive block gives an answer. Use a one prefix on nonroot block indices and canonical zero padding to match graph widths. On the left activate one nonroot block per marked $z$. Give its port $j$ label $b$ and all other answers, including the root sink, label $1-b$. On the right the root sink bears $b$. Activate one nonroot block per increasing quadruple of marked indices and give both ports label $1-b$. Use zero on unused labels. Thus $`\phi(z)`$ can be the concatenation of the left nonroot port $j$ at $z$ and the right root sink. This is injective. It gives a genuine same-label ordered pair exactly when $z$ is marked.

| Marks $r$ | Common labels | Pairs at $b$ | Pairs at $1-b$ |
|---|---|---|---|
| $0$ | $`\varnothing`$ | $0$ | $0$ |
| $1,2,3$ | $`\{b\}`$ | $r$ | $0$ |
| $`r\ge4`$ | $`\{0,1\}`$ | $r$ | $`2(r+1)\binom{r}{4}`$ |

At both compared sizes these are **all** the pairs and the injection applies without any promise on the code fed to the primitive. Their signs are positive for $j=1$ and negative for $j=0$. Form the predicate checking both nonzero endpoint equations with exclusive-or, and equality of labels. Invalid proposals are rejected. These are explicit synthetic oracle circuits with a constant number of copies of the raw predicate, $O(n+1)$ further gates and wire references, and $`O((n+1)\log(n+2))`$ printed bits. Charge the oracle wires too. A test taking the graphs themselves may inspect everything. The observer at the old pairs still costs a polynomial clock, so the same construction defeats preservation even there. At zero marks there is no passing pair. At four or more both labels occur, with no required total on such inputs. The table includes that case for general predicates although our designated raw rows never need four marks.

This says nothing against returning the common **bit** in this example. The obstruction concerns a particular pair's identity. It also imposes no obstruction to retaining one signed copy at every valid pair and adjusting the net to the [unsigned choice](https://github.com/amcnamara/research-complexity/blob/390219167ba0be009429305fcb5c067df08b8cef/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsigned-choice/choice.md) by cancelling or adding copies. All those tags can be required to carry the originating pair and label. No graph routing or fixed-locality reduction follows from this construction.

## A language consequence and the ordinary case

The construction can keep **every** raw row of size at most three by using empty rows at all other lengths. Consider the unary language of lengths with three raw marks. A machine can guess three words of that length in strictly increasing order and check all three marks, using just one canonical computation per ordered guess. There is at most one accepting path. If a deterministic polynomial-time test for this language existed in the oracle, a machine could on the basic family check membership, use that decision on the unary length and invoke $`E^O`$ on a yes answer, accepting the proposed member on a no answer. That would work on all singletons and triples of the basic family alone, already excluded by the stages for that family. The restriction to a family is legitimate because those stages run **every** clocked machine on its fixed descriptions, without any correctness assumptions elsewhere.

Consequently $`\mathrm P^O\subsetneq\mathrm{UP}^O`$. Combining with the [polynomial bound extension of unsigned choice](https://github.com/amcnamara/research-complexity/blob/390219167ba0be009429305fcb5c067df08b8cef/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsigned-choice/bounded.md) gives

```math
\mathrm P^O\subsetneq\mathrm{UP}^O=\mathrm{FewP}^O.
```

The equality uses that earlier result as a premise. The strict inclusion only needs this construction. Neither inclusion asserts a separation in the ordinary setting.

For ordinary printed predicates a sufficient extra premise is deterministic polynomial-time decision of zero versus one accepting word under that promise. After validating a proposal, test for a strictly increasing accepting triple. On every input with at most three members this auxiliary predicate has at most one witness. If it exists, use the given winner test. Otherwise ask whether there is a smaller accepting word than the proposal. At size one or two this second predicate also has at most one witness, so rejecting precisely when it exists picks the least word. The auxiliary predicates have three copies or one copy of the original, plus linear-size order checks, and can be printed with polynomial wire and setup cost. Use total polynomial clocks even off promise. In particular $`\mathrm P=\mathrm{NP}`$ suffices. Whether the original ordinary choice premise alone gives such a repair remains open here.
