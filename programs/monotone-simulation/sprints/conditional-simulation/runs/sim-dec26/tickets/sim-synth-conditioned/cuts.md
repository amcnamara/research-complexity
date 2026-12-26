# A constraint on individual proofs at the assigned gap

**Claim.** Assume only the prescribed false-layer rejection of [the conditioned test](prefix.md#model-and-law), a fixed polynomial size bound and one of [the two positive lower bounds](spill.md#two-concrete-old-graphs). On the **same** old true population used in [the all-proof comparison](spill.md#the-mass-that-must-survive-on-a-false-chain), exponentially little winning mass can have a proof that splits cheaply. This includes bypasses of a history. The split may be chosen **after** the input, the proof and the whole labelled placement. No decomposition of the circuit is supplied.

There are two costs. One counts internal gates connecting parts of that proof. The other counts reused positive input labels, but only from specified blocks of the changing groups. Even a fragment of unbounded gate count can be handled in one step if it uses few of those labels.

## A positive filter on flags

Let $G$ be a positive DAG on $m$ flags with at most $S$ binary gates, numbered in topological order. Include an output gate by copying if necessary. Treat the flag and constant input ports as leaves. A proof specifies a set of gates with one rule at each, using both predecessors at AND and one at OR. It contains the output and is closed under the selected predecessors. Raw inputs selected by its rules must be true. Reuse of a gate is free. Choosing just one true rule at a repeated gate suffices for existence of a proof with a given upper bound on its support.

Partition its rules among leaves of a binary tree in arbitrary nonempty parts. Call a leaf part an atom. For a subtree write

* $O$ for gates provided there and used by any rule outside, including the output if provided there, which is always used by an external observer,
* $I$ for gates used there but provided outside,
* $P$ for the set of flag labels selected **directly at ports** there, and $L$ for those in $P$ also selected directly outside.

For a chosen support budget $`H\le m`$ and widths $`w_0,d\ge1`$, the filter has these guarantees.

1. Any input it accepts has a subword of weight at most $H$ accepted by $G$.
2. It accepts whenever a proof on that input uses at most $H$ distinct flags and has a tree with
```math
 |O|,|I|\le w_0,\quad |L|\le d
 \quad\text{on every subtree},\qquad |P|\le d\quad\text{on each atom}.
 \qquad (10)
```

The filter is itself positive and has binary size at most

```math
 \left((S+m+2)
 \sum_{i\le w_0}\binom Si\sum_{i\le d}\binom mi\right)^{C_0}
 \qquad (11)
```

for an absolute constant $`C_0`$. All indices in the sums start at zero. There is no factor for the number of possible trees or partitions.

### States and soundness

Use one wire for each tuple $`(O,I,L,c)`$ of sets satisfying the first three bounds in (10), with $`O\cap I=\varnothing`$ and $`0\le c\le H`$. The invariant when this wire is true at input $x$ is that there is a subword $`p\subseteq x`$ with $`|p\setminus L|\le c`$ delivering $O$ subject to $I$. Precisely, for every $`q\supseteq p`$ the honest evaluation of $G$ at $q$ satisfies

```math
 \forall a\in O,\qquad
 \left(\forall i\in I,\ i\lt a\ \Longrightarrow\ G_i(q)=1\right)
 \Longrightarrow G_a(q)=1.
 \qquad (12)
```

* **Atoms.** Enumerate all sets $p$ of at most $d$ flags with $`|p\setminus L|\le c`$. If at the characteristic vector of $p$, with gates in $I$ forced to one, every gate in $O$ evaluates to one, include the conjunction of $p$ at this state. Eligibility is fixed nonuniformly. For an output $a$, forcing later gates has no effect. If all earlier borrowed gates are true at $q$, forcing them changes nothing there. Monotonicity in the flags proves (12).
* **Joins.** Include an AND of two available child wires at the parent whenever
```math
 \begin{aligned}
 O&\subseteq O_1\cup O_2,\\[0pt]
 (I_1\cup I_2)\setminus (O_1\cup O_2)&\subseteq I,\\[0pt]
 c_1+c_2+|(L_1\cup L_2)\setminus L|&\le c.
 \end{aligned}
 \qquad (13)
```
Use the union of the two witness subwords. Its part outside $L$ is covered by the two parts charged below and $`(L_1\cup L_2)\setminus L`$. To prove (12) at a fixed $q$ induct on the gate number in $`O_1\cup O_2`$. Every earlier gate required by its child rule is either externally available by assumption or supplied in that union. In the second case the inductive implication applies since the required external gates are earlier still. This resolves dependencies going **both ways** between fragments. There is no permission to infer truth along an unsupported cycle.
* **Output.** Start with atoms. In each round OR in all eligible joins from the preceding round, retaining old wires. Use $S$ rounds, enough for a binary tree partitioning at most $S$ rules. Output the state demanding the output gate alone, with $`I=L=\varnothing`$ and $`c=H`$. Taking $`q=p`$ proves the first guarantee. If the number of states is $U$, initialization costs at most $`O(U(m+1)\sum_{i\le d}\binom mi)`$ and joins cost $`O(SU^3)`$, giving (11).

### Completeness

Use the actual sets of each subtree and $`c=|P\setminus L|`$. At each leaf its selected rules certify the atom even with all other flags off, by topological induction after the imports are forced true. The first two inclusions of (13) hold because a needed gate supplied by a sibling is among that sibling's exports. The last inequality is exact. If $R$ is the support outside the parent, then

```math
 \begin{aligned}
 L_1&=P_1\cap(P_2\cup R),\qquad L_2=P_2\cap(P_1\cup R),\\[0pt]
 L&=(P_1\cup P_2)\cap R,\\[0pt]
 (P_1\cup P_2)\setminus L
 &= (P_1\setminus L_1)\ \sqcup\ (P_2\setminus L_2)\space
 \sqcup\ ((L_1\cup L_2)\setminus L).
 \end{aligned}
 \qquad (14)
```

Each label missed outside the parent is either in just one child or in both. This proves the disjoint union and the second guarantee. Under arbitrary guesses only the covering assertion for soundness is used.

## Back to a proof on the labelled graph

Use $`F,m,h,\Lambda,\nu,X,a`$ from [the pair and embeddings (5)–(6)](spill.md#a-pair-fixed-before-the-list), with $`\Lambda\gg\log N`$. Fix one polynomial bound $`S=N^{O(1)}`$ on the charged size including the output copy. Choose $`w_0,d`$ so that (11) is at most $`2^{\Lambda/8}`$ and $`d\gg\log N`$. For a fixed $`B,j`$ draw $`x\sim\nu`$ and the reference placement of $`X(x)`$. Count as special only **positive** graph labels at designated highs of $j$ in the $h$ data groups encoding flags set to one in $x$. In particular neither the old constant edges nor the verifier's other labels contribute.

Define $`W_{\rm split}`$ as the probability of **some** winning proof admitting a partition as above with

```math
 |I|,|O|\le w_0,\qquad
 |L_{\rm special}|\le d b_j/64
 \quad\text{per subtree},\qquad
 |P_{\rm special}|\le d b_j/64
 \quad\text{per atom}.
 \qquad (15)
```

The proof uses the signed DAG with its two rails as inputs. Gate names refer to internal positive gates. For instance, a raw positive port crossing several fragments contributes one special label at a cut however many ports read it. A reused **gate** exporting its value across a cut costs one gate name. Its own input labels belong only to fragments where they are read directly.

Then uniformly in $`B,j`$ and the entire list,

```math
 W_{\rm split}\le (1+o(1))2^{-\Lambda/8}+\exp(-\Omega(r^8)).
 \qquad (16)
```

### Proof

First use one actual draw [as in (7)](spill.md#one-fixed-wiring-compared-with-several-final-histograms), independent of the flags. Compose its positive circuit with $X$ to obtain $G$. It rejects each false flag word of weight at most $`H=\min(m,h+g)`$, since the old weight is at most $`a+g`$. Every subword of a false word is false. By the first guarantee the filter rejects **every** false flag word, even above $H$. Thus (5) bounds its acceptance under $`\nu`$ by $`2^{-\Lambda/8}`$ for every fixed draw. The auxiliary filter is allowed the larger price (11) only in this lower-bound comparison.

Conversely condition on a good final placement under inversion of (7). In the event defining $`W_{\rm split}`$ fix one successful proof and one partition before revealing the live marks. Its negative labels survive with probability $`1-O(r^{-15})`$ by the same estimate as (8). For any one of the sets in (15) with at most $`d b_j/64`$ special labels, the number hit by the high marks is a sum of independent indicators, one per changing high group. At least $`b_j/3`$ highs are available per group on good placements, so the mean is at most $`3d/64`$. The probability of more than $d$ hits is at most $`(3\mathrm e/64)^d`$ by the exponential moment bound. Union over fewer than $`4S`$ sets on **this one partition**, losing $o(1)$. No assumption about the other possible partitions is needed.

Every selected positive flag port in the resulting proof comes from a hit. A flag used on both sides of a cut comes from the **same physical label** on both sides because each changing flag occupies one old edge and there is just one live position in that group. No other true port can supply a flag. Keep the original gate names even for gates now computing constants. We have (10), and the total flag support is at most $h$. The second guarantee forces the filter to accept. The lower side of (7) now gives
```math
 (1-O(r^{-2}))(1-o(1))
 (W_{\rm split}-\exp(-\Omega(r^8)))\le 2^{-\Lambda/8},
```
proving (16). It matters that the small chance of losing the **chosen** partition is multiplicative. A polynomial additive error would discard the conclusion.

### Sizes and interpretation

For a sufficiently small fixed $`\alpha\gt0`$ take $`w_0=\lfloor\alpha\Lambda/\log_2(S+m+2)\rfloor`$. The logarithm of the gate-name sum in (11) is at most $`w_0\log_2(S+1)`$ by padding sorted lists. In the two cases take

* **Sparse host**, $`u=\lfloor v/128\rfloor`$, $`d=\lfloor\alpha u\rfloor`$. The flag sum is at most $`2^{3u H_2(\alpha/3)}`$ by binary entropy and $`m\le3u`$. Here $`\Lambda=\lambda u`$ under the stated external input.
* **Published clique theorem alone**, $`d=\lfloor\alpha y\rfloor`$. The logarithm of the flag sum is at most $`d\log_2(m+1)`$ with $`m\le y^8`$, $`\Lambda=c y\log_2 y`$.

This meets the required filter size since $`\log(S+m+2)=o(\Lambda)`$. For either case $`d\gg\log N`$. A polynomial union over the sampled entries, followed by averaging over menus drawn before the old word, still costs $`2^{-\Omega(\Lambda)}`$ mass.

For example, under the sparse input, with individual rules as atoms the atom bound is automatic. Outside that exceptional mass **every** winning proof must have in **each** binary partition a cut with $`\Omega(v/\log N)`$ crossing gate names or $`\Omega(v b_j)`$ shared special labels. Under the clique input alone the two scales are $`\Omega(y)`$ and $`\Omega(y b_j)`$. Equation (15) extends the conclusion to coarser partitions even if internal gate connections in their atoms are dense. This is a restriction on how winners can be represented. A large boundary gives no certificate of success.

## Verification

[Cuts.lean](Cuts.lean) checks (14), the upper charge on arbitrary guesses and the implication (12) across (13) by strong induction. At trust zero under [the same pinned setup](prefix.md#verification), the only axioms reported were `propext`, `Classical.choice` and `Quot.sound`. [cuts.py](cuts.py) checks 36,864 charge rows and 39,112 semantic joins, including 2,698 where both sides borrow. It compares a restricted two-round filter with direct subword evaluation on 1,536 truth rows of small positive DAGs. Run `python3 -B cuts.py` and the same Lean command with `Cuts.lean`. The full construction, support transfer, probability estimates and asymptotic lower deductions are hand arguments.
