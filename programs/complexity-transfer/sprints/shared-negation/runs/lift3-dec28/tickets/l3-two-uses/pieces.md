# Splicing small proof pieces across a common partition

Use [the placement](placement.md) with the same fixed family, two central weights, exact closures and optional additional checks. All circuits are deterministic and nonuniform. Count every physical binary AND, binary OR and unary NOT gate once, including input negations, selectors and shared signal producers. Wires, inputs, constants, fan-out and depth are free. Let $s$ be total physical size and $S=s+P+2$.

After fixing any common weight flags to their **same actual values** at both weights, take the main answer to be an AND/OR circuit on the raw ports. Its AND with the optional checks must be correct. An accepting proof unfolds one true child at each OR and both at each AND, down to inputs and constants. Repetitions count separately in this proof, including through gates used many times. Repetitions incur no additional physical gate cost.

## Statement

In particular take $r=2$ and $d=4$. More generally allow $`1\le r\le\log_2 P`$ integral and take $`d=16r\lceil\log_2(2r)\rceil`$. The following parameters work in both cases.

```math
 \begin{aligned}
 \delta &=1/(4r), & B&=8r^2+1, & \gamma&=1/343,\\[0pt]
 M &= n/(8d), & T&=\lceil64 d B/\gamma\rceil, &
 m&=\lfloor\gamma M/8\rfloor .
 \end{aligned}
```

There is **one** family of $T$ partitions chosen before any proofs, and one placement for the given checks. Suppose a fraction $p$ of its coherent tests at weight $w$ each admit a main proof reading every parity terminal at most $r$ times, except for at most $`h\le m`$ exceptional parity terminals per proof. The exceptions and proof choices can depend on the test. Information terminals, relays, tree nodes, exterior padding and the exceptions can be read arbitrarily often. Then

```math
 p\binom mk
 \le T B (B S)^{B-1}\binom{k+\lfloor h/d\rfloor}{k},
 \qquad
 1\le k\le m,\quad 2(d+1)k\le g .
 \qquad (1)
```

For the question take $p=1$ and $h=0$. It suffices that each inclusion-minimal true set of the fixed main function have **some** proof using each raw port at most twice. Each tested positive contains such a minimal set by finiteness. Its proof works on the positive, and the singleton tuple at each parity terminal converts the port bound to a row bound. A restriction on every row works as well. A bound on proofs on the required positives directly is enough. If the hypothesis is for a main output with other conjuncts, use the corresponding subproof when the joint proof has the bound. Fixing the flags must preserve the claimed proof property.

## A small cut with several pieces

Every proof at a coherent test must use each parity terminal. Omitting one would allow flipping it while retaining all leaves, contradicting the [single-equation negative and guard repairs](placement.md#mixed-inputs-and-their-signs).

Choose one qualifying proof per covered test $x$. Mark every occurrence of every nonexceptional parity terminal. The number marked is at most $rn$. Repeatedly find a deepest subtree of the residual proof with at least $`t=\lceil\delta n/2\rceil`$ marked leaves, remove it as a piece and leave a hole of mass zero. Stop with the residual root piece when fewer than $t$ marks remain, allowing a formal root hole if necessary. Since $`t\ge2`$ for large orders, each removed piece has at most $`2(t-1)\lt\delta n`$ marks by binary fan-in. There are at most $`rn/t\le B-1`$ removed pieces. A piece may contain enormous unmarked subproofs.

Number pieces by removal order, including the last root piece. Record the count and, for each removed piece, the number of its parent piece and the **physical producer** of its root. With a formal root hole this producer is the main output. The total number of patterns is at most

```math
 B(B S)^{B-1}.
 \qquad (2)
```

For two proofs of the same pattern we may choose the donor of each piece independently. Each hole in a chosen parent is indexed by its removed child number. The chosen child proves the very wire required there, because its producer is in the pattern. Thus on any mask containing the chosen raw leaves the main answer is one, by induction from the earliest removed pieces. The donors need neither the same hole locations nor the same choices at ORs. Different occurrences of one physical wire may use different proofs of its high value. The new proof itself need not satisfy a read bound. No proof addresses, subtrees or records of consumers are charged as physical gates.

For a nonexceptional parity terminal $i$, let $`A_x(i)\subseteq[B]`$ be the set of numbers of pieces using it. For this partition calculation give exceptional terminals empty sets. Each set has size at most $r$, and each number appears at most $`\delta n`$ times across the sets.

## Choosing the partitions in advance

For any such assignment of sets, call a block good if **every** selection of at most $r$ numbers misses the sets of at least two different positions in that block. A miss means empty intersection. This property only concerns one proof.

Take a uniform random permutation and group it into blocks of size $d$. Examine the first $M$ blocks. Each next block, conditionally on every past, is good with probability at least $`\gamma`$.

* For $r=2,d=4$ it suffices that all four sets be pairwise disjoint. Each new choice has at least $7n/8$ remaining positions before sampling. The at most six numbers in the previously chosen sets within this block exclude at most $6n/8$ positions. Thus each of the last three choices succeeds with conditional probability at least $1/7$.
* For the general $d$, any fixed selection of at most $r$ numbers touches at most $`r\delta n=n/4`$ positions. The probability it touches all but at most one of the new positions is at most $`d\,2^{-(d-1)}`$ by choosing the possible exception and exposing the rest successively. There are at most $`(B+1)^r`$ selections by padding a list with an unused symbol. Their union has probability at most $`2^{1-d/2}`$ since $`r\log_2(B+1)\le d/4`$ and $`\log_2 d\le d/4`$.

If $G$ is the number of good blocks inspected, successive conditioning gives $`\mathbb E[2^{-G}]\le(1-\gamma/2)^M`$. Thus the probability of fewer than $`\gamma M/4`$ good blocks is at most $`\exp(-\gamma M/4)`$ by Markov. Draw $T$ independent permutations. All fail for a given assignment with probability at most $`\exp(-2Bn)`$. There are at most $`2^{Bn}`$ assignments. Fix a successful family. These are the partitions installed in the host. There is no random choice in the decision.

For each covered $x$ choose one successful partition. Discard all blocks touching any exceptional position of $x$, losing at most $h$. At least $m$ good blocks remain since initially there were at least $2m$. Choose exactly $m$ of them.

## A collision gives one forbidden mask

For each covered $x$ and each $k$-subset $F$ of its selected blocks use the tag

```math
  (\text{piece pattern},\ \text{partition index},\ z=x\oplus{\bf 1}_F).
```

The center $z$ is a counting device. Given another pair $(y,U)$ with the same tag, the differing information bits are exactly $`F\mathbin\triangle U`$. All these blocks belong to the same partition, so their parity positions are disjoint. There are at most $2k$ differing information terminals and $2kd$ differing parity terminals. All other rows of the coherent tests agree.

Consider $`e\in F\setminus U`$. Every parity position in $e$ changes value. Suppose some $i$ there is nonexceptional for $y$. Its set $`A_y(i)`$ contains at most $r$ numbers. Since $e$ is good for $x$ and avoids its exceptions, there is a **different** $j$ in $e$ with

```math
 A_x(j)\cap A_y(i)=\varnothing .
```

Take the pieces of $x$ with numbers in $`A_y(i)`$ and the pieces of $y$ at every other number. This leaves **no** occurrence from $y$ at $i$ and **none** from $x$ at $j$. Pin $i$ to the value from $x$, and $j$ to the value from $y$, inserting these tuples even if the new proof omits either row. At every other terminal use the forced tuples, inserting the value from $x$ if the row would be empty. Keep all nonterminal rows. There are at most $2k(d+1)$ doubled terminals. Pad to the upper weight by adding exterior ports. The spliced proof forces the main answer high and all additional checks pass.

Sum the two equations at $i,j$. The changed information bit $`x_e`$ occurs twice, cancelling regardless of which tuples it received. Every other information bit incident to either position is unchanged because all flips lie in this partition. Each noncancelling information terminal in these equations is therefore pinned. With both parity values from $x$ the sum of the two residuals would be even. The value at $j$ has been flipped, making the sum odd. The [two-position certificate](placement.md#mixed-inputs-and-their-signs) forces rejection, a contradiction.

Thus every block of $`F\setminus U`$ consists entirely of exceptional positions for $y$. Fixing this pair $(y,U)$ in a tag class, there are at most $`\lfloor h/d\rfloor`$ such possible blocks because the partition is disjoint. Now $F$ is a $k$-subset of $U$ together with those blocks, and determines $x$ from $z$. In particular the tag is injective when $h=0$. Count $`p2^N\binom mk`$ pairs using at most $`2^N T B(B S)^{B-1}`$ tags and the proved class size. Cancelling $`2^N`$ gives (1).

## Consequences for the decision

Suppose $`s\le P^a`$ for fixed $`a\ge1`$, $`p\ge P^{-b}`$ with fixed $`b\ge0`$, and $r$ is fixed. With $h=0$, any fixed integer $k$ with

```math
 \alpha k\gt a(B-1)+b
```

excludes $`g\ge 2(d+1)k`$ at all sufficiently large orders. Indeed $`m=\Theta(P^\alpha)`$, so the left of (1) is $`\Omega_k(P^{\alpha k-b})`$ and the right is $`O(P^{a(B-1)})`$. For $`h\le n^{1-\epsilon}`$ with fixed $`0\lt\epsilon\le1`$, replace $`\alpha`$ in the inequality by $`\alpha\epsilon`$, by bounding the final binomial factor by $`O_k(n^{(1-\epsilon)k})`$. At the literal cap $`P^8`$, for $`p=1,h=0,r=2,d=4,\alpha=1/4`$ one may take $k=1025$, excluding even a pair of weights at distance $10250$ or more. These sufficient constants are loose.

The same comparison for growing $`r\le\log_2 P`$ and $h=0$ gives

```math
 g=O_{a,b,\alpha}(r^3\log(2r)).
 \qquad (3)
```

Indeed take $`k=\lceil C B\rceil`$ for a sufficiently large constant $C$ depending only on $`a,b,\alpha`$. Then $`\log_2(m/k)\ge(\alpha/2)\log_2 P`$ eventually, uniformly since $B,T,d,k$ are at most polylogarithmic. Use $`\binom mk\ge(m/k)^k`$ and $`\log_2(TB(BS)^{B-1})\le(a+2)B\log_2 P`$ eventually. Choosing $`C\alpha/2\gt a+b+2`$ contradicts (1) if $`g\ge2(d+1)k`$, giving (3).

This is a constraint on **every** implementation in the stated proof class, after arbitrary redesign or elimination of redundant gates. It makes no assumption that a single balanced subtree has little overlap. It does require limited repeated observations at individual parity rows. A bound only on the total number of leaves could concentrate many reads on the very blocks in a collision. The exception factor in (1) records where that relaxation would cost a separate argument.
