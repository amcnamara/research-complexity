# One blank query turns a hidden choice into a transcript test

**REDESIGN · compare · candidate.** On two matches a hidden symbol alone can be harmless. Test the same two inputs again with the query row emptied. If the second comparison also hides the choice, crossing the two original inputs forces a **strict rise of the actual NOT word** from a positive to a negative, unless the blanked row has its own NOT. Across $m$ nested tests on disjoint stars this costs at least $m+1$ levels of capacity even allowing those exceptions. The distinction is between equality of existing signals on the two matches and continued equality after a common deletion.

Use the [brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. At each sufficiently large order $v$ fix the labelled Lift2 split graph, link trees, constants, request order, matching and first-core singleton charge before the budget. Among $P=16v$ ports a positive contains a coherent assignment of binary edge addresses. A negative is covered by parity equations at all vertices from common two-entry binary edge tables. Require zero error on both full closures and allow arbitrary gap answers. Count all physical binary AND and OR gates and unary NOT gates once, including shared producers and input complements. Inputs, constants, wires, fan-out and depth are free. Circuits are nonuniform. No distribution or external lower bound is used here.

## Observations and their price

Fix any such circuit of size $s\le P^8$ with $k$ NOTs. Let $T$ be the integer formed by their actual **inputs**, most significant first, in any one topological order. It is monotone on the whole cube. At the first differing digit on comparable inputs all earlier complemented values agree.

Classify signals by their variable ancestors in the physical DAG. A pure signal has ancestors from one row, a mixed signal from at least two. Take $H$ to read the outputs of all mixed binary gates having a pure input. This can include the point where a still pure wire enters an already mixed computation. No gate is appended. Equal $H$ on two words implies equality of **every** mixed value there, by induction. A mixed NOT has a mixed predecessor. A mixed binary gate outside $H$ uses only mixed signals and constants.

For the subcube rows in the test, even the shorter [two summaries per nonempty subcube](../l3-mixed-cuts/triple.md#what-is-observed) suffice, at `103d98289526025c64503e3c08c8eca7f0e64a71`. Compare them just at rows where the two words differ. At a first differing mixed AND, a zero pure input at a changed row certifies a zero of the corresponding OR of ANDs on that word. Equality forces zero on the other too. At an OR, use the one pure input on the higher word and the AND of ORs. Here higher refers just to this gate. This uses the original pure functions even if they contain NOTs. A row blanked in both words is unchanged. The whole bank of $162v$ bits costs at most $162s$ **extra** binary gates if built. It can be an analysis tool without assuming slack under the cap.

## The two comparisons

Write $P_i=(A_i,B_i)$ for two positives, $i=0,1$. Here $B$ is one query row and $A$ denotes **all** other rows. Require $N=(A_0,B_1)$ negative. Write $E_i=(A_i,\varnothing)$ with that row blank. Both are negative since an odd defect can be placed at the empty row with constant edge tables. Test

```math
 H(P_0)=H(P_1),\qquad H(E_0)=H(E_1). \qquad (1)
```

These are two separate equalities, without requiring agreement between a positive and a negative. The circuit has only its usual one execution per input. No output on a second execution is supplied to the receiver.

For the star test start with compatible pins and all remaining tuples enabled. At a clean center choose two different symbols. Each match restricts both ends of its four incident edges to that symbol. Choose any arm where the symbols differ as $B$. Swapping just its neighbor row gives a disagreement on the arm. A negative witness uses slope one there, zero elsewhere. The sum of slope contributions on the two ends is odd. Add the charge vector to those contributions and solve the resulting even offset demands along a spanning tree. The two-entry tables cover the whole crossed input. Other matched sites can be held fixed. The same test works if the two matches vary elsewhere too.

## A physical gate or a strict rise

Suppose the first equality holds. If there is no pure NOT at $B$, then either

* $T(N)\gt T(P_0)$, or
* one actual mixed OR has a pure input $a$ from $A$ and a pure input $b$ from $B$, with
  $`a(A_0)=b(B_1)=0`$ and $`a(A_1)=b(B_0)=1`$.

The OR in the second case is zero on $E_0$ and one on $E_1$ because $b$ is monotone and $b(B_1)=0$. Thus (1) forces the strict rise. A pure NOT at a different row cannot pay for the exception.

**Proof.** Assume $T(N)\le T(P_0)$ and the second case absent. Walk the circuit in topological order up to and including the first differing NOT input, or the answer if no such difference occurs. Earlier NOT outputs so far are fixed to common values. Every mixed signal encountered on $N$ must dominate its common value on the two matches.

At a mixed AND high on the matches, both inputs are high there. A pure input takes its value from one of the matches. A mixed input is covered by induction. At an OR high on both matches and low on $N$, neither mixed input can have been high on either match. To supply the two ones while low on $N$, one input must be pure from $A$ and high just on $P_1$, the other pure from $B$ and high just on $P_0$. This is precisely the excluded gate. The argument uses binary fan-in.

A first differing NOT input cannot fall. A mixed one is covered by induction, a pure one from $A$ is unchanged and there is no pure NOT at $B$. A rise contradicts the assumed order. With all digits equal, a mixed answer would therefore accept $N$. A pure or constant answer would take its value from one of the two positives, also impossible. This proves the alternative. It works through arbitrary changes of the query-dependent pure circuits and includes mixed gates deep in the continuation.

**Stable consequence.** In the [terminal contexts](../l3-mixed-cuts/triple.md#one-common-transcript) where the matches have the transcript of an upper word dominating $N$, a rise is impossible. For a pair differing only on one edge, applying the proof in both directions forces **two distinct ORs between exactly those endpoints** when the first equality holds and $B$ has no pure NOT. Their pure truth values are reversed. The blank query necessarily exposes the choice. With several differing arms the other input can come from a different changed row. The two-run test uses actual wires, with no assumption that a later decoder kept the address.

## Count paid comparisons

Suppose there are $m$ stages with (1), starting at a positive $W_0$. At stage $j$ take both matches and the crossed negative below $W_{j-1}$ and set $W_j=P_0$. Require the blanked rows distinct over the stages. All choices may depend on the circuit and earlier choices. Call a stage clean if its blanked row has no pure NOT. Let $q$ count **all** pure NOTs in the circuit.

At each clean stage,

```math
 T(W_j)\lt T(N_j)\le T(W_{j-1}). \qquad (2)
```

The other stages are nonincreasing on $W$. Thus at least $`\max(0,m-q)`$ disjoint intervals $`(T(W_j),T(N_j)]`$ each require a different threshold separating their endpoints. In the [ordered sign list](../../reports/2026-12-28-ordered-signs.md) at `e9c4e3a6bb7b548d62e651b4ce9a44e35429b736` sort the attained $2T+C$ on the promise, where $C$ is the answer. Each such interval contains a fall from one to zero between its two labelled endpoints. Distinct intervals cannot use the same fall even if they touch at a transcript. This counts required signs in the supplied order.

For capacity take disjoint stars and vary just the new star at each step. Choose a topological NOT order putting the $q$ pure NOTs first, possible because all their nonconstant NOT ancestors are pure. Constant NOTs can be put before these and ignored as fixed digits. Tests (1) are independent of the order. Mark every stage whose star contains any row supporting a pure NOT. There are at most $q$ marked stages, even counting all four neighbors. Between them the pure prefix stays fixed. In each of at most $q+1$ runs of unmarked stages (2) forces a strict drop at each step, at most $2^{k-q}-1$ times. Consequently

```math
 m+1\le(q+1)2^{k-q}\le 2^k . \qquad (3)
```

The first bound of (2) uses only distinct blanked rows. The full capacity conclusion (3) uses disjoint changes. No physical OR, NOT, return signal or threshold producer is billed once per potential cut.

One threshold $[T\ge t]$ can be implemented monotonically at cost at most $s$. Cut NOTs to the complements of the proposed digits, start at one and fold the producers backwards using OR for a proposed zero and AND for a proposed one. The first discrepancy decides. An individual comparison with a sign on a tie uses the cut answer in place of the initial one. Computing $b$ thresholds at once costs at most $`u-a+b(a+k)`$, where $u=s-k$ and $a$ counts original binary gates with a NOT ancestor. Gates independent of NOTs are shared once. This is an upper price for an explicit bank. A count of forced thresholds is not an additive lower bound on binary gates.

## A decoder that sees a mixed vector and one scalar

Here is a second version in which (1) is needed only in the **front** of the DAG. First compute a monotone vector $V$ at price $u_0$. Include every varying bypass in $V$. Take $H$ to include $V$ and the mixed gate observations of just this production. Next compute one ordered integer $t$, monotone in $V$, by positive thresholds or by the actual NOT-input word of a circuit on $V$. Require the continuation on a fixed level to be monotone in $V$. It can be one shared binary circuit taking $V$ and the selected level flags. Every physical implementation pays for that circuit as well.

The gate argument now ends at $V$ and gives $V(N)\ge V(P_0)$. Thus $t(N)\ge t(P_0)$ and a tie is impossible. In this version **all** $m$ steps of (2) hold, even with repeated query rows, whenever (1) holds at every stage. If the chosen integer is the actual NOT word, there must be at least $m+1$ attained words. If supplied by other means, the count concerns that scalar. With $L$ levels supplied by all $L-1$ unary thresholds at joint cost $u_1$ beyond the front, the balanced selection and one shared positive continuation of additional cost $u_2$ have total price at most

```math
 u_0+u_1+4(2^{\lceil\log_2 L\rceil}-1)+u_2.
```

At each depth OR the products of active flags with split thresholds, complement that bit once, and route both children. At width $w$ of the tree this uses $w+(w-1)+1+2w=4w$ gates. Pad high labels with constant-false splits. The resulting actual word is exactly the selected label starting at zero. Thus a threshold bank can have much more sharing than a separate computation per threshold. If thresholds use extra raw data, monotonicity in $V$ needs proof. The first result instead tests the full physical DAG.

Equality of just the **outputs** of an arbitrary positive observation on (1) does not suffice. Even the positive bit testing intersection of two two-bit sets agrees on both diagonal points and on both blanks, yet drops on a crossed input. Its internal gates matter. Also, a pure NOT can protect a blank. With bits $a_0,a_1$ and $b_0,b_1$, require both sets live and take the two clauses $a_0\lor b_1$ and $a_1\lor b_0$. Adding $`\neg(b_0\lor b_1)`$ to each query literal before mixing preserves the function and makes both clauses true on a blank query. The two diagonal singleton pairs remain hidden. Here a pure NOT carries the change.

[Cross.lean](Cross.lean) checks the gate implications, the first-difference step for words with unequal endpoints, and the capacity arithmetic given the run count. [cross.py](cross.py) checks the local cases, the pure-NOT exception and small transcript paths. The topological induction, gate interpretation, accounting and host witnesses are hand deductions.
