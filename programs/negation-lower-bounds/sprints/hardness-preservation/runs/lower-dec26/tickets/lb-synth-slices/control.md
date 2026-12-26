# Easy balanced cubes and the limit of low degree sources

Use the [promise and fixed seed](fibers.md#target-and-two-errors). A fixed complementary pair for each data bit preserves weight. The first test below keeps both promises on an entire large cube while making the answer easy. The second explains why changing the pairing cannot exactly encode a hard Boolean polynomial of any fixed degree over the two-element field at the needed scale.

## A negative unit clause per active bit suffices

Fix an assigned anchor $p$. There exists a set $U$ of size $2p$ from which **every** eligible witness is missing at least $B$ positions. Indeed for a uniform such set the probability of an exception is at most

```math
m^c \binom{k}{B}(1/8)^{k/2-B}
\le 2^{(1/2-\gamma)k+o(k)-3(k/2-B)}
=o(1).
```

Here $`B=o(k)`$, $`m^c\le 2^{(1/2-\gamma)k}`$ as in [the seed parameters](https://github.com/amcnamara/research-complexity/blob/9867c1095af51e3ad445a978ce9b1495ee728ede/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-cover/cover.md), and $`2p/m\le1/8`$. Discard $B$ specified members of one witness, then bound the probability of requiring the rest by sampling without replacement. This covers every exception.

Take a witness $T$ minimizing $`|T\setminus U|`$. Every true subset of $`U\cup T`$ contains **all** of $`T\setminus U`$. Indeed any witness inside that union has its outside part contained in $`T\setminus U`$, and minimal cardinality forces equality.

For any integer $`1\le a\le B`$ choose $a$ active positions in $`T\setminus U`$. Pin all other members of $T$ high. Pair each active position with a distinct spare in $`U\setminus T`$. Make another $`p-|T|`$ disjoint pairs in $`U\setminus T`$ from remaining spares, and pin unused positions low. There are enough spares since

```math
|U\setminus T|\ge 2p-|T|\ge a+2(p-|T|).
```

Each pair contains exactly one high position, selected by its own input bit. The weight is $p$ and the dimension $`p-|T|+a=\Theta(m)`$. All active positions high means a pivotal winner. Otherwise the necessary outside part is incomplete and the input is false with at most $a$ positions missing from $T$. Thus every word has a required answer. One signed CNF with $a$ **negative** unit clauses testing absence of the corresponding active spares gives all answers on this cube. Taking $a=1$ even balances the two signs. Taking $a=c$ illustrates why the [Fourier test](fourier.md#the-assigned-constant-weight) must vary the cube while keeping the formula fixed.

## A bound for any literal projection of a bounded degree source

Let the hard source be a nonconstant Boolean polynomial $g$ of multilinear degree at most $d$ over $`\mathbb F_2`$, with $r$ relevant bits. This degree differs from the real degree used in [the restriction estimate](fourier.md). Use uniform input, allow any extra irrelevant bits and assign seed positions by constants and signed literals. Let $`\delta_+`$ be the absolute mass of positive inputs failing to map to required winners, $`\delta_-`$ the mass of negatives failing to map to required losers, and $`\alpha=\Pr[g=1]-\delta_+`$. Then

```math
2^{-d}\le \frac{k\alpha}{r}+\delta_++\delta_- .
\qquad (1)
```

Choose a uniform directed edge by choosing the input and one independent uniform relevant coordinate to flip. In each such direction the discrete derivative is a nonzero polynomial of degree at most $d-1$, so it is nonzero on at least a $`2^{-(d-1)}`$ fraction. Indeed fix all positions outside a highest-degree monomial arbitrarily. Its coefficient stays one, leaving at least one nonzero value on the remaining cube by uniqueness of the multilinear representation. Exactly half of crossing edges go from one to zero, by the flip involution.

Charge an edge from one to zero to either failed endpoint if available. The second endpoint is also uniform, so this costs at most $`\delta_++\delta_-`$. From a retained positive only directions in its chosen witness certificate can lead to a retained negative, at most $k$ directions. This proves (1). It uses no constraint on the weight or answer for either lost endpoint. For parity, **all** directions from a positive cross, so already $`\alpha(1-k/r)\le\delta_-`$. Exact transfer of parity requires $`r\le k`$.

For fixed $d$, even $`\delta_++\delta_-\le 2^{-d-1}`$ forces $`r\le 2^{d+1}k`$. Every such source itself has an OR of signed CNFs of literal count at most

```math
2^{O_d(r^{d/(d+1)})}=2^{o(L)}=n^{o(1)} .
\qquad (2)
```

To see this, partition the $r$ relevant coordinates into $`\lceil r^{1/(d+1)}\rceil`$ almost equal blocks. Group monomials by the set of blocks they touch. There are $`O_d(r^{d/(d+1)})`$ groups, each using at most $`O_d(r^{d/(d+1)})`$ bits. Enumerate all lists of group values of the required parity. Within one list test each value by a CNF with one clause excluding each wrong assignment on its bits. Conjoin these CNFs and take the OR over lists. Constants simplify. The literal count satisfies (2) since $`k=\Theta(L\ell^{3/2})`$ and $d$ is fixed. This rules out a superpolynomial lower bound obtained just by inheriting the source's exact depth-three hardness. It leaves sources of growing degree and substantial loss on one side untreated. [The fiber bound](fibers.md#exponent-ceiling) treats even very small retained positive mass in a specific correlation proof.

### Two primary comparisons

[Wesonga, v1, Listing 1](https://arxiv.org/pdf/2609.24188v1#page=2) gives the integer parity bound at three computational layers for all sufficiently large $r$. The stored depth allows the final output wire, so it is at most four with signed inputs. The lower bound on log gate size, including the output vertex in the gate count, is
```math
\left\lfloor
\frac{\left\lfloor \sqrt{\lfloor r/14400\rfloor}\right\rfloor}{48}
\right\rfloor .
```
A nonconstant OR of CNFs of $S$ literal occurrences after removing empty or constant parts uses at most $2S+2$ such gates. At $`r=\Theta(m)`$ the nominal exponent is $`\Theta(L\ell^{3/2})`$. The first mismatch is exact parity at this dimension. At $`r\le k`$ even the upper bound (2) has logarithm $`O(\sqrt k)=o(L)`$. The [published formalization](https://github.com/formalcs/circuit-complexity) uses a different toolchain, Lean 4.33.1 as reported in the paper. I used the stated theorem for comparison only.

[Li and Zhong, v1, Appendix D.1](https://arxiv.org/pdf/2610.27127v1#page=25) use a fixed coefficient word, leaving degree at most two. Without fixing coefficients the source has degree at most three. Both satisfy (1)–(2), including either choice of sign. This conclusion for exact embeddings needs none of their correlation estimates.

## Finite checks

[Edges.lean](Edges.lean) proves the finite mass inequality behind (1) with a permutation in each direction, given the crossing lower bound, endpoint charges and certificate inequality. It passed at trust zero with `propext`, `Classical.choice` and `Quot.sound`. The polynomial arguments and seed control are by hand.

[control.py](control.py) enumerates the 32,896 distinct eligible affine images at $`m=257,k=8,c=2,p=16`$, with toy shortage budget three. Take the squares of the integers from 1 through 32 for $U$, and $`T=\{24i+234\bmod257:1\le i\le8\}`$. The minimum missing count is three. Exactly one eligible image lies in the union. For active sizes one through three the script checks all 3,584 inputs, including a pivotal deletion of every winner. Separately it checks the directed edge inequality for 65,024 pairs of a nonconstant source and an arbitrary Boolean target on three bits, using the target's largest minimum positive certificate size. Replay here with [the pinned setup](fibers.md#reproduction).

```sh
python3 -B control.py
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Edges.lean")
```
