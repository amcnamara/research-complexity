# One extra label bit per product

**PRODUCT · circuit · candidate local repair.** Yes for the whole [one-direction conflict](../l3-many-queries/law.md#a-genuine-conflict-at-the-same-rank-index) at `84d434b9fc193e4cc77f141823c868852b14efbe`. A bank of $q$ fixed linear bits suffices. No branch needs either a supplied choice or a test that the other value of a bit is absent. Each product uses **only one bit** for conditioning. The final answers are indexed by the original long label. Some intermediate products can have conflicting signs. The construction certifies the joint result after combining them.

The useful feature of this family is that the *possible direction of the difference in the observations* is known before seeing the mask. Whether that direction occurs is unknown. More generally let there be a fixed list of $k$ possible nonzero observed differences. The cost below is linear in $`k+1`$. Even with just one dimension of excess, a small such list is a real restriction.

## What the circuit sees

Use the parent notation. At the common cut let $X$ be the actual space of augmented pairs $`(Y,z)`$, and $`D_0:X\to A`$ the projected name with the old short key attached, as in [the inverse test (9)](../l3-many-queries/refresh.md#positive-certification-of-a-simultaneous-linear-inverse). In this family $`A=\mathbb F_2^{r+d}`$ and $`D_0(Y,z)=(Y_{[r]},z)`$ since the auxiliary list is zero. Write $`Vx`$ for all the observations to be returned, namely the boundary, auxiliary part and payload groups. They are linear. The long label $`H x`$ consists of $q$ linear bits of the observed boundary and auxiliary part. Use any good such map. We also allow a different good final map $`H'`$ on the same observations. Good means injective on each fiber. All the notation for maps on $X$ describes the proof. The gates see only records.

Require actual presence for the zero and unit names in $A$ at the designated keys. These are precisely old unit names with key zero and the old zero name with zero or unit short keys. Exactness below assumes full records on these reads and $`D_0`$ onto. Soundness allows arbitrary subrecords. If coverage fails emit no flags. If it passes, the names span $A$, so $`D_0`$ is onto. Under $`\dim X\le\dim A+1`$ its kernel then has dimension at most one. Use the following fixed list of candidate vectors in the observation space.

```math
      \mathcal C=\{0,\Delta_1,\ldots,\Delta_k\},\qquad
      \ker D_0=\{0,w\}\ \Longrightarrow\ Vw\in\mathcal C .             \qquad (1)
```

The zero candidate handles the case of a unique lift. Each query specifies $`a\in A`$ as a sum of named terms, by fixed wiring or by internal complementary signals on a relied-upon read. For every long output label $h$ the required flags give presence and both signs of each coordinate among $x$ with $`D_0x=a`$ and $`H'x=h`$. An empty fiber must produce silence. No target lift is supplied. A conditional query with missing argument flags can be gated off. Contradictory query arguments are outside this interface.

## Circuit

For each coordinate $b$ of $H$ and each $`\delta\in\mathcal C`$ use an independent calculation. For all of the zero and unit readings compute the two flags of each coordinate of

```math
                           N x=Vx+b(x)\delta .                       \qquad (2)
```

Perform (2) **within each complete old record** before OR over matching rows. Equivalently split a unit by the extra bit, toggle the coordinates selected by $`\delta`$ in the one part, and merge the two parts by OR. This is a linear function on actual pairs for each fixed branch. Neither part is required to be inhabited separately. Require at least one value in every coordinate of each needed normalized column, including the one at zero. Apply the same completeness guard to the answers.

1. Multiply the matrix of normalized unit readings by all the requested name vectors. Use the [positive implementation on two signs](../l3-many-queries/refresh.md#a-different-right-side-in-every-column) of binary arithmetic. At this stage signs can be contradictory. Parity joins the two possible pairs per value. For a product use both ones for one, either zero for zero and a joint presence guard. For any choice of one value per input pair, the resulting actual arithmetic calculation is included at every gate by induction, even with reuse.
2. Add the normalized **zero-name** column to every result by parity on the flags. Try both constants $`c=0,1`$ for restoration, adding $`c\delta`$. Require full data, check that the restored boundary and auxiliary part give bit $c$ and the requested long label $h$ at $`H'`$, then emit that data and presence. OR the two attempts for each output flag.
3. Take AND **per final flag** over all $`(b,\delta)`$. This is after restoration and label testing. In particular there is no AND requiring the same conditioning value across different bits.

For equal input and output label maps, $c$ can simply be the corresponding bit of $h$. Computing both choices also handles a change of label. All label tests use positive operations on the internal pairs. Gating separate signs by a common predicate cannot delete the designated evaluation when the predicate holds there.

## Why one branch protects every output

Suppose first that the kernel is zero. With $`\delta=0`$ the unit and zero readings are unambiguous. The product yields precisely $`Vx`$ for the unique lift $x$ of $a$. Restoration does nothing. A wrong label has no answer in this branch. If a needed entry was missing, the branch can only be silent.

Otherwise let $w$ be the unique nonzero kernel element. Pick **in the proof** $`\delta=Vw`$ and a bit with $`b(w)=1`$. Such a coordinate exists because $H$ is good. Then $`Nw=0`$. All normalized observations of each individual unit are identical even if the original readings were incompatible. A complete column therefore has complementary flags at every coordinate. The normalized zero column is identically zero. Since $N$ factors through $`D_0`$, exact arithmetic on the normalized columns gives $`Nx`$ for any lift $x$ of $a$. After restoring with $c$, the observation is

```math
              Nx+c\delta=V\big(x+(b(x)+c)w\big).                    \qquad (3)
```

This is an actual lift of $a$, and the label test accepts only its own address. Injectivity of $`H'`$ ensures that even the OR over $c$ cannot mix incompatible lifts at one address. Thus **one factor of the AND** rules out every wrong bit and every false presence. No step needs to find that factor. This proof allows incomplete data. Coverage and completeness cannot produce a spurious normalized value at that factor.

For completeness take a true target $x$, and now consider **every** branch, even one with $`b(w)=0`$ or an incorrect guess of $`\delta`$. Choose a genuine lift of each unit and take their prescribed sum $`x_0`$. The normalized matrix calculation includes $`Nx_0`$ by the gate induction. The element $`x+x_0`$ belongs to the zero fiber. Its normalized contribution gives

```math
                        Nx_0+N(x+x_0)=Nx .
```

Restoring $`c=b(x)`$ realizes $`Vx`$ and passes both tests. Thus all factors of the AND contain the true output. This works even at the zero query, where the empty unit sum alone would miss a nonzero kernel response. At a true slot with no excess the offset is the ordinary zero. With subrecords only the upper guarantee is required. On actual inclusions of masks the positive circuit also preserves every flag present on a lower mask.

## The two lower masks and the union

Keep the [same shifted continuation and top parts](../l3-many-queries/law.md#a-genuine-conflict-at-the-same-rank-index), the original count guards, and the common physical slot of rank $r$. On both lower masks the extra short map just reads $z$. At their union the only additional direction after clearing the top units is

```math
       w=(e_{r+1}+e_{r+8S+1},0).
```

Hence $`k=1`$. Its observation consists of the boundary unit at $`r+1`$, zero auxiliary value and the first group unit at $`r+8S+1`$ with all other payload bits zero. This vector is fixed by the family, for every $S$, width, choice of top parts, allowed tail weight and either final sign. The upper mask has rank $`r+1`$ although the old slot is retained. The argument uses no indication of which of these masks was given. The other true slot at index $`r+1`$ has the original exact-rank rule. This local test concerns the retained index only.

At unit $`e_r`$ the two actual rows differ by $`Vw`$. A separating bit toggles exactly one of them, making both normalized columns equal. At a deficient bit the two signs of the first payload may persist even at the wrong label. For example use two label coordinates on this difference giving $`(1,0)`$ and translate the first row to label zero. The second coordinate alone permits both payloads at label zero by independent marginals. The first coordinate with the true difference permits only zero there. This remains a valid test with $`q-1`$ deficient coordinates and just one separating coordinate, so majority over choices can fail. At the zero query, omitting the zero-fiber term makes the zero-guess branch return only the zero vector even on complete upper tables. Requiring both bit values at every unit would already suppress the lower masks. These are different failures from trying to read one unconditional coefficient.

This repair also applies when every unit can have two incompatible readings with the same difference, even if the pattern of which lifts are present depends on the unit. There is no fixed choice of the lower representative at each unit. The unconditioned product obstruction in the parent allows neither this nonlinear recovery before the product nor this label-dependent final intersection.

## Physical placement and cost

The common-projection condition matters. Here is an explicit placement on this family, also allowing a growing batch of different columns. Use $`n=2M`$, $`u=\lceil\log_2(n+2)\rceil`$, $`S=n^{\sigma+o(1)}`$ with $`1/2\lt\sigma\lt1`$, $p$ versions and $`d=O(\sqrt u)`$ auxiliary bits as in [the parent](../l3-many-queries/refresh.md). In the [linear-length variant](../l3-many-queries/average.md#a-sharper-scale-with-a-constant-rate-code) take $`S=2^{\lfloor\sigma\log_2 n\rfloor}`$ and $`p=2^{64}S`$. Use $`q=g+O(\sqrt u)`$ and $`\omega=\log_2 7`$. Each of $`Q=\Theta(np)`$ queries has one fixed base name or zero and a combination of $`O(S)`$ common unit directions, as for moving boundary corrections. The base can vary across columns. The conflict itself needs just base names, and the argument works also for arbitrary different internal vectors in this batch. No generation of an arbitrary dense name vector from scratch is being assumed. The fixed group alignment, rank and identity projection in the example are known positions in a circuit. The branch is gated by the existing activation and index flags.

Choose a common long map $H$ for conditioning which separates the indicated difference. On this family one can use any good map at the slot. The original maps for reading records and those for the output can differ. Evaluate the chosen bit of $H$ from the complete boundary and auxiliary data of each original row by parity. For a common map already used for reading, its label gives that bit directly. No requirement that the sender know which row is the real one is added. The calculation uses the actual old records even when the sender's own long map is different.

For each zero or unit read and branch do the following before the product.

* At each sender, use complete rows with the specified original short key. Apply (2) also to its **one coded position** per group by toggling by that coordinate of the encoded guessed difference, which is a wiring constant. OR per value and vote per flag over the sender's original long maps. The activation and equality of indices are required, with silence on a mismatch. At a reliable sender a strict majority of those maps is good. Require majority presence across senders for every required name to imply coverage. At a protecting branch, each claimed bit by a reliable sender then belongs to the common normalized column. On full tables every actual normalized value is present for every branch, since each good map contributes it.
* For the common boundary and auxiliary data vote over versions per sign. A binary sorting network of $`O(p\log^2 p)`$ comparators suffices per flag, with each comparator a binary AND and OR. For example pad to a power of two with zeros, recursively sort halves in opposite directions and use the bitonic merge. Each merge of length $l$ compares opposite halves and recurses on the two halves for $`O(l\log l)`$ comparators. Read the original threshold in the result. For each payload group use the [positive decoder](../l3-joint-operands/decoder.md) at `51fcfb0739894d179b2a5ac46c5fc8c55c6cbf0a` on the $p$ positions, costing $`O(p\log(2S))`$. Permit fewer than $S$ arbitrary versions, including outright loss. At a protecting branch the remaining versions give subrecords of one codeword, which is exactly the decoder's upper hypothesis. In any branch on full tables, each genuine lift gives a codeword included on all reliable positions. By positivity of the decoder, keeping just this codeword on those positions already suffices for its exact message. Thus even on a deficient branch all genuine choices survive. Require complete decoded columns and actual zero readings before use.

This step uses the common equations of the conflict. It cannot pool coded symbols from unrelated right sides. Let $`H'`$ be any good output map at each receiver. Return every auxiliary value by adding the corresponding short units to the specified query. They may be enumerated at factor $`2^d`$. In this family the auxiliary columns are zero. No other list conversion is needed. Each good label at the output therefore identifies a unique pair of the original fiber, even across these auxiliary choices. Retain completeness on each output row.

Extracting from all old rows, including checking the boundary, all stored groups and completeness, costs $`O(np(S+n/S)2^q)`$ up to factors polynomial in $u$ and $`k+1`$ linear. This is once across the common units. The votes and decodes cost $`O(np S)`$ up to the same factors. The right sides split into blocks of $S$ columns. A branch multiplies $`O(S)`$ by $`O(S)`$ against each block with the seven-product recursion, costing $`O(QS^{\omega-1}+S^\omega)`$ total. Add the base name and the zero contribution separately. Even charging a full linear label computation, all output gates and the final intersections for every label, the placement costs

```math
      (k+1)2^{O(\sqrt u)}
       \left(np(S+n/S)2^g+QS^{\omega-1}+S^\omega+QS2^g\right).       \qquad (4)
```

This includes the $q$ choices of conditioning bit. With the original product code one can use $`2^{O(u/\log u)}`$ overhead instead. For $`k=1`$ or $`k=n^{o(1)}`$, (4) saves a fixed power over $`S^2`$ per request at $`g\le c\log_2 n`$ for every fixed $`0\lt c\lt\sigma`$. There is no such estimate here for $`2^g\ge S`$. Even a batch containing all labels costs only one factor $`2^g`$ before overheads. This is independent of the final sign of the continuation.

**First missing implication.** In a general active slot the projected difference of the unique extra direction need not lie in a short public list. Knowing its label difference does not determine its payload across a changing input. The zero-fiber OR in this proof ensures completeness. Replacing a guessed $`\delta`$ by all the independent flags at zero would forfeit complementarity in the protecting branch. Further, distinct sender equations need a transport of the normalized corrections before they can be decoded together. The [local renewal calculation](../l3-local-renewal/local.md) at `50b87fe38240284e80eb5ac53c9094f41b9080bc` has its own distributed reset premise. The common cut here does not supply it. A next test is a rank-one excess with a fixed visible label difference but a growing set of independent possible payload differences. Require simultaneous outputs on all those masks without paying for each possible vector. No claim for two or more excess dimensions is made.
