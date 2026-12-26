# Exponential size for sublinear span

**Candidate theorem.** There is no sequence of unbounded side lengths $h$ on which the [fixed three-slot test](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/result.md#which-seed) has positive DAGs of size $`2^{o(h)}`$ with every multislice span at most $`d=o(h)`$. Size counts gates. Descriptions, wires, constants and fan-out are free. Fan-in and multiplicities are finite with no prescribed bound. The proof concerns one output on the entire cube.

Suppose such a sequence exists. Project it to the design in [the same host](host.md) with $n$ base nodes, so $`n=\Theta(h)`$. A positive table gives a yes input and a negative table gives a no input. We only need to separate these two sets. The two symbol alphabets, legal colors and the probe budget $`k=\lfloor n/10^7\rfloor`$ are as in [the coupling](coupling.md).

## Preparing the entire DAG before the frames

For each original gate $g$ let $`X_g`$ denote the vector of its distinct incoming signals. The list of positions may be much longer than this vector. Constants can be absorbed by adjusting the endpoints. There are at most the input count plus the original size many distinct signals, hence $`2^{o(n)}`$ of them. Write $`F_g`$ for the induced increasing bit on formal assignments to those distinct signals, with all repetitions restored inside the gate.

Use [the partition construction (3)](ball.md#common-centers-without-enumerating-them-in-the-circuit) with $`u=1000(d+1)`$ on patterns reachable on the original slot cube at this gate. There are at most $`2^m`$ patterns for $m$ slot inputs, where $`3h\le m\le3h+2`$. Every projected input pattern is included. This gives $`2^{o(n)}`$ partitions and a common part radius $`w=o(n)`$. For each gate prepare [the scores (1)](ball.md#the-filters-and-scores) at radius $w$ in a shared auxiliary real circuit on its earlier Boolean signals. Insert those binary real gates immediately before $g$ in a topological list, after its inputs. No original value is changed. Counting even the input nodes, the full list has size $`2^{o(n)}`$.

Use each node value as an ordered score in [the density certificate lemma](certificates.md). Thus $`E_g`$ on each side describes eligibility **after** removal at the preceding auxiliary scores and **before** removal at $g$. For each original gate, partition and tree position in [formula (2)](ball.md#combining-the-tests), supply the following family to the same lemma. Its members are indexed by the parts $C$ of the partition. On the positive side use

```math
\{x\in E_g:\ X_g(x)\in C,\ \text{the node for the center of }C\text{ returns }1\}.
\qquad (13)
```

Here $x$ denotes the table on the side being used. On the negative side use its own eligibility and require value zero instead. Include the entire formula root. The primary input graph on each side is determined by the table and its own fixed frame. All sets in (13) can therefore be specified before the other frame is seen. At one position they are disjoint over $C$ because each pattern has one part. The number of families is subexponential. There is no charge requiring one application of score removal per center.

Choose the simultaneous pair of frames. In what follows $`\lambda`$ and $`\eta`$ always refer to the side in question, with their different constants in (11).

## Good nodes and the return to an earlier score

A list node is good if there are first and second partial words on a common domain of at most $`2k`$ nodes, with legal colors (5), and numbers $`v_+\gt v_-`$ such that

* for **every** extension of the first word the cell has fraction at least $`\lambda`$ of tables eligible immediately before the node with value at least $`v_+`$,
* for **every** extension of the second word the analogous fraction has value at most $`v_-`$.

The two sets of extensions are unrestricted. Their colors outside the held domain need not agree with any matching. The output is good with empty domain by correctness and the final eligible densities. Consider the earliest good node.

A constant is impossible. For an input edge the thresholds force presence on the chosen positive witnesses and absence on the chosen negative witnesses. Choose any positive extension and one such positive table. By [the conflict property](host.md#what-changes-in-the-cells) there is now one specified base edge. Choose a total color word extending the held colors and avoiding violation at that edge by [the reservoir argument](coupling.md#keeping-additional-answers-legal). Inverting the chosen positive symbols on these colors gives a full negative word extending its partial word. A negative witness contradicts the conflict property.

We record a move used twice below. Suppose a monotone function on one or two earlier real scores has strictly separated values on available witnesses for every extension of a legal pair on a domain $T$ of size at most $`16k`$. The witnesses have survived removal at those earlier scores. One witness on each extension suffices. The function may be chosen after fixing the frames.

1. Choose any positive extension and one witness. For each argument of the function, take a positive score certificate at its value on **that same witness**. Extend the held colors legally to the union of $T$ with both probe sets, of size at most $`18k`$.
2. Use the chosen positive word and these colors to set the second word on that domain, then complete it arbitrarily. A corresponding negative witness has strictly smaller value on some argument, by monotonicity. Keep just the positive certificate domain $U$ of that argument. Obtain the negative certificate domain $V$ at its value on this negative witness.
3. Extend the retained colors legally from $U$ to $`U\cup V`$. Keep the negative word. Keep the original positive symbols on $U$ and choose positive symbols on $`V\setminus U`$ that map the prescribed negative symbols to the new colors. By the two score certificates the earlier argument is good with its two actual values as thresholds and the **full** density $`\lambda`$ on each side.

Thus the earliest good node cannot be an auxiliary score. The move also rules out a separating literal or binary comparison on earlier scores at the end of a short formula, even if that comparison had no place of its own in the list.

## At an original gate

Let the earliest good node be $g$. Its values are bits, so the witnesses are accepted and rejected respectively. Use [the joint word law](coupling.md#random-words), filling partners of held nodes as there. Conditional on the resulting words draw tables independently and uniformly from the respective witnesses in $`E_g`$. This sampling is well-defined by goodness. Let $`X,Y`$ be the two vectors of incoming Boolean signals.

If $`X_i=1`$ and $`Y_i=0`$, the two witnesses give the positive and negative score certificates of that earlier signal, since they belong to $`E_g`$. Their probe restrictions cannot have a legal completion on the union. Otherwise the score lemma makes that signal good, contradicting earliest choice. Thus [the concentration argument (7)–(9)](concentration.md) applies, including when one signal occurs in many positions. There is a center $c$ for which both word marginals have the following property except on probability at most $`1/50`$ each. At least half the cell's eligible witnesses have incoming pattern within distance $u$ of $c$.

Select a partition that puts all reachable patterns in this ball in one part $C$. The center used by the formula is the designated center of $C$, which may differ from $c$. Every member of $C$ lies within its radius $w$, so the formula agrees there with $`F_g`$. At the root of (13) on these typical words the corresponding member has cell density at least $`\lambda/2`$.

**Obtaining a common legal domain.** On each typical first word take a disjoint-set certificate for this root member, choosing deterministically from the first word alone with frames and part fixed. Do the same on typical second words. The chance that either is atypical or that the first probe is illegal together with the held answers is at most $`1/50+1/50+1/100\lt1`$. Fix successful words. Keep the colors just on the first probe and extend legally to the union with the second probe. Preserve the prescribed first and second symbols on their respective probes, which is possible by (5) and their agreement on the intersection. We now have a legal domain of size at most $`2k`$. On all extensions the root members for the **same** part have respective densities at least $`\lambda\,2^{-1-50n}`$. There is no conditioning of the defect on both probe sets.

## The bounded number of Boolean levels

Maintain a legal pair for the current tree position with positive and negative densities of its two sets (13) bounded below on all extensions. Use the same $`E_g`$ and $C$ throughout.

* At an OR choose a first word extending its prescription. Some child accepts at least the current promised fraction divided by the fan-in, measured in that cell and restricted to $`E_g`$ and $C$. Apply the disjoint-set lemma for that child. Extend the held colors legally to include its at most $k$ new coordinates. Preserve the chosen first word there, supplying second symbols by (5). All negative witnesses for the OR already reject this child. The old domain has been retained.
* At an AND use the second word and the rejecting fraction instead. For new coordinates choose first symbols that realize the colors with that second word. Every preceding positive witness passes the chosen child.

Each step costs at most $k$ more coordinates and reduces the promised densities by a factor of at most $`2^{51n}`$, since the tree size is $`2^{o(n)}`$ and the certificate loses a factor $`2^{50n}`$. Padding constants cannot yield a separating constant. Throughout at most eight Boolean levels, even just before taking the next certificate, the density is at least

```math
\lambda\,2^{-1-50n-8\cdot51n-n} \gt 2\eta
\qquad (14)
```

for all large $n$ by (11). The domain is at most $`10k`$. We therefore reach a literal or a monotone test on at most two of the prepared scores. Its witnesses are still in $`E_g`$. The return move above produces an earlier good node, the final contradiction.

All depth-dependent density losses were incurred inside a single bounded-depth tree. The list of actual scores can have arbitrary depth and reuse. Returning to a list node restores the original density requirement. No simulation by a circuit of size exponential in the span times the logarithm of the arity is used.
