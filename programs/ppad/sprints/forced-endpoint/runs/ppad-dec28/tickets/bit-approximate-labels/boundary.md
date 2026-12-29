# Colour and partial labels

## Constant colour

Every old input used for the lower bound has answer colour blue. For this subfamily one can preserve colour by a constant print of width $m$ for $`m\ge3`$. In the order colour, $a,b$, padding, take

```math
                    F=(0,1,a,0),\qquad G=(0,b,0,0).
```

Indeed $G(F(x))=(0,a,0,0)$, so only zero and the unit vector at $a$ have an outgoing mutual edge. They give a two-edge path with sink $(0,1,1,0)$. There is one forward and one backward read, with distinct names, and no varying print entries. It is the labels that allow the comparisons in [the obstruction](projection.md). On this family returning blue already meets the colour requirement. An arbitrary separator need not implement any readable labels.

## A growing exact prefix on both colours

For comparison, use the [single-copy compiler](../bit-variable-projection/upper.md), Sections 1–4 at `4e9f08f1586b19b95a745d1de8a4c23efeb4dd5b`, as a separate construction input. It rests on the [inner interface](../bit-linear-uses/interface.md) and [three-read compiler](../bit-linear-uses/compiler.md) at `88c2a2a5a876348c1a8fd3105b7e2ec99d3f5c34`. This use is independent of tensor compression. Here is the specialization needed.

For any old instance of the question the sink is $S(S(0))$. Let $B$ be a power of two between $`\log_2(m+1)`$ and $`2\log_2(m+1)`$, and $`h=\max(1,\lfloor m/B\rfloor)`$. Let $v$ contain the first $h$ sink bits, including colour, and then $m-h$ zeros. The following fixed binary circuit on the old print $D$ constructs these logical label bits in size $`O(m\log(m+1))`$.

* The array $S(0)$ consists of the forward entry-zero bits. Pad it into $`\lceil m/B\rceil`$ blocks of $B$ bits. Make two request records per selected output, substituting address zero for an unused slot. Each request keeps the high block address, the low offset, a type tag and an original serial number.
* Sort block and request records by block address with the data block first at each address. Scan, retaining the last block, and use the low bits to select the answer for each request. Coincident requests see exactly the same data. Sort requests back by their serial numbers, putting data after them. Read the corresponding forward truth entries, accounting for arity. These are precisely the selected coordinates of $S(S(0))$.
* There are $`K=O(m/\log(m+1))`$ records of $`O(\log(m+1))`$ bits each. By Holmgren and Rothblum, CCC 2024, [Lemma 8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol300-ccc2024/LIPIcs.CCC.2024.11/LIPIcs.CCC.2024.11.pdf#page=6), each uniform sorting network uses $`O(K\log(K+1))`$ comparators. Each comparison and exchange costs $`O(\log(m+1))`$ gates. Scanning and within-block selection take $O(KB)$ gates in total. All copies can be buffered within the same size bound.

The logical word has $m$ label bits followed by two flags $a,b$. Use proposals

```math
                    F_0=(av,1,a),\qquad G_0=(0^m,b,0).
```

Their only edges are $`0\to(0^m,1,0)\to(v,1,1)`$, even if $v$ is zero. These are logical circuit outputs. Directly printing the computed bits of $v$ would violate the projection rule.

Instead in Section 1 of the cited compiler use this circuit for each logical evaluation. Use the nonzero test $N$ of the original logical word to mask each parameter as $`N\land D_i`$ before broadcasting it. Mask each evaluation's output by $N$ as well. At zero use the prescribed source flags and the known **constant** successor $`(0^m,1,0)`$ for enabled successor recovery. Thus every raw trace bit at the zero hub is independent of the print and each parameter gate sees a zero enable there. The robust zero test still uses just the clock, the input OR and the masked trace induction. The trace has size $`s=O(m\log(m+1))`$ after balancing copies. Its depth is at most $s$, and the prefix clock and all terminal copies cost $O(s)$. The remaining compiler steps use only these trace conditions, source validity, a constant number of parameter gates per print bit and a circuit of fixed topology. Its delayed parameter trees, reverse validation, three-use count and initial zero translation therefore apply unchanged. Unused print bits can retain their forward parameter roots.

With that compiler, $`M=O(m\log(m+1))`$. Each of the $L$ old print bits can occur positively once forward, zero times backward. The physical cap is three jointly, hence at most $3M$ genuine reads and at most $2M$ in either list. The full reserved target print costs $`4M\lceil\log_2(M+1)\rceil+12M`$ bits plus framing. All target names are constant. There is a unique nonzero endpoint with the required prefix, so the error is at most $m-h$. Its fractional guarantee approaches one. No fixed error fraction below one is achieved by this estimate.

The [finite controls](boundary.py) run with `python3 -B boundary.py`. They check 107,752 small block lookups, including repeated requests and partial final blocks, and 258 logical label truncations on both colours. They use direct sorting for the functional comparison and test the logical proposals before compilation. The asymptotic sorter and the physical compiler are separate cited inputs.
