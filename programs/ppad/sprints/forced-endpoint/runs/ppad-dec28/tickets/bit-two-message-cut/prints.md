# Carrying a private order in the successor names

Here is the reduction from [the game with a replier-selected order](order.md). It needs only the locality-two records of [the original wiring construction](https://github.com/amcnamara/research-complexity/blob/2ae9842a531e56af553fc5d07ea7a5e00553e07f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-private-wiring/wiring.md), together with a bank of shifted control bits. The **first speaker owns $P$** and holds $X$. The replier owns $S$ and holds $`I,Y`$. Neither print uses any input data from its opposite holder.

## Model and shared clock

For both directions of the lower bound use the [explicit model](https://github.com/amcnamara/research-complexity/blob/4499abe35113483844e37647a9618fc7164e4b99/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-efficient-cut/decision.md). Each row has two arity bits, two one-based $`\lceil\log_2(m+1)\rceil`$-bit input names and a four-bit table, with unused fields zero. Thus $`N=2m(6+2\lceil\log_2(m+1)\rceil)`$. An edge $`v\to w`$ needs $`S(v)=w`$ and $`P(w)=v`$. A loop contributes one incidence in each direction. Require $`P(0)=0`$, $`S(0)\ne0`$, $`P(S(0))=0`$ and exactly one other vertex with just one incidence. Output its first bit. All other answers are free.

Let $`L=2p+1`$. The clock at time $k$ is $`t_i=[i\le k]`$ for $`1\le i\le L`$. The successor writes one, then $`t_1`$ and then $`t_{i-1}\land t_{i-2}`$ at positions $`i\ge3`$. The predecessor shifts in the other direction, appending zero. Composing forces a mutual tail to end in zero and have a one before every one after the first position. All and only successive clock times $`k,k+1`$ with $`0\le k\lt L`$ are possible.

Reserve a public control $`r_H`$ for every subset $H$ of times one through $L$, recording $`[k\in H]`$ in the state at time $k$. The empty set always gives zero. For singleton $`\{i\}`$ the successor uses $`\neg t_1`$ at $`i=1`$ and $`t_{i-1}\land\neg t_i`$ otherwise. The predecessor uses $`t_{i+1}\land\neg t_{i+2}`$ with missing entries zero. For larger $H$ split off its least singleton. In $S$ take the OR of the controls for the two parts shifted down by one, and in $P$ shift up by one, discarding out-of-range times. For the singleton $`\{1\}`$ shifted down, use $`\neg t_1`$ instead. Every control reads at most two inputs, and the dependencies between controls strictly decrease in subset size. Induction at the ends of any mutual edge forces all controls simultaneously. They are zero on the source and on its predecessor proposal. Padding rows in both maps are zero.

## Rotations chosen by one party

We need the predecessor to read time-dependent masks in an order it does not know. For $`H\subseteq[p]`$ and $`e\in\{0,1\}`$, let

```math
 A_{H,e}=\{2j+e:1\le j\le p,\ \sigma(j)\in H\}.
```

Install $L$ new coordinates $`v_{H,e,l}`$ for each $`H,e`$, indexed by shifts $`0\le l\lt L`$. The intended value at time $`k\ge2`$ is

```math
 v_{H,e,l}(k)=[\,\langle k+l\rangle\in A_{H,e}\,],
 \qquad \langle j\rangle=1+((j-1)\bmod L).
```

At times zero and one all these extra coordinates vanish. The two row rules for each shifted coordinate are

```math
 \begin{aligned}
 S:\quad & r_G,\qquad G=\{k:1\le k\lt L,\ \langle k+1+l\rangle\in A_{H,e}\},\\[0pt]
 P:\quad & t_3\land v_{H,e,(l-1)\bmod L}.
 \end{aligned}
```

The successor writes the exact next pattern from the public clock controls using one private name. The predecessor rotates back, zeroing the result on a head of time one or two. Thus the successor first forces the whole bank at the head of **each** mutual edge, and then the predecessor fixes the tail. No assumption of reachability is involved. In particular $`P(0)=0`$ on these bits. The order affects no predecessor rows. Waiting until time two keeps even the tables fixed because the first successor proposal has no order-dependent bits.

## Payload and all components

Use the two literal positions $`h=0,1`$ of every bit of a letter. Write $`\lambda(w)_{r,h}=[w_r=h]`$. Give each of the $`2n`$ literal positions two bits $`z,w`$ with the following coordinatewise rules. Primes refer to the head.

```math
   S:\quad (z',w')=(d\land w,\ a\land\neg z),\qquad
   P:\quad (z,w)=(b\land w',\ f\land\neg z').
```

The masks read one named coordinate each. All unlisted values vanish.

```math
 \begin{aligned}
 a(2j-1)&=\lambda(Y_j),& d(2j)&=\neg\lambda(Y_j),\\[0pt]
 b(2j)&=\neg\lambda(X_{\sigma(j)}),&
 f(2j+1)&=\lambda(X_{\sigma(j)}).
 \end{aligned}
```

For $`a,d`$ the successor uses the appropriate public $`r_H`$. For each literal the predecessor uses $`v_{H,0,0}`$ for $b$, with $H$ the indices where the literal fails in $X$, and $`v_{H,1,0}`$ for $f$ with the complementary $H$. These are private names computable from $X$ alone. Both use their intended times since $b$ first matters at time two and $f$ at time three.

Substitution forces $`z=(a\land b)\land\neg z`$ and $`z'=(d\land f)\land\neg z'`$. A conflict rules out the pair. Otherwise $`z=z'=0`$ and $`w=f,\ w'=a`$ are forced. Name the canonical state at time $`2j+1`$ with zero payload $`C_j`$. There is always the initial edge from the source to $`C_0`$, and the source has predecessor proposal zero. For each $j$ the edge out of $`C_{j-1}`$ and the edge into $`C_j`$ both exist exactly on the same condition $`Y_j=X_{\sigma(j)}`$. When present they meet at the canonical time $`2j`$ with payload $`(0,\lambda(Y_j))`$. These are all edges. A missing comparison gives **neither** half-edge. With $`E_0=1`$ and $`E_{p+1}=0`$, the only other endpoints are $`C_j`$ where $`E_j\ne E_{j+1}`$. Give the first physical bit to the public control for times $`2j+1`$ with $j$ odd. On the prefix promise the unique endpoint is $`C_t`$ with colour $`t\bmod 2`$.

## Width and charged work

The width before zero padding is

```math
 m_0=4n+L+2^L+2L2^p.
```

For example take $`p=\lfloor(\log_2 m)/3\rfloor`$ and $`n=\lfloor(m-L-2^L-2L2^p)/4\rfloor`$. Then $`np=(1/12-o(1))m\log_2 m`$ and the [tradeoff](order.md) forces $`a+b\ge(1/48-o(1))N`$. Alternatively take $`p=\lfloor(\log_2 m)/2-\log_2\log_2 m\rfloor`$ for a coefficient $`1/32`$. These choices are for sufficiently large $m$.

Every step of printing and decoding is polynomial with binary gates. In either direction an individual name can be generated by comparing the desired pattern against all public patterns or decoded by matching its value to the public name list. For the secret order the successor holder computes its permutation by sorting the membership indicators stably with indices attached. To recover the permutation from the actual print read the rotation-zero successor rows for singleton sets and decode their masks. At time $`2j`$ exactly the singleton $`\{\sigma(j)\}`$ has its corresponding even mask high. The predecessor holder can recover every bit of $X$ from the names of the $f$ masks, and the successor holder similarly recovers $Y$ from $a$. A masked letter test needs no global classifier.

For an upper bound directly on these prints, let the reply include the order as a list of $p$ indices for an extra $`O(p\log p)`$ bits, or recover a suitable subset description in $p$ bits. For the latter, find the unique descent in the permutation and mark the indices up to that descent. If there is no descent, use the empty subset. In either case sorting gives the printed order. This yields the $`np-a+2p`$ reply of [the game](order.md) on the encoded family. All $E_j$ are known to the first speaker at the end, so any change from one to zero gives a valid colour even on other agreement inputs of the family. Direct name matching, sorting, message preparation, comparison, choice of change and decoding together take at most $`O(N^4)`$ physical gates even with separate scans per output bit. The lower bound gives these local operations for free.
