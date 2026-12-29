# Constant reads with only quadratically many simultaneous errors

We can strengthen the sparsity bound to quadratic in the number of coordinates. Retain [the whole domain and cost conventions](law.md#quantifiers) and write $`n=m-1`$. Change the operation. On any generated pair it takes at most **47 fixed other rows** per output. Every promised row can be hit within $`18m+3w+2=o(N)`$ gates. Every DAG with $s$ gates hits at most

```math
4m^2+14m+12+n^2+n+32s(3/2)^w+\left\lfloor\frac{s}{m+1}\right\rfloor . \qquad (6)
```

Thus every $`s=o(N)`$ gives at most $`(5+o(1))m^2`$ simultaneous hits. The [directed and ordinary size comparisons](comparison.md) hold with exactly the same constants. The proof of [the pool lower bound](addresses.md) still applies. We do not claim the paired-address variant has (6).

In [the first construction](law.md), a complete base can activate one match per field on every nonempty subset of noncolour coordinates. We restrict the active supports to faces of a Boolean cube with the origin removed. To define those faces equivariantly, let a circuit first present the binary name columns in any order. There is no intrinsic order of noncolour coordinates in the law. In a generated history the column promise gives information that would cost many reads to recover on arbitrary inputs. In particular, we have to catch the case where the circuit repeats some columns and omits others.

## Additional addresses and raw inputs

Retain $T$ and $W$. Add $`n^2`$ small control rows. Their bits $`L(i,j)`$ are indexed by $`i\in I`$, $`j\in V`$, $`j\ne i`$. For $`j=0`$ use the unused 26th common symbol with colour rule $`\neg x_i`$. For $`j\in I`$ use the fifth common symbol with colour implication in order $`(i,j)`$. Use the same nullary zero predecessors as in [the base packing](law.md#other-control-and-base-rows). Denote the enlarged control set by $`T'`$. Take $`L(0,j)=L(i,i)=0`$ implicitly.

For each nonempty $`U\subseteq I`$ use a validation row $`J(U)`$ with constant-one colour successor, unary copies of self on $U$, nullary zero elsewhere and zero predecessors. These are distinct from $`T'`$ and $W$ by the colour and arity rules. Finally let $`Q_i`$, $`i\in V`$, have successor colour $`\neg x_i`$ and all other records nullary zero. These are input probes only. Some already belong to $T$. Even $`Q_0`$ is promised. The only raw positions changing across the $`Q_i`$ are the $w$ bits of the first name at the colour successor.

As before require one positive state $a$ and a second operand $u$ bearing neither binary tag. Keep the two token signatures and selections. Allow one additional instruction when the four token-test bits are $0000$, $`u(Q_0)=0`$, and the mask $`H=\{i:u(Q_i)=1\}`$ is nonempty. On generated operands the only possibilities are **unsigned** bits of this colour name. Indeed a constant pattern cannot qualify and each complementary name bit reads one at $`Q_0`$. Conversely every such raw name bit qualifies, since the four token-test rows all have nullary colour successor. It suffices on generated inputs to test $`u(Q_{m-1})=1`$ for nonemptiness. This is a short implementation of an invariant test. The raw name bits provide precisely the $w$ sets

```math
H_j=\{i\in V:\text{binary digit }j\text{ of }i\text{ is one}\},
\qquad 0\le j\lt w
```

with digits numbered from the low end. The coordinate labelling used by the implementation is the actual printed one. Applying a permutation to such a column need not give another terminal.

## Phases and defaults

With a token, ready still starts a record on OR and the sixteen writing phases work exactly as in [the first law](law.md#a-total-equivariant-law). A token AND from ready now resets. A name instruction can only collect. After writing, a successful history goes through collecting, validating, marking and matching, encoded by 17 through 20 in the five phase bits. Each step in this table requires the indicated instruction. The frozen data and name relations are copied at every step.

| Old phase | Gate with the other operand | New phase and action |
|---|---|---|
| Ready or collecting | AND with a name bit | Collecting. From ready start with zero losses. Set $`L(i,j)`$ if already set or if $`i\in H`$ and $`j\notin H`$. |
| Collecting or validating | AND with a token | Validating. Launch or continue the union tests below. |
| Validating | OR with a token, requiring $`a(J(I))=1`$ | Marking. Replace pending by the selection mask. |
| Marking | OR with a token | Marking. Accumulate pending by OR with the selection mask. |
| Marking or matching | AND with a token | Matching. Launch or continue the face tests below. |

Keep losses frozen from validation through matching, and zero them in ordinary ready and writing phases. Clear pending in collection and validation. Freeze pending in matching and call its set the marks. Any disallowed step resets exactly as in the first law with zero losses. The binary recognition, flip and token rows keep their old output rules. All other locations default to the ordinary result except as specified below. In particular, collecting writes no validation or match bits there. The old contents of either bank are ignored at a fresh launch.

## Certifying all the axes

On the total domain read the relation $`i\preceq j`$ given by $`L(i,j)=0`$. In a generated collecting history this is precisely inclusion of the sets of seen axes on which the respective coordinates have value one. Ignoring repetitions, let $K$ be the set of seen digit positions. Every subset of $K$ occurs as a profile. The quotient by equality of profiles is the Boolean lattice on $K$. The atoms are the singleton profiles. Their principal up-sets pulled back to $V$ are exactly the masks $`H_j`$ for $`j\in K`$.

Use that description to define a total equivariant extraction. Require a preorder with zero least. Take the quotient by mutual comparison. Form its atoms, send each class to the set of atoms below it, and check that this gives an order isomorphism onto the full power set. On failure use an empty family. This check is polynomial in $m$. Reject before enumeration if the number of atoms exceeds $w$. On success there are at most $m$ subsets. The construction needs no choice of an ordering of atoms. Each atom class supplies representatives lying in its own mask and no other, so unions of subfamilies are unambiguous.

On a validation output write zero at $`J(U)`$ unless $U$ is the union of a nonempty subfamily $A$ of extracted masks. For one mask write one. For larger families launch with zero. On continuation require, for **every** $`H\in A`$, both the earlier single-mask test at $`J(H)`$ and the test at $`J(\bigcup(A\setminus\{H\}))`$. This is the [same deletion recursion](law.md#why-the-short-implementation-works). At validation round $t$ exactly the unions of one through $t$ distinct seen masks pass. The AND token vanishes on all these rows. Across every generated history the possible local errors of this type occupy only $`2^w-1=n`$ addresses, since there are only $w$ actual raw masks. Crucially $`J(I)`$ passes only if every mask has been seen, because coordinate $`2^j`$ lies only in $`H_j`$.

For a generated-pair implementation test whether $U$ is a union of **numerical** masks, using the public print of $U$ alone. The candidates are the bits $j$ with $`2^j\in U`$. Reconstruct their union and compare. For a singleton family read just $`L(2^j,0)`$ to tell whether its mask was supplied. For two or more use zero at launch and a single deletion on continuation. Missing masks force that conjunction to vanish regardless of pivot, by induction on rounds. This includes the case that the pivot itself is missing.

Only a validated state can enter marking. On arbitrary columns require also that the extracted profiles on $V$ give a bijection onto the $w$-dimensional cube for entry into marking and for all steps from marking or matching. Otherwise reset. This extra check is implied on generated histories by the launch invariant and the frozen losses, so it costs no additional reads there.

## Matching faces and reaching unused rows

With a full frame call a nonempty support $U$ eligible if $`U=C\setminus\{0\}`$ for a face $C$ of the extracted cube. A face fixes some axes and varies the others freely. For a singleton always use the one-point face. For a larger eligible support the face is unique. Its size before removing zero is either $`|U|`$ or $`|U|+1`$ and only one can be a power of two. Write $d$ for the dimension of this chosen face.

When the new phase is matching update the eligible rows $`W(h,U,f)`$ as follows.

* For a singleton demand both the old base test and a mark at that index.
* For larger supports launch with zero. On continuation split the face at each varying axis, delete zero if present and use the two earlier bits for those supports with the pattern restricted to them. Require both bits for **every** such split.

Both children are nonempty. For a split of dimension $`d\ge1`$ the largest chosen child dimension is exactly $`d-1`$. The only possible drop below this is a punctured edge represented by a singleton, and the other child then keeps full dimension $`d-1`$. Hence at matching round $t$ a bit is one precisely if

```math
d+1\le t,\qquad U\subseteq\text{marks},\qquad \text{all requested values on }U\text{ match}.
```

The singleton rule gives the induction base. The children partition the support, so the time test and the two data tests give the same result for every axis. On generated operands the full frame is the numerical cube up to ordering of axes. Test eligibility by trying $U$ and $`U\cup\{0\}`$ as numerical faces, and take just one varying axis, say the least. This costs two reads. All face and union operations of the total law are equivariant, using sets of axes and all possible splits. Even the total rule requires only polynomial work per output, by enumerating at most $`3^w`$ faces and the profile classes.

On a matching continuation apply the [outside flip test](law.md#a-total-equivariant-law) to **every** row except $`T'`$ and the eligible match rows. This includes $`J(U)`$ and **ineligible** match rows. There the rule does not need to maintain an active match. Its only match probes are at the full support $I$, always eligible. The resulting program is exact on all generated pairs, with any prior resets, signs or reuses.

In particular, using only the match recursion for *all* of $W$ would leave nonfaces unreachable. With the stated rule every such row can instead be written into the base and hit like any other full target. Reset and write in $`1+17m`$ gates, present all $w$ raw name bits, validate for $w$ rounds, mark every noncolour coordinate in $n$ ORs, then use $`w+1`$ matching rounds and one last continuation. This gives the claimed $`18m+3w+2`$. For an eligible match row write its requested pattern and mark every coordinate. When its match first passes, it gives a local error since the AND token vanishes there. The two constant resets hit all of $`T'`$ between them.

**Probe accounting.** Start with the twelve common reads of the first construction plus $`J(I)`$. For control and base rows include $`Q_0,Q_{m-1}`$ to recognize the additional instruction. A loss cell can also need $`Q_i,Q_j`$. Other base cells require at most the old two extra addresses. For eligible match rows use two children or a base cell and a mark. For outside rows use the old 32 reads. At a validation row budget **both** the 32 outside reads and one loss or two smaller validation rows, with addresses fixed before seeing the phase.

No extra $`Q_i`$ tests for recognizing a name instruction are needed **outside the small controls**. This is because validation outputs, match outputs and outside flips all require an AND with a token, whose four-bit signature differs from the name instruction. All other steps use the ordinary value there. In particular an unused match row can be classified numerically before the phase is known. It takes the outside branch if needed. Thus at most $`13+32+2=47`$ other addresses suffice including the overlap at validation rows. The additional work of constructing the short lists is polynomial in $N$. The implementation uses no state external to its two operands.

## A bound charging real marks

The validation errors cost at most $n$ addresses as shown above. Each flip outside the active match bank needs all $n$ noncolour marks at the same frozen base. Charge these distinct marking gates plus a launch and the hitting gate. These $`n+2=m+1`$ physical gates cannot serve two different words since all fields in that base are uniquely determined. This argument covers even validation rows when reached by a flip. All actual control and auxiliary rows still satisfy [the ordinary guard](comparison.md#a-single-guard-and-the-same-length-bound).

It remains to count errors at eligible matches. For each distinct such hit choose one occurrence. For every $`i\in U`$ assign that row one prior physical gate that marked $i$ on its frozen chain. Distinct indices use distinct gates. A hit on a face of dimension $d$ requires at least $`2^d/2`$ such marks, including for the chosen singleton convention.

Fix one physical marking gate at $i$. **All** matches charged to it have its same frozen base even if the circuit branches into different sets of later marks. At dimension $d$ at most $`\binom wd`$ faces contain $i$, since the free axes determine all the fixed values from $i$. For each face and field at most one pattern can agree with that base. Thus if $`E_d`$ counts distinct match hits at dimension $d$, then

```math
2^d E_d\le 32s\binom wd,\qquad
\sum_{d=0}^w E_d\le 32s(1+1/2)^w .
```

Adding $`|T'|`$ and the other two counts proves (6), since $`\log_2(3/2)\lt1`$ and $`N=\Theta(m\log m)`$. The [smaller projection and same-length estimates](comparison.md) use only the outside charge and the guard, so they transfer unchanged. The same $`m+1`$ shared OR copies disable every token. Collection alone can still occur, but no validation or matching can start. Hence every ordinary completion can avoid all errors outside $`T'`$ at that cost.

## Checks and scope

[CubeCharge.lean](CubeCharge.lean) formalizes the incidence count with actual marks indexed by physical gates and the dimension sum, from the per-row and per-mark hypotheses. In the [same Lean setup](law.md#formal-check) run `CubeCharge.lean`. Both `oneLevel` and `total` report `propext`, `Classical.choice` and `Quot.sound`. The extraction of the frame, legality of short probes and attribution of actual marks to the same base are hand arguments. For validation, [Deletion.lean](Deletion.lean) applies on the set of masks with the singleton predicate that a mask has been supplied.

[faces.py](faces.py) checks all subsets of seen axes and repeated presentations at $`w=2,\ldots,6`$. It recovers their atoms, tests union validation and transports the resulting full frames, then checks the child dimensions, pivot agreement and per-mark face counts. At $`m=4`$ it also checks the added prints and all signed raw positions. [face_replay.py](face_replay.py) starts from completed records with deliberately stale auxiliary bits and checks the new phases at this width. Of $990$ test prints, $141$ lie in $`T'`$, $696$ are eligible matches and $153$ are other targets. The latter include $112$ ineligible match rows. The tests reach all $696+153$ targets, including all validation rows, and check that missing masks or missing marks prevent the corresponding transfer. Maximum prefetch is $46$ here because $`J(I)`$ can itself be local. These are finite tests, with the phase transition from arbitrary earlier gates covered by the hand argument.

```sh
python3 -B "$here/faces.py"
python3 -B "$here/face_replay.py"
```
