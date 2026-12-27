# One increasing bit with polynomial positive clips

## Theorem

Take any nonconstant increasing bit $f$ on $n$ inputs. Suppose the supplied source, including both positive clips and the threshold, has size $s$. In the notation of [the earlier lift](https://github.com/amcnamara/research-complexity/blob/4180d63c4517f0407a120f424783fc4fdde81c8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-ballot/lift.md#claim-and-parameters), for $`1\le p\le n`$ the supplied functions are

```math
H(x)=[|x|\ge p],\qquad L=f\lor H,\qquad U=f\land H,\qquad
f=U\lor(L\land\neg H).
\qquad (6)
```

For any simple graph on $m$ vertices, write $E$ for its edge set and $`d=\max(1,\Delta)`$ for the maximum degree with a floor of one. Use $`k=4nd`$, alphabet size $A$ and the fixed lists and code from [the recovery lemma](recovery.md). There is a single nonconstant increasing bit $g$ on raw length $N$, with split $p'$, such that

```math
\begin{aligned}
N&=mnk A\le 4md n^2(16n)^{256},\qquad p'=kp,\\[0pt]
s'&=O\left(Nnk+m^2+(m+|E|)(n+s)\right)
\end{aligned}
\qquad (7)
```

pays for the **two positive clips of $g$ and the whole one-NOT source together**. Use endpoint $N$. All circuits are exact, nonuniform, with every binary AND and OR and every unary NOT charged once, including input NOTs. Constants, wires, fan-out, depth and fixed wiring choices are free. Take $`m\ge1`$ in (7). For no vertices take the old bit and split, with no sampling conditions to verify.

For any probability law $`\mu`$ on rejections of $f$ there are independent $`X_i\sim\mu`$ and random positive projections $`\pi_i`$ such that $`Z_i=\pi_i(X_i)`$ satisfy the following.

1. $`g(Z_i)=0`$ for every vertex and $`g(Z_i\lor Z_j)=0`$ for every edge.
2. The $`Z_i`$ on every independent vertex set are mutually independent.
3. Each projection is independent of its own $X_i$, uses only constants and uncomplemented input wires, and satisfies $`g(\pi_i(x))=f(x)`$ for **every** $x$.

The circuit is chosen before the law. In fact the projection lists on any one independent set are jointly independent of the entire vector of original samples. This does not require joint independence of the projection lists on the full graph. The size exponents in (7) also work for unbounded degree, since $`d\le m`$.

## Positive validation

Give each vertex a type in the **same** $N$-bit input. Each type has $n$ positions with $k$ cells apiece. A cell has one raw bit for each of the $A$ letters. Any number of these bits can be set. The type is present if some cell is occupied. Use $`a_i,D_i`$ for the $n$-bit words obtained by respectively taking AND and OR of the $k$ cell occupancies at each position of type $i$. In particular $`a_i\subseteq D_i`$. Write $H'$ for the weight threshold at $p'$ on **all raw bits**, with no identification of different set letters.

Fix an order for the two ends of each edge. At a type assign distinct ports among $`[d]`$ to its incident edges. The recovery circuit of that type yields both signs of $`2nd`$ message bits, arranged as $d$ ports of $`2n`$ bits each. A sign may be absent, and on malformed data both signs may hold. This circuit runs once per type.

Compute a positive signal $V$ by OR of the following events.

* Some cell has at least two set bits, there are at least three present types, or two distinct nonadjacent types are present.
* Some $`U(D_i)`$ holds.
* At an edge $ij$ both types have at least $k$ occupied cells and the following check fires. Add their two incident ports bit by bit modulo two using [the positive rule (5)](recovery.md#the-positive-circuit). Split the $`2n`$ results in edge order as $`v_i,v_j`$. Use the positive output sign of

```math
f(v_i)\lor f(v_j)\lor[D_i\not\subseteq v_i]\lor[D_j\not\subseteq v_j].
\qquad (8)
```

In (8) simulate the supplied ordinary circuit for $f$ in both signs. For an AND use AND on positive signs and OR on negative signs. For an OR do the reverse. At a NOT exchange wires. Implement a containment failure by OR of positive $D_i$ bits AND the corresponding zero signs of $v_i$, and likewise for $j$.

Here are the two uses of this circuit. If both occupancy counts reach $k$, each recovered bit has **at least one** sign. Choose one available value for each port bit. The result of (8) on these chosen values is bounded above by the actual output signal, because the circuit uses only positive gates on the sign wires. This includes arbitrary partial and contradictory inputs. On the designated letters of one message per type, when enabled, the signals are instead exactly the signs of the two messages and (8) is evaluated exactly. A disabled check contributes zero, regardless of all signs.

## Full-cube proof

Define the mathematical bit and the two supplied signals by

```math
\begin{aligned}
g&=\left(\bigvee_i f(a_i)\right)\lor (H'\land V),\\[0pt]
L'&=H'\lor\bigvee_i L(a_i),\qquad U'=H'\land V .
\end{aligned}
\qquad (9)
```

The definition of $g$ is increasing. The source will use $L',U'$ directly, with no need for a positive implementation of $f$ on the $`a_i`$.

Below $p'$, every $`|a_i|\lt p`$ since each successful position costs at least $k$ raw bits. Thus $L'=g$ and $U'=0$. At or above $p'$, suppose $`f(a_i)=1`$. We must prove $V=1$. Suppose the first two kinds of events defining $V$ have not fired.

* Nonconstancy gives $`f(0)=0`$. Hence $a_i$ is nonempty and type $i$ has at least $k$ occupied cells.
* Since $`f(D_i)=1`$ by monotonicity and $`U(D_i)=0`$, at most $`p-1`$ positions of that type are used. There is at most one set bit per cell, so this type contributes at most $`k(p-1)`$ raw bits.
* At least $k$ set bits remain, in distinct cells. The first test forces them to lie in one other type $j$ adjacent to $i$. Therefore the check for $ij$ is enabled.

For **any** choice of available signs in this check, either $`D_i\not\subseteq v_i`$ or $`f(v_i)=1`$ by monotonicity. Hence (8) fires. No consistency or promise on the input was used. We have proved $`g=V`$ throughout the high region. Thus on the full cube

```math
L'=g\lor H',\qquad U'=g\land H',\qquad
g=U'\lor(L'\land\neg H').
\qquad (10)
```

This includes the case $p=1$, where the first two bullets cannot hold together. The construction uses exactly one NOT, on the full threshold.

## Price of the shared circuit

The recovery lemma, including occupancies and multiple bits, costs $`O(N+mk^2)`$ across all types. Computing $a_i,D_i$, testing presence and counting up to $k$ occupied cells per type costs $`O(mnk^2)`$. The prefix recurrence updates a count threshold with one AND and one OR. Counting present types up to three and checking every nonedge costs $`O(m^2)`$. The raw threshold at $kp$ costs at most $`2Nkp`$ by the same recurrence. All these terms fit $`O(Nnk+m^2)`$.

At each type use the two supplied positive circuits, even paying for separate copies. Each edge needs $`O(n+s)`$ gates for (8), its two ordinary simulations, the sum of ports, gating and accumulation. There are no uses of uncharged negative input literals. The last ORs, ANDs and the NOT fit (7). In particular only **one** validation is made per edge, with no dependence on a choice of $k$ cells. The input projections, the random law and the proof of existence of fixed wire lists are not operations of the circuit.

## Full projections and the joint drawing

For any type $i$, designate one letter in each of its cells. Copy $x_j$ to the designated raw bit at all $k$ cells for position $j$, and put zero everywhere else including at other types. Then $`a_i=D_i=x`$, all other such words are zero and $`H'=H(x)`$. No mixed or multiple event fires, so $`V=U(x)`$. Equation (9) gives $`g(\pi_i(x))=f(x)`$ on the full cube. This holds even for arbitrary fixed lists of designated letters. It proves nonconstancy of $g$.

Now take independent $`X_i\sim\mu`$. At each ordered edge $ij$ take an independent uniform $`2n`$-bit word $`R_{ij}`$, independent also of all samples. Put in the ports of the two types the words

```math
R_{ij}\quad\text{at }i,\qquad
R_{ij}\oplus (X_i,X_j)\quad\text{at }j .
\qquad (11)
```

Here the pair denotes concatenation. Fill unused ports with zero. At each type encode **one message containing all its ports together** by (1)–(4). Designate those letters and use the projection above. This is where combining the ports before encoding keeps the alphabet independent of degree.

Each word rejects by projection. On a join for edge $ij$ there is no multiple cell, nonadjacent pair or third type. Neither $`U(D_i)`$ nor $`U(D_j)`$ holds. Only this edge could enable (8). If it does, each of its types has at least $k$ occupied cells, all reporting the letters of that type's single message. The recovery lemma gives exact signs. The two port values add to $`(X_i,X_j)`$ and $`D_i=X_i,D_j=X_j`$, so (8) is false. This proves rejection of every required join, also when an endpoint is empty.

Finally fix any independent set and condition on all original samples. Every used edge contributes to at most one of its types. At that end the port is an independent uniform word or its translate by a fixed word. These are distinct independent draws even for two vertices with a common neighbor. Their conditional distribution does not depend on the samples. Forming the whole message and the designated list separately at each type preserves conditional independence and this constant conditional distribution. Removing the conditioning yields independent projection lists on that set, jointly independent of all samples. Applying them to the independent samples gives conclusion 2 and using a singleton gives conclusion 3.
