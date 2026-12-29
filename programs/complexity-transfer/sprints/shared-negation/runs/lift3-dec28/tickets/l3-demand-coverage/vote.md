# Actual rank admissions and a false final vote

For the [same specification](terminal.md) one can see a wrong decision with **all** the original coordinate tests, every true lower admission used in the attack, and an arbitrarily large bank. The projection here is prescribed. The [general estimate](terminal.md#statement) instead allows arbitrary projections and bounds the size of the other tests. Neither construction refutes [the pin](pin.md).

## Paired choices

Use $`K=15P`$ top units and independent bottom coordinates

```math
 a_1,\ldots,a_e,\quad u_1,\ldots,u_e,\quad f,\quad
 P-g-e\ \text{spares},\qquad e=g-1 .
```

There is room in the $`P+2g`$ bottom coordinates. Put $`y_0=\sum_i a_i`$. The mark has bottom $`y_0+f`$. Enable all top units and spares and $g$ zero bottoms. Offer three ordinary columns per index with bottoms $`a_i,a_i+u_i,a_i+u_i+f`$. For each word $`\beta`$ of length $e$ enable $`a_i`$ and $`a_i+d_i`$ where $`d_i=u_i+\beta_i f`$. Supply one disabled column with the mark bottom. All nonunits including the mark get independent fair tops. Fill the other slots, at least $`14P`$, by independent full columns. The [uniform-top argument](https://github.com/amcnamara/research-complexity/blob/a8ffa1bbb580418fbeb43a7f3fe51564279e797b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-prefix-coverage/extreme.md#a-saturated-member) applies unchanged. With $`z=\lceil3\sqrt M\rceil`$, the sum of the failure bounds is at most

```math
 2^{M/4-K}+2^{m-K-14P+M/4}+4\cdot2^{2M+1-z^2}=o(1).
```

Here short sums use the random tops, short functionals specify their values on the units and fillers, and rank uses the projected rectangle after deleting the selected unit rows. Thus a fixed legal lift exists.

The high rank is $`M-1`$ at weight $`M+e`$. The mark is absent since $f$ is outside the span of the $`d_i`$ and the common directions. Replacing a spare by the column with mark bottom preserves rank and gives a positive. For the negative, any word $x$ of length $e$ selects a true size $M$ submask by choosing just option $`a_i+x_i d_i`$ at each pair. Its rank is $`r=M-g`$. All these masks have nullity $g$.

## True histories, even under worst routing collisions

Scan the top units, spares, triples consecutively by index and zero bottoms in that order. Disabled fillers can follow. Take the first $r$ rows of $C$ to read, in order, the top, spares and $`a_i`$ coordinates, killing $`u_i,f`$. On each true lower path the newly independent columns form a triangular array with unit diagonal in the first current rank rows. Every list is onto there, regardless of its auxiliary columns. The final zero bottoms are actual dependences modulo the top units. The [lower induction](pin.md#why-the-pinned-vote-still-works) therefore gives at the sum name $`Ct`$, in every list and map, the true pair with auxiliary zero and real part

```math
                   Y_x=(t_{\rm top},y_0+\textstyle\sum_i x_i d_i).
```

It remains true under arbitrary relabeling collisions in the bitwise routes of the pin. Each of these masks passes all the count and rank admissions on its path. On the high negative positivity retains all those flags at the **same** final slot $`(M,r)`$. So there is an actual wrong vote if the equality checker combines their coordinate signs. The exact top and the unchanged lower coordinates agree with the mark throughout.

First set every $`\beta_i=1`$. The last variable coordinates of the records are $`(x,\sum_i x_i)`$, and those of the mark are $`(0,1)`$. Every linear label of length below $e$ collapses a nonzero difference $`\delta`$ on that record space. If its weight is odd, take $`x=0`$. Otherwise take one unit in its support. Then $x$ and $`x+\delta`$ have disjoint supports and some odd weight between them. The two records in the same cell give every requested sign, presence and zero auxiliary. This applies independently of the label design, including affine offsets. It defeats the pinned final test that accepts at **any** common label. A strict majority of such maps in one list of a strict majority of trials suffices, even if all other votes reject. Any further check of the **joint** parity of these variable coordinates would reject the genuine merged records.

## Insist on the mark label too

Allow each reader to use any affine label of length $q$ chosen after seeing the matrix, including the mark. Choose $`\beta`$ uniformly after fixing the bank. On the variable coordinates the records are precisely the hyperplane with normal $`(\beta,1)`$. For a given coordinate test to fail on the records at the actual mark label, the normal must be in the span of the label rows and this coordinate form restricted to that chart. Otherwise a translate of the mark by a vector in their kernel with normal value one supplies the tested sign. This also proves presence. Other coordinates are constant here. Thus each reader misses a full false match with probability at most

```math
                       (e+1)2^{q+1-e}.
```

Average as in [the rejection count](terminal.md#statement). If $`q\le e-\lceil\log_2(e+1)\rceil-4`$, some one word leaves at most one eighth of the mass without the forced match. With equal map weights in one list per trial and equal trial weights a rejecting root would need at least one quarter. The error survives both majorities and all rank tests. Additional fixed blocks of rank $`k_j`$ cost at most $`2^{q+k_j-e}`$ each in this estimate. Repetitions and sharing within the bank cannot prevent the common word.

The escape is concrete. Record all $e$ bits of $x$ as label on this chart. Then no two of the displayed records can merge, and the genuine record with $`x=0`$ has the wrong last bit. More directly, on just these two sign families the permission for the mark-bottom column distinguishes the signs by itself. Neither observation constructs a general supplier. [pin.py](pin.py) checks 2,036 nonzero differences, 4,165 shorter linear maps at small dimensions and 510 individual parity records. It checks the two levels of strict majority separately. The high-mask construction is a scalable test of actual admissions and label sharing.
