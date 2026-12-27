# Six messages suffice for equality with one erased symbol

**Supervisor alignment · [chain](../../../../../OBLIGATIONS.md) · candidate.** A sender sees a word $A$ of length $k$ over a finite alphabet of size $L$. A receiver sees an index $u$ and proposed symbols $`B_v`$ for all $`v\ne u`$. It must decide whether $`B=A_{-u}`$. Every pair is legal, and fixed before the public coins. Only one message is allowed, all control counts, and descriptions and local work are free. Require success at least $2/3$ on every pair.

**The minimum number of messages is six for $`k,L\ge128`$.** The [lower bound](erased_symbol.md#at-least-six-messages) applies to arbitrary one-way codes. Below is a matching upper bound for all positive $k,L$. It improves the [seven-value construction](https://github.com/amcnamara/research-complexity/blob/7aad4bcae40470bc477607e9da3d7f19851ba3be/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-first-three/independent.md) by letting a hidden symbol occasionally fail its own membership test. That lets us spread more mass across residues for every visible mismatch. The fixed bit length remains three.

## Public labels

Work in $`\mathbb Z/6\mathbb Z`$. Independently at each position $v$, choose the size of a set $`S_v`$ by a fair coin, then choose the set uniformly among all subsets of that size. Conditional on this set give **each alphabet symbol independently** a random label $`h_v(a)`$ with the following probabilities per residue.

| Size | Each residue inside | Each residue outside | Probability inside |
|---:|---:|---:|---:|
| $1$ | $1/2$ | $1/10$ | $1/2$ |
| $2$ | $21/50$ | $1/25$ | $21/25$ |

The sender transmits $`\sum_v h_v(A_v)`$ modulo six. The receiver subtracts $`\sum_{v\ne u} h_v(B_v)`$ and accepts exactly when the residual belongs to $`S_u`$. No position, type or set is transmitted. The ideal acceptance probability on a match is

```math
p_0=\tfrac12(1/2+21/25)=67/100.
```

## What one discrepancy does

At a fixed visible mismatch let $`D=h_v(A_v)-h_v(B_v)`$. The two labels are independent conditional on their common set. Thus

```math
C=\Pr[D=0]=\tfrac12\left((1/2)^2+5(1/10)^2+2(21/50)^2+4(1/25)^2\right)=206/625.
```

After averaging the set, the ordered label pair is invariant under **all** permutations of the six residues. Each nonzero difference has six ordered representations by distinct residues. Consequently the law of $D$ is

```math
\beta\,\delta_0+(1-\beta)\,\mathrm{Unif}(\mathbb Z/6\mathbb Z),
\qquad \beta=(6C-1)/5=611/3125.
```

The differences at distinct mismatches are independent of each other and of the hidden position, even if alphabet symbols repeat. On the uniform component the residual is uniform conditional on the hidden set and label. Acceptance then averages to $`\mathbb E|S_u|/6=1/4`$. With $d$ visible mismatches this proves

```math
p_{d+1}=\beta p_d+(1-\beta)/4,\qquad
p_d=1/4+(67/100-1/4)\beta^d.
```

For every $`d\ge1`$ the worst case is one mismatch, with $`p_1=103787/312500\lt1/3`$. This is pointwise over the legal pairs. The proof does not assume a random source word or an average choice of erasure.

## Finite public tape

Use one of 30 equally likely choices at each position to pick the set, representing each singleton three times and each two-element set once. Use one of 50 equally likely choices for each symbol label, using the counts in the table. This gives $`M=(30\cdot50^L)^k`$ equiprobable outcomes. Take enough public fair bits that $`2^r\ge256M`$. Keep the largest initial segment of the $`2^r`$ integers divisible in length by $M$, and reduce its integers modulo $M$. Outside that segment the sender sends zero and the receiver rejects, both knowing the tape. Conditional on keeping, the law is exact. The discarded probability is less than $1/256$, so true acceptance is at least

```math
(255/256)(67/100)=3417/5120=2/3+11/15360.
```

False acceptance can only decrease. This uses a fixed finite tape, potentially very long. There is no tape-length charge here.

## Consequence and limit

For a binary linear map, extend the independent distinct allowed normals to a basis of the dual space. The images of the corresponding primal basis vectors form the sender word. All but the vector paired with the requested normal form a basis of its hyperplane. Thus a proposed linear restriction supplies exactly the visible symbols. On acceptance apply the prescribed observer gate and table, returning zero on rejection. This is the [independent family reduction](https://github.com/amcnamara/research-complexity/blob/7aad4bcae40470bc477607e9da3d7f19851ba3be/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-first-three/independent.md#which-hyperplanes-this-handles).

In particular the [ordered-pair task](https://github.com/amcnamara/research-complexity/blob/7aad4bcae40470bc477607e9da3d7f19851ba3be/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-short-input/proof.md#task) restricted to all observer sets of size at most two has first separate message alphabet **exactly six** for every compatible balanced coloring at the stated large sizes. Within a slot the singleton normal is all ones and each pair toggles its two ordered off-diagonal entries. Independence follows by checking a diagonal entry and then each pair, and different slots are disjoint. The [lower bound embedding](erased_symbol.md#reduction) uses just one fixed pair across slots. For a triple its normal is the sum of the three corresponding pair normals. The argument does not cover this dependent family, establish a chain separation for the restricted observers, or change the unrestricted endpoint.

## Verification

[Exact enumeration](six_values.py) checks both types, all sets, the difference distribution and convolution through 128 mismatches. [Lean](SixValues.lean) verifies the scalar parameters and bounds for every mismatch count assuming the recurrence and sampling success interval. Permutation symmetry, independence, sampling and the reductions are hand arguments. The converse has the [previous verification scope](erased_symbol.md). Independent review and priority remain open.

```sh
D=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports
python3 -B "$D/six_values.py"
F="$PWD/$D/SixValues.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
  "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F")
```
