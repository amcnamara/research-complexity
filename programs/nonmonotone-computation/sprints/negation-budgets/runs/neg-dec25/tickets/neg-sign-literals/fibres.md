# Tight corrections with some input bits fixed

**SIGN · middle · structural test.** Here is a way to use internal gates even if the source law offers no positive copies of a common guard. It computes a specified one-sided correction of a draw by tracking **distinct** positions in a proof. The tractable and adverse examples both have weight guards. The adverse example will also admit the [aggregate construction](votes.md) at zero literals.

## Which positions have to be kept?

Identify a word with its set of ones. Fix the marked positions $J$ before seeing the word. Write $`u\preceq_J x`$ if $`u\subseteq x`$ and $`u\cap J=x\cap J`$. Every positive computation with complements confined to $J$ is increasing in this order. Define

```math
U_J f(x)=\bigvee_{u\preceq_J x} f(u),\qquad
L_J f(x)=\bigwedge_{x\preceq_J v} f(v).
\qquad (6)
```

These are the least increasing majorant and greatest increasing minorant for this order. Indeed every admissible majorant dominates every term in the first expression and every admissible minorant is below every term in the second. Transitivity gives the stated monotonicity.

For one shared switch $`f=A\lor(B\land\neg G)`$ with positive $`A\le B`$ and $G$, both bounds are tight everywhere exactly when $J$ contains every direction $i$ for which some $`i\notin u`$ satisfies

```math
B(u)=1,\quad A(u\cup\{i\})=0,\quad G(u)=0,\quad G(u\cup\{i\})=1.
\qquad (7)
```

These are exactly the falling edges. Necessity follows by comparing the endpoints. Sufficiency follows by adding the missing unmarked bits one by one. This is the minimal orientation criterion of [Koroth and Sarma, Propositions 8–9](https://arxiv.org/pdf/1404.7443v1#page=6) specialized to the two branches. It does not bound the size of a circuit implementing (6).

One can also mix upper and lower choices. For a law of signed advantage $`\delta`$ as [defined here](votes.md), suppose $J$ and the choice of side depend on the source draw and fresh input-independent randomness. At each target-zero word require probability at most $`\delta/4`$ of choosing the upper side and finding $`u\preceq_J x`$ with $`f(u)=1,f(x)=0`$. At each target-one word impose the dual condition on the lower side and a falling pair starting at $x$. Each adverse flip costs twice its mass in signed advantage. Thus (6) suffices for advantage $`\delta/2`$ provided its implementation has polynomial mean size and $`\mathbb E|J|=O(1)`$. The comparable witness can depend on the draw and the word. The probability concerns **existence** of any such witness.

## A gate table for exact upper correction

Assume $`G(x)=[|x|\ge t]`$ for $`1\le t\le n`$. A proof in the given positive DAG for $B$ chooses one child of an OR, both children of an AND, and ends at variables or ones. Unfold only for this definition. The support of a proof is the set of distinct labels used. A proof is enabled if its support is contained in the input. For a proof of support $P$, let $`q=|P\setminus J|`$. Then

```math
U_J f(x)=A(x)\lor\bigvee_{\text{enabled proofs of } B} [q+|x\cap J|\lt t].
\qquad (8)
```

Indeed $`P\cup(x\cap J)`$ is a valid witness below $x$ if the test passes. Conversely an accepting witness either makes $A$ true at $x$ or contains an enabled proof satisfying the test. Marked ones count even when the proof omits them.

Here is a sufficient structural bound on the given $B$.

1. Let $`S_v`$ contain the unmarked labels below gate $v$. Use the exact syntactic set. Let $`R_v`$ consist of those labels of $`S_v`$ that also appear below the **other** child of an AND along **some** path from the root to this occurrence of $v$. Take the union over paths in the DAG. Equivalently propagate outside labels from the root, adding the sibling scope at ANDs, taking unions at shared gates and intersecting with the receiving scope. OR siblings never need to be added.
2. For each gate supply a list of at most $w$ possible subsets of $`R_v`$. Retain only proofs whose intersection with $`R_v`$ is listed there, at every occurrence of every gate in the proof. Require **one** retained proof on each inclusion-minimal word of $B$ of weight below $t$. All subsets work when $`|R_v|\le\log_2 w`$. The coverage test admits smaller lists.
3. At each gate keep a positive bit for each listed mask $T$ and count $`0\le q\le n`$. Its meaning is that some retained enabled proof at the gate has exactly this mask and this many distinct unmarked labels. A variable supplies its raw value at the indicated singleton or empty mask and cost one or zero according as it is unmarked or marked. One supplies the empty proof, and zero supplies none.

At ORs keep the child's count and project its mask to $`R_v`$. At ANDs combine every pair of true child entries using

```math
T=(T_1\cup T_2)\cap R_v,\qquad
q=q_1+q_2-|T_1\cap T_2|.
\qquad (9)
```

Discard unlisted results and take an OR into each remaining state. A label in the parent boundary that is used by a child is in the child boundary. Every unmarked label used by **both** children is likewise in both child boundaries since they are AND siblings. Hence (9) counts the union exactly. At a shared gate, different consumers may choose different enabled proofs on the same input. By induction the bits have their specified meaning with one table per gate.

At the root use (8), testing at least $`|J|+q-t+1`$ ones among the complemented marked inputs. This costs $`O(n^2)`$ binary gates by prefix counting and at most $`|J|`$ distinct NOTs. The restriction to retained proofs is harmless. Any low witness for $B$ contains a minimal one. A retained proof enabled there uses only its labels, hence still works after adding back the marked ones of $x$. The total size for source size $s$ is

```math
O\!\left((s+n+1)(n+1)^2w^2\right).
\qquad (10)
```

Thus polynomial $w$ with one fixed exponent suffices under polynomial **mean** source size. Neither the masks nor their unions are chosen by reading negative input bits. They index fixed wires.

For the lower correction use the dual $`f^*(x)=\neg f(\bar x)`$ with branches $`B^*\le A^*`$ and threshold $`n-t+1`$. Apply the table to the positive DAG $`A^*`$ and dualize the answer. On the consistent rails the dual of a raw variable remains raw, and that of a negative literal remains the same literal. This gives $`L_J f=(U_J f^*)^*`$ with the same bill. In particular either side suffices for exact conversion when (7) is covered.

## Many repeated labels with one essential complement

Use $d$ independent three-by-three boards, one bit per edge and one extra bit $y$. Set $`t=3d+1`$. Let $B$ demand a nonempty row and column throughout, using the literal AND of those ORs grouped by board. Let $A$ require $B$ and some board having at least four edges. This is a variant of [SHARE's additive price test](../neg-share-eliminate/weights.md) at `cff622e60b41ac41628b751006e6e8e565b87f5c`.

The live region consists of permutation matrices on every board and either value of $y$. Thus (7) selects precisely $y$. A proof at any live word repeats all $`3d`$ selected board labels. There are $`6^d`$ different permutation supports. Yet $`|R_v|\le9`$ inside a board and no boundary between boards. With $`J=\{y\}`$ the table recovers the answer with one complement. The direct check is $`B\land(C\lor\neg y)`$ where $C$ is the four-edge event. Conversely every exact implementation must complement $y$. Mixing this switch with weight $`(1-\delta)/2`$ and $B$ with the rest gives a law for increasing target $B$ with worst signed advantage exactly $`\delta`$. The conversion keeps every draw.

At a permutation support $P$ every proof uses the same labels twice. Even if the marked bit is set to zero, any nonnegative occurrence price vector certifying that proof by comparison to **all** unmarked supports of size $`3d+1`$ must give $`\sum_{i\in P} w_i\lt w_j`$ for each absent board edge $j$, by comparison with $`P\cup\{j\}`$. Each such vector isolates one support as its cheapest $`3d`$ labels. The internal masks thus bypass an exponential list on the given producer. This comparison concerns additive proof tests only.

The induced boundary of an AND gate can greatly exceed the intersection of its immediate child scopes. For example first conjoin a long list of variables in a chain, then append the same variables again one at a time. Immediate intersections have size at most one. All earlier labels are exposed to later repetitions. The selected masks criterion can still use a single mask per gate on this example.
