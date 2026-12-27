# How much is hidden in the restricted ordinary decision?

**Converse for the strong test.** [COMPOSITION's two-copy statement](https://github.com/amcnamara/research-complexity/blob/c113a4e2ff3c3c041c1818948db3b78f72b42f17/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-copies/statement.md#restrict-both-axes) asks for an ordinary separator on small additions to one false word. This is a further way to measure the extra agreement with (7) in [the decision comparison](https://github.com/amcnamara/research-complexity/blob/dae211a12f12ebfd2d815c4a3d620a48410d9960/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/decision.md#which-ordinary-decision-is-needed). It identifies exactly how much of the disjoint-pair assertion survives that restriction. It does not impose this agreement on the majority code itself.

Let $`P_{\rm short}`$ be the disjoint-pair assertion $P$ there with the **data length also bounded** by $`K\lceil\log_2 N\rceil^2`$. Keep the same bound separately for both witness lengths. $`N\ge4`$ pays for both ordinary verifiers and all lengths. The assertion asks for ordinary separator size polynomial in $N$ for each fixed $K$. It allows inputs with no prescription and does not promise unique witnesses.

For $`d=\lceil\log_2 m\rceil`$, a universal polynomial cost for the **strong** ordinary test of COMPOSITION is equivalent to $`P_{\rm short}`$. This remains true if the strong test is required only for presentations of the OR of two bits. A constant-size positive answer for that OR and a constant-size solution of the **weak** axis tests coexist with the full range of strong tests.

## The already published direction

Write $`R=P_{\rm left}(0,v)`$ for a false axis word of maximum weight $`a+j`$, $`1\le j\le d`$, and $`t=d-j`$. On $`B\subseteq\overline R`$ of size at most $t$, the strong test accepts if $`R\cup B\in Y`$ and rejects if $`R\cup B\in Z`$ with $Y,Z$ from (7). As in [the receiving argument](https://github.com/amcnamara/research-complexity/blob/e247c4484de4840683db2b3ccfb22306ef8cd320/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-copies/extraction.md#receiving-the-band-comparison), list the at most $t$ indices of $B$. [The deletion witnesses (1)](https://github.com/amcnamara/research-complexity/blob/73f69b713fddab51e65a8b6b0d1e73a7f3e99d73/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/band.md#from-short-proofs-to-the-band) list $`j+|B|`$ left or $`t+1-|B|`$ right indices. All three lists have bit length at most $`d\lceil\log_2(m+1)\rceil`$. A separator given by $`P_{\rm short}`$ can be evaluated on the list computed from the indicator word by an ordinary prefix table and multiplexing, at polynomial cost. The two exteriors in COMPOSITION require no such call. This direction and the sparse conversion to one positive copy are credited to COMPOSITION.

## Packing the data into additions

Conversely take any pair in $`P_{\rm short}`$, increasing $K$ to a positive integer if necessary. Put

```math
u=\lceil\log_2 N\rceil,\quad J=2^u,\quad g=Ku,\quad
\ell=gJ+1,\quad k=g-1,\quad w=1 .
```

Use [the omission construction](https://github.com/amcnamara/research-complexity/blob/73f69b713fddab51e65a8b6b0d1e73a7f3e99d73/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-proof-deficit/band.md#from-a-band-to-short-proofs) with $`L=0,H=1`$. The only middle layer has weight $g$. Split the core into $g$ blocks of $J$ coordinates and one further coordinate. Encode the data as a word $`z(\xi)`$ with one position present per block, using $u$ bits per position and padding the data with zeros. Require the extra position to be absent. On that layer the two verifiers validate this format and padding, recover the data and use the given two verifiers. Invalid formats get no prescription. All middle words are incomparable unless equal. Both verifiers have at most $`gu`$ witness bits. Ordinary format and decoder gates have polynomial cost, for example by testing each index and ORing its contributions to each data bit.

In (2)–(3) take

```math
D_L=g+1,\quad D_R=g,\quad d=2g+2,\quad m=2^d,\quad
p=gJ+2,\quad q=m-\ell-2-p .
```

Here $p,q$ denote the two private group lengths. We have $`m\ge 3gJ+6`$ since $`u\le g`$ and $`g\ge2`$, so $`q\ge gJ+1`$. These are precisely sufficient for the omission blocks, filler and flags. The left budget is $`a=k+1+p-D_L=p-1`$ and the deficit is exactly logarithmic. All $m$ labels are paid, with $`m\le4(2N)^{2K}`$. The gate counts are polynomial by (4).

Use raw inputs $x,y$ and feed $`x\lor y`$ to **every core coordinate**. The two flags are both zero on the all-zero core and both one on the all-one core. As always the left auxiliary groups are $p$ ones followed by $q$ zeros, and the right bank is the dual. This is a presentation of $`f(x)\lor f(y)`$ with $`f(x)=x`$, including global intersection even for words outside the raw image. It needs no negative raw feature. Both false axes consist of the same word, so choice of axis or maximizer cannot change the test.

At the false word $R$ only the first private group is present. Hence

```math
M=p=a+1,\quad j=1,\quad t=2g+1,\quad
B(\xi)=z(\xi)\cup\{\text{left flag}\},\qquad |B(\xi)|=g+1\le t .
\qquad (18)
```

The word $`R\cup B(\xi)`$ is exactly the left encoding of the middle word $`z(\xi)`$, even though it never occurs on the raw image. Coverage of each prescribed middle word puts this word in $Y$ on the left set and in $Z$ on the right set. Thus an ordinary strong separator, preceded by the ordinary block encoder for $`B(\xi)`$, separates the original pair. Binary gates and all input NOTs for this last ordinary substitution cost $`O(gJu+gu+1)`$ by equality to each address. They were never supplied to the positive proof presentation.

For the weaker test the true axis adds $`\ell+2\gt t`$ positions and the false axis adds none. The constant zero classifier suffices. The raw OR has a positive gate and a constant-price total majority code. Consequently the reversal concerns a fixed requirement on all sparse additions. For this two-bit example the weak test therefore places no demand on the separator. This proves no necessity of $`P_{\rm short}`$ for arbitrary total redesign.

## The weaker axis tests under a change of raw bit

There is also an exact comparison for the **weak** test when the raw bit may vary. Take the [weak tests for a fixed presentation](https://github.com/amcnamara/research-complexity/blob/c113a4e2ff3c3c041c1818948db3b78f72b42f17/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-copies/statement.md#restrict-both-axes). Require acceptance at $`B_x=P_{\rm left}(x,0)\setminus R`$ of size at most $t$ for true $x$, and rejection at every subset of size at most $t$ of $`B_w`$ of size less than $d$ for false $w$. Universal polynomial ordinary size for this task is again equivalent to $`P_{\rm short}`$, even if restricted to a disagreement set of the **given** one-NOT circuit as in [COMPOSITION (6)](https://github.com/amcnamara/research-complexity/blob/e247c4484de4840683db2b3ccfb22306ef8cd320/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-copies/extraction.md#using-the-supplied-one-not-source). The strong tests suffice by the two-axis inclusions there, taking an actual false anchor. Here is necessity.

Retain the two proof circuits, the budgets and the right dual convention from (18). Change the positive left test bank. If the data length is $h$, put $`l=1+h+gu`$ and take $`2l`$ independent raw bits in each block. Write $`x_1`$ for the first bit. Give the one-copy function the following explicit source, with $`x_{-1}`$ denoting the word omitting the first coordinate.

```math
f(x)=[|x|\ge l+1]\lor
 \big([|x|\ge l]\land \neg[|x_{-1}|\ge l]\big).
\qquad (19)
```

Thus $f$ is zero below weight $l$, one above and $`x_1`$ on the layer. This is increasing and has a polynomial positive circuit by using $`x_1`$ directly in the last conjunction. The given one-NOT implementation has disagreement **exactly** on that layer when the NOT output is frozen to each constant.

On the layer, read the first $l$ positions as the side bit, data and padded witness. Every such string occurs because the last $l$ positions can fill to the layer. Check the corresponding original verifier, using the left one if the side bit is one. Define a vector $X(x)$ on the core and both flags.

* On a passing layer word with data $\xi$, output the set $`B(\xi)`$ of (18).
* Otherwise output all of these positions for $`f(x)=1`$ and none for $`f(x)=0`$.

All coordinates have polynomial **positive** circuits. On the layer simulate the ordinary calculation with threshold $l$ on the remaining coordinates for each negative literal, propagating both polarities. Force zero below the layer and one above using the two positive cutoffs. Binary cost for thresholds is $`O(l^3)`$, with at most twice the ordinary binary work for the layer and polynomially many output gates.

Keep the right private group at zero on the left bank. On the other positions use

```math
P_{\rm left}(x,y)=\big(X(x)\lor f(y)\mathbf 1,\,[f(x)\lor (|y|\ge1)]\mathbf 1_p,\ \mathbf 0_q\big).
\qquad (20)
```

Use positive implementations of $f$ here. All coordinates are paid. The source (19) is separate, and the displayed vector has no free complementary raw input.

* If $`f(y)=1`$, the word is the encoding of the all-one core. If only $`f(x)=1`$, it is this same word or the encoding $`R\cup B(\xi)`$ of a prescribed one.
* If both are false, the word is contained in the encoding of the all-zero core or that of a prescribed zero. A short right proof still fits its complement by downward closure of $Z$. The proof circuits did not change, so global intersection is unchanged.

For nonzero false $v$, $`P_{\rm left}(0,v)=R`$. Every $`P_{\rm left}(w,0)`$ for false $w$ has weight at most $`g+1\lt p`$. Such nonzero false $v$ exist on the disagreement layer. Consequently the only maximizing word remains $R$ with or without the disagreement restriction, and $`j=1,t=2g+1`$ as before.

For each left datum with an accepting witness, a true layer word now forces acceptance at $`B(\xi)`$ in the weak tests. For each right datum a false layer word forces rejection there, since $`g+1\le t\lt d`$. The ordinary substitution of (18) again yields the disjoint-pair separator. This proves necessity for the weaker test over presentations with variable raw bits.

**Boundary.** Taking the given presentation and source seriously is essential. If the source can be replaced, use the positive implementation of (19) and its disagreement disappears. If the proof presentation can be replaced, simply expose the positive OR answer as a label with both circuits testing that label, plus charged padding. The restriction does not price an optimal rearrangement or contradict the existence of a low-cost total extension.

[COMPOSITION's later conversion](https://github.com/amcnamara/research-complexity/blob/525d4b8459a7b80275fe5c3ac9bbd2a6d967b359/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-copies/normal.md#three-equivalent-presentations) uses a sparse presentation and adapts the omission argument to separate the feature banks of different blocks. Its comparison permits changing the presentation. The above converse tests a separator on the given feature patterns, which a replacement need not keep.

## Checks

[restricted.py](restricted.py) uses one data bit, one witness bit, blocks of length two and $`m=12,a=3,b=4,d=4`$. It takes all 49 disjoint verifier pairs, including multiple possible witnesses and holes. Across 200,704 label words it checks global intersection, 84 forced answers and 14 unspecified rows at the sparse encodings. The axis construction uses six raw bits per block. The script verifies the source identity, order of the vector $X$, both-block coverage on 200,704 raw pairs and the unique maximizing word and weak constraints over 98 choices of verifier pair and domain. These are finite checks of the change of test banks. The general size statements and reductions are hand arguments.
