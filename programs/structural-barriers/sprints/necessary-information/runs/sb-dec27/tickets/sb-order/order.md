# A one-bit request can choose between two addresses

REDESIGN · [Obligation](../../../../../../OBLIGATIONS.md) · Candidate hand proof, exact deterministic communication. A reader knows two addresses. The parity of the observer's whole table decides which one counts. With $s$ even and $`2^s`$ addresses, a silent supplier and $s$ reader bits, **two observer bits suffice**. If the reader has to give a fixed hint, **exactly $`1+2^{s/2}`$ observer bits are necessary**. Both numbers include all control. The same gap occurs with a useful supplier.

## Contract and exact optimum

Let $`[h]=\{0,\ldots,h-1\}`$, $`h=2^n`$. Take integers $`t\ge1`$ and $`2\le s\le n`$ with $s$ even. Use the following three inputs.

* Supplier $`x\in([h]^2)^t`$ has a pair of addresses in each row.
* Observer $`y=(u,V)`$ has a row in $`[t]`$ and an arbitrary binary table on $`[h]`$.
* Reader $`z=(u',i_0,i_1)`$ has a row and two addresses. It must output $`V_{i_c}`$, where $`c=\bigoplus_{j\in[h]}V_j`$.

Legality is exactly $`P(x,z)=[x_{u'}=(i_0,i_1)]`$ and $`Q(y,z)=[u=u']`$. Grouping by $z$ gives $`th^2`$ disjoint complete rectangles for $P$. The separate cuts cost zero and one bit, since the observer and reader together know the answer, as do the supplier and observer together. A fixed diagonal pair admits either answer.

The supplier privately sends any fixed $p$-bit function of $x$ to the observer, once. Next the reader gives an arbitrary $e$-bit hint from **all** of $z$. Then allow an arbitrary public binary protocol tree between reader and observer. At each internal node the designated speaker sends one bit using its view. The reader outputs using its own input and transcript. Local work, codebooks and rereading one's own input are free. Require correctness on all legal triples. The reader sends at most $s$ bits including the hint. Charge the maximum total $q$ of all observer bits, including requests. Turns and termination follow the tree. Any private choice of timing, length, control or next speaker visible to the other party must be encoded. Fix defaults off the promise and truncate at either cap before it could be exceeded. No random bits.

For $`p=2td`$ with $`0\le d\le n-s`$ integral and $`0\le e\le s`$ even, the optimum over **all** supplier maps, hints, trees and decoders is

```math
q_*(p,s,e)=1+L,\qquad
L=h\,2^{-d-s+e/2}.
\qquad (1)
```

Thus $`e=s`$ is the fixed-hint optimum. At $`e=0`$ a single request already attains the unrestricted optimum with those directional budgets. Taking $`n=d+s`$ gives the stated gap for every $d$, including positive $d$ for which omitting the supplier would raise the adaptive cost to $`1+2^d`$. For example, $`n=9,d=1,s=8`$ gives $17$ versus $2$ observer bits, or $`2t+25`$ versus $`2t+10`$ total bits on the wires.

**Construction.** The supplier sends the top $d$ bits of both addresses in every row. The reader gives the next $`e/2`$ bits of both. The observer sends $c$, the reader sends the next $`s-e`$ bits of the selected address, and the observer sends the indicated block of $L$ table bits in order. The reader uses the remaining low bits of its selected address. The row needs no transmission. With a fixed hint combine the two observer sends into one. Apart from supply, there are at most four messages including a nonempty prefix, three for the adaptive endpoint and two for the fixed endpoint. Every segment length is public.

## Why arbitrary codes and later turns cannot help

**Tabulation.** Once the hint and supplier message are fixed, let $`r=s-e`$. For each of the $`2^r`$ possible reader bit strings in the remaining tree, simulate the observer on that script and record its bits padded with zeros to $q$. A reader can follow its own path using any extension of its prefix at each observer node. The preceding observer bits, the next speaker and the next observer bit then agree with the actual run by induction. In particular each such table of $`2^r q`$ bits determines the entire answer function on the reader inputs under consideration. This holds even with adaptive stopping and arbitrary interleaving.

**Large set of address pairs.** Choose a largest supplier cell $F$. It contains at least $`h^{2t}2^{-p}`$ words. The product of its row projection sizes bounds $`|F|`$ from above. Some row $u$ therefore has at least $`h^2 2^{-2d}`$ possible pairs. At that row, one hint value retains a set $E$ of distinct pairs with

```math
|E|\ge h^2 2^{-2d-e}=K^2,\qquad K=h\,2^{-d-e/2}=2^r L.
\qquad (2)
```

No independence within $E$ is assumed. This step even permits choosing the hint map according to the supplier message if it were disclosed. For every table, every pair in $E$ is realized by **some** supplier with the same message. The tree therefore has to answer on all of $E$ from that one tabulation.

**Strict count.** Suppose first $`d+e/2\ge1`$, so $`2\le K\le h/2`$. If $`q\le L`$, there are at most $`2^K`$ tabulations. A projection of $E$ onto either address with more than $K$ values is impossible. Indeed, assign the table arbitrarily on $`K+1`$ of these values and set parity to select that projection by adjusting one remaining entry. There is one since $`K+1\lt h`$. These assignments give $`2^{K+1}`$ different answer functions. Hence both projections have size at most $K$. By (2) both must have size $K$ and $E$ must be their full product.

On this product the two possible parities realize all binary functions of the first coordinate and all of the second. Each class has size $`2^K`$ and only the two constants coincide. This gives $`2^{K+1}-2\gt 2^K`$ distinct functions, a contradiction. Overlap between the two sets of addresses does not matter since the functions are realized on separate choices of $V$. Integrality yields (1).

**Saturation with no supply or hint.** If $`d=e=0`$, fix a row. The diagonal pairs $`(j,j)`$ recover the entire table, so all $`2^h`$ observer inputs need distinct tabulations. At $`q\le L`$ there are at most $`2^h`$ of them. Equality requires **every** binary tabulation to occur. Before the first observer bit, the path depends only on the reader script. A terminal there forces zero padding. A first observer bit after fewer than $s$ reader bits forces identical first entries on two script rows sharing that prefix, for every $V$. Either restriction precludes saturation. Thus the reader must spend all $s$ bits first. This is the already excluded fixed case $`e=s`$ with $`q\le h2^{-s}\lt 1+h2^{-s/2}`$. This completes the converse.

## Control and prior overlap

The [opening control](../../../../../../TRANSFER.md#two-controls-before-investing-in-an-extension) at `e3855738b24139821134c4b77542ee2ee8f9bb3c` gives a useful opposite answer. With one selected address per supplier row, $b$ bits per entry and a late bit number, tabulating all reader scripts gives a chain of report length at most $`2^s q`$. A largest supplier cell has a row with at least $`h2^{-p/t}`$ addresses, so the chain has to distinguish all tables on those entries, including all $b$ bit positions. Thus $`q\ge bh2^{-p/t-s}`$. For $`p=td`$ and $`d+s\le n`$, sending disjoint address prefixes of lengths $d$ per row and $s$ for the realized index attains equality with a fixed hint. This converse permits the reader to use the bit number as well. In (1), which of two addresses matters depends on the table itself.

The indexed input lift and tabulation have classical antecedents. Compare Miltersen, Nisan, Safra and Wigderson, [JCSS 57 (1998), 37–49](https://doi.org/10.1006/jcss.1998.1577), [authors' journal manuscript](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/MILTERSEN/JOURNAL/final.pdf), sections 1.3, 2, 3.2 and 4.1 (Lemmas 2 and 13 in that PDF). At zero supply and a fixed row this is a restriction of their two-copy membership problem without the optional prefix, with the selector fixed by table parity. Their elimination lemma uses many copies relative to the opening message and permits error. It does not give (1) for two copies, a charged supplier, exact answers and arbitrary later turns. This is a scoped cost calculation. Priority, independent verification and transfer to other access models are separate questions.
