# Recovering the two signed reductions from earlier constructions

[Board conventions](data.md#conventions) · [Coordinate and inlet change](placement.md) · [Terminal test](arrows.py)

**Conditional deduction.** A short composition of the detached arrows of [Ikenmeyer and Pak, Claim 8.2.1](https://arxiv.org/pdf/2204.13149v1#page=49) and the full-triangle correspondence of [Kontogiannis, Panageas, Pollatos and Yan, v3, Lemma 4.3 and (21)](https://arxiv.org/pdf/2609.23879v3#page=23) recovers the charge, literal half, actual face count and supplied positive face of the signed reductions. It uses a larger box constant and no port cap. The first source counts all other ends. The second supplies their individual locations and types. The allocation of ends to halves and the [fixed exterior](placement.md#match-the-inlet-with-one-added-row) are essential steps.

Take a circuit on $n$ bits reporting inactivity or one of two signs. Let $`M=2^n`$ and let $`A,B`$ count positive and negative words. Set $`V=16M`$. The following graph on $V$ names replaces each accepted word's arrow by three, as in the [seam bias rule](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#from-a-circuit-to-two-occupied-boxes).

* Start with $`0\to1`$, placing sink $1$ on the left.
* Insert $`2\to3`$ with source on the right and sink on the left.
* For word $i$ and $`h=0,1,2`$, put $`a=8(i+1)+2h`$. Insert $`a\to a+1`$ just when $i$ is active. Put the sink on the right for a positive word, on the left for a negative word. Put the source in the other half.

All pairs are disjoint and the largest name is $`8M+5\lt16M`$. Give a missing predecessor or successor the vertex itself. Unused names are mutual loops. Both pointers on an arrow name its start and end respectively. In particular zero satisfies the strict source test.

Apply the [padding, rotation and colour exchange](placement.md#specify-a-half-before-applying-the-colouring) with this choice of half and with $`L=2V`$. Use $`S=36L`$, $`W=72L`$, $`t=2`$, $`R=0`$. The correspondence requires the normalized graph only. The choices of half can be mixed, and the input graph need **not** have a common answer bit. After the change of coordinates sinks contribute $`+1`$, sources other than zero contribute $`-1`$, and no other full triangles occur. Every terminal is in one of the two bottom boxes adjoining the seam. Thus

```math
d=3(A-B)-1,\qquad 1-d=2-3(A-B),\qquad F=6(A+B)+3 .
```

Both charges are nonzero for every integer gap. Agreement and coverage hold, and strict positivity is exactly $`A\gt B`$. In particular the zero gap gives a negative right charge. Sink $1$ gets new index $`V+1`$ with positive incoming difference. Substitution in (21) gives the upper triangle of cell $`(W-13,9V+13)`$ with counterclockwise word $012$. Its address, sign and labels are independent of the signed table. Supply this face whenever one is requested.

With $f$ gates for the input circuit, use $`n+4`$ bits for names before padding. Recover $i$ by shifting three places and subtracting one, then test the range, the two copy bits and the last bit. Constantly many copies of the circuit and linear arithmetic suffice for both proposals and the placement choice. The [colouring cost](placement.md#printed-cost-and-verification) therefore gives $`O((f+n+1)\log(f+n+2))`$ printed bits, including the face. No word list is needed. A known polynomial bound on $`A+B`$ can be covered by polynomial padding for any fixed growing face cap as in the [few-face map](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/counts.md).

For majority, activate every word and use its acceptance bit for the sign. This gives $`F=6M+3`$ even though the answer varies. For a Boolean gap permit inactivity and take $`A-B`$ equal to the characteristic bit. This gives $`d\in\{-1,2\}`$ while $F$ may be large. For small unsigned counts use the given activity and sign. These are three different restrictions on the same composition. None requires a search for a triangle. Nor does this recover the shorter seam circuit, a bound of two ports, or literal southwest labels.

[arrows.py](arrows.py) builds the padded pointers on every signed table of widths zero through three and checks the source, every reciprocal incidence, the terminal coordinates, both charges and the fixed supply. It uses the [offset routine](placement.py) and treats (21) as given. This is 6,654 tables and 231,294 predicted terminal triangles. It does not check the interior colouring or the asymptotic gate bound.

```sh
python3 -B programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-attribution/arrows.py
```
