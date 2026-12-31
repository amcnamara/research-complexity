# Which prices force the original projection?

**Yes for the stated test at every length.** The first inequality of [TRANSFER §4](https://github.com/amcnamara/research-complexity/blob/c691460ccd4b460f8770211cf61912e67aab2ca0/programs/geometric-complexity/sprints/universal-winner-sets/TRANSFER.md#4-one-growing-list-size-retains-the-original-problem) uses density in the price space of the retained coordinates. Restricting the test to eligible prices in the canonical neighborhoods loses even the conclusion about the projected pair. This is an author audit of the pre-launch argument, under the [faces obligation](../../../../../../OBLIGATIONS.md). The comparison of minimum sizes under the narrower test is a separate question.

## What continuity gives

Fix $`n\ge2`$, $`r=\lfloor\log_2 n\rfloor`$, $`k=2^r`$ and $`d=n-r`$. Let $P$ retain singles and unordered pairs on the first $d$ labels. Thus $`PU_n=C_d`$. Choose one pair of nonempty polytopes $R,Q$ before any prices. Assume both inclusions of $`R^w=U_n^w+Q^w`$ on the entire faces whenever exactly $k$ words win.

* At $`w=P^\top v`$, all tags and all terms involving silent labels have price zero. The prefix scores are distinct linear forms **as functions** of $v$, since distinct prefixes differ on a single coordinate. Outside finitely many proper equality hyperplanes all their values differ. This is a dense subset of $`\mathbb R^{d(d+1)/2}`$. The unique best prefix has exactly $k$ distinct completions. Each is a winning word.
* Evaluation at this same $w$ on the nonempty winning faces gives the following scalar equality on that dense set.

```math
h_{PR}(v)=h_R(P^\top v)=h_{U_n}(P^\top v)+h_Q(P^\top v)
         =h_{C_d}(v)+h_{PQ}(v).
```

* The three projected supports are continuous finite maxima of linear forms for **fixed** bodies. The scalar equality therefore holds everywhere, including prefix ties. Minkowski additivity and separation of compact convex sets give $`PR=C_d+PQ`$. This recovers all projected faces. It imposes no original-space face identity at an ineligible limit. No maximizer, decomposition or lift preimage has to persist as $v$ varies.
* Composing both lift maps with $P$ costs no inequalities. Hence $`V(C_d)\le W(n)`$. This works for any choice of silent labels on the same pair. Adding these lower bounds would need a separate argument about shared rows. No neighborliness, canonical exposure, bit bound or compilation theorem enters this inequality.

## Adverse test on the very same winning list

Keep only eligible prices in the union of [§3's closed half-radius boxes](https://github.com/amcnamara/research-complexity/blob/c691460ccd4b460f8770211cf61912e67aab2ca0/programs/geometric-complexity/sprints/universal-winner-sets/TRANSFER.md#3-a-cheap-pair-that-passes-every-canonical-test) over the lists of size $k$. Every such list still has its center. Write $`\rho=1/(8D_n)`$. Even in each **larger** box of radius $`\rho`$, at least one unused indicator has price of magnitude at least $`1-\rho`$. Indeed $`n^2+1`$ distinct primes include one larger than $n$, and the list uses at most $n$ residues there. All original prices have magnitude at most $`\rho`$. Thus even the closure of the union of positive rescalings satisfies

```math
(1-\rho)\lVert w_{\rm original}\rVert_\infty
\le \rho\lVert w_{\rm tags}\rVert_\infty .
```

This meets the pure prefix subspace only at zero. Projecting a price by **deleting** its tag entries cannot replace a test at a price with those entries **zero**.

There is also a witness to failure, beyond the gap in the density proof. Use the literal §3 control with its printed occupancy and validity tests. At $`w_*`$ put $-1$ on each of the first $d$ singles and zero everywhere else. The winning set consists exactly of the $k$ completions of the zero prefix, with score zero. Its canonical center was tested. At $`w_*`$ the printed rule has $T=1$ and reads every tag price as used, since $`\min(1,\max(0,2+4\cdot0))=1`$. Every candidate is the all-ones word and passes every indicated occupancy check. No fallback is used. All selected singles now contribute $-1$ each, all other terms zero. The signed output is $`-d\ne0`$.

The implication for the pair uses two separate properties of §3. Its two component supports represent the printed expression at all prices, while correctness for the target is local. The former follows from the wire identities and the two bounds in the published flow argument, valid independently of the mask. For the latter, the unused bucket bounds $T$ in the larger box, the two margins $`1-5\rho\gt0`$ and $`-2+6\rho\lt0`$ give the true union, and private buckets plus outsider separation give exactly the list up to duplication. The outsider gap loses at most $`D_n\rho=1/8`$. Thus the scalar identity holds on an open neighborhood of every point of the smaller closed box. All one-sided derivatives there are equal, giving equality of the supports of the two full faces in every direction and hence both inclusions. The outer boundary by itself gives no such derivative inference.

Consequently this particular restricted witness violates the projected support identity at $`w_*=P^\top v_*`$. One cannot infer the projection identity from passing all those boxes. It neither refutes §3 nor compares the two minima by a different argument. It gives no impossibility statement for other pairs.

## Every original length

$`d(2)=1`$ and $`d(n+1)-d(n)\in\{0,1\}`$, including the repeats at powers of two. For $`d\ge1`$, $`2d\lt2^{d+1}`$ gives $`\lfloor\log_2(2d)\rfloor\le d`$, so $`d(2d)\ge d`$. Some $`2\le n\le2d`$ therefore has $`d(n)=d`$. For any nondecreasing polynomial envelope $p$ for $W$ this gives $`V(C_d)\le p(2d)`$ at **all** positive lengths. Monotonicity of $W$ is unnecessary.

## Verification

[Projection.lean](Projection.lean) proves density of exact multiplicity for distinct continuous linear prefix forms on a complete real normed space with a finite nonempty prefix set and $k$ suffix indices. It proves the continuous extension of an eligible scalar identity, coverage through twice the requested length using `Nat.log2` and the upper-envelope implication. The instantiation by singles and pairs, face evaluation, continuity of supports, separation, lift costs and the box analysis above are hand arguments. The three `#print axioms` outputs list only `propext`, `Classical.choice` and `Quot.sound`.

[replay.py](replay.py) checks the fixed two-bit failure, the length arithmetic through $`n=8192`$ and §2's Boolean penalties exactly. The finite checks do not establish the general arguments. Run from the repository root with Lean 4.19.0 and built mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling math checkout as used here.

```sh
t=programs/geometric-complexity/sprints/universal-winner-sets/runs/winners-dec31/tickets/uw-transfer
python3 -B "$t/replay.py"
export LEAN_PATH="$(printf '%s\n' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean | paste -sd: -)"
(cd lean && ~/.elan/bin/lean "../$t/Projection.lean")
```
