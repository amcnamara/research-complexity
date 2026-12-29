# Exact balance on both lists

A print of width $m$ has $4m$ named arguments, counting both slots of every record of $S$ and $P$. We require **exactly four references to each coordinate**, in total. Use sorted names and binary essential tables, with the [mutual-edge rules](../../../../../../CONTROL.md). On an edge $`X\to Y`$ write the two lists as equations for $Y$ from $X$ and for $X$ from $Y$ respectively.

## A zero supply that absorbs one arbitrary use

Build a core whose records each have two distinct inputs, some replaced by holes for zeros. No core coordinate is used more than four times. For $H$ holes there are exactly $H$ missing uses of core coordinates. Each use of zero needs its **own** hole even when the requested values agree. For each hole add three fresh coordinates $`u\lt v\lt w`$ after the core. Use $w$ in the hole. Match one missing use $d$ to this triple and take

```math
\begin{aligned}
 S_u=S_v&=u\land w,& S_w&=v\land w,\\[0pt]
 P_u=P_v&=u\land\neg v,& P_w&=v\land d .
\end{aligned}
```

Here and below a coordinate on a right-hand side denotes its input bit. Every argument is essential in its truth table. In the successor the counts at $`u,v,w`$ are $`2,1,3`$. In the predecessor they are $`2,3,0`$. The hole adds the fourth use of $w$ and $`P_w`$ adds the required use of $d$. Since $d$ lies in the core it is different from $v$ and its changing identity never changes the sorted AND record's table.

At a mutual pair $`Y_u=Y_v`$, so $`X_u=X_v=0`$. Hence $`Y_u=Y_v=Y_w=0`$ and $`X_w=0`$. Conversely these values always work, independently of $`Y_d`$. The extended mutual edges are exactly the core edges with zeros in the added positions. Both maps take all-zero triple inputs to zero even when $d$ is nonzero. In particular zero source validity persists. With a fixed hole pattern and fixed vector of counts the same assignment of deficits works across all settings. This last condition matters when comparing **printed bits**.

To fill any remaining $`a\ge2`$ coordinates, give both records at $i$ the XOR of $i$ and the next coordinate of an $a$-cycle. Each coordinate has four uses. Substitution in the mutuality equations gives $`X_i=X_i\oplus X_{i+2}`$, so all these bits vanish at both ends.

## One set of tables

Take $`s=2^k`$ with $`k\ge2`$. All auxiliaries, zero supplies and alignment space below cost $`O(s)`$ with absolute constants. For the main count use

```math
    \ell=\lceil\log_2m\rceil,\qquad
    k=\ell-\lceil(\log_2\ell)/4\rceil .
```

Leave $`m-O(s)`$ consecutive **ordinary** indices, and enough reserve for every auxiliary position plus at least two final padding coordinates. Aligned banks can be placed after the ordinary area. Use spare zero outputs to fill any alignment gaps in the core. The constants can be fixed in advance since there are a bounded number of banks, boundedly many signals per addressed cell and at most four holes per core position. Use only core positions in variable names. The holes, positions and all sorted truth tables are fixed once per width.

Use $`q,t,b,f`$ for the colour at zero-based index zero, tag, path bit and flag. Let $Z$ mean a fresh hole and $`\hat t`$ a separate tag supply. Use the following special equations, retaining the [earlier path rule](../bit-bounded-old-names/controls.md#source-flags-and-distribution) at `c30f4e5ade2d1ffea50403ae3de8a8334c8beb5e`.

```math
\begin{aligned}
 S_q&=\hat t\land\neg q,& P_q&=\hat t\land b,\\[0pt]
 S_t&=t\oplus Z,& P_t&=t\land f,\\[0pt]
 S_b&=\neg\hat t\lor q,& P_b&=Z\oplus Z,\\[0pt]
 S_f&=v\oplus w,& P_f&=f\oplus Z .
\end{aligned}
```

Use a tag copy and a core zero for the default flag's $`v,w`$. Both list records at a copy set it to the XOR of its parent and a hole. Use a single root copy, then branch by twos. Since the tag agrees at the ends of a mutual pair, every copy at both ends has that tag value. Each internal copy supplies at most two children, two reads per child. Use leaves for terminal requests and dedicated outputs for variable names. A core zero is an XOR of two holes in **each** map. The colour also supplies a pulse record $`\hat t\land\neg q`$ in both lists. It is one on red and zero on blue along tag-one edges because its input comes from the opposite end. It vanishes at tag zero. Make pulse copies in the same way using even depth to get this same signal. A complete binary tree of even depth with $`O(s)`$ leaves suffices. If desired a further disabled witness bit uses $`\hat t\land Z`$ and copies itself through XOR with zero.

The special use counts before filling deficits are four at $t$ (two special and two at the first copy), four at $q$ (two special and two pulse), one at $b$ and two at $f$. The pulse itself supplies at most two children. All constant supplies used for rewiring are separate from internal tree nodes. Each has at most four users. Use fresh supplies whenever needed, all present at the start. All remaining uses are absorbed by the triples.

The ordinary table in either map is $`D(a,b)=a\land\neg b`$ on the two sorted names $`a\lt b`$. At position $i$ the default names are $`i-1,i+1`$, substituting low and high core zeros just beyond the segment. Each ordinary coordinate has at most two positive and two negative uses. For a test selecting a set of indices, replace **both** records of every unselected immediate neighbour by $D$ of low and high core zeros. This removes all outside reads of selected indices. The unselected data vanish by induction starting with zero positive inputs. Use fresh low and high zeros and tag copies for companions. The default clause at a selected index, before specifying its test, is also $D$ on low and high zeros. Only $`O(s)`$ positions ever need special supplies simultaneously. The spare references are filled afresh outside a comparison, and identically within each set of equal-load comparisons.

On a mutual pair the tag and flag agree at the two ends. The two-bit transitions on $`(q,b)`$ are exactly

```math
          00\to01\quad(t=0),\qquad
          00\to10,\quad10\to01\quad(t=1,\ f=1).
```

This follows by substituting the equations for $`S_b,P_b`$ into the two colour equations and using $`P_t`$. All other positions vanish at tag zero. The source edge goes from zero to the unit vector at $b$ and $`P(0)=0`$. In the tests below all middle red data agree at the two incidences. We specify all mutual pairs, so all unlisted vertices are isolated.

## Two exchanges control the existence of a path

Choose four different ordinary indices. At each choose a map and a column independently. Group them into two ordered pairs. In each pair choose a low digit $`d\lt k`$, common within that pair. Install an aligned comparison bank of $s$ cells carrying $t$ at odd low parity and zero at even parity on both words. These values come from dedicated copies or core zeros. Use the following exchange for each pair.

The first index is the observed index. For its chosen positive column take a low address of even parity with digit $d$ zero, and a later zero companion. For its negative column take a low address of odd parity with digit $d$ zero, and an earlier tag companion. There are at least two low digits, so either base parity is possible. The alternate address differs just at $d$. Put one address at the observed index with digit $e$ and the other at the second index with digit $`1-e`$.

- The chosen observed record outputs $`t\land e`$ in either column. Its other map uses its own index positively and a high zero negatively. Both words have that same value there.
- The second index is masked. A positive choice uses a high tag companion and a negative choice a low zero companion. The result is zero for both settings, even at tag zero. Its other record stays zero.

Take the XOR of the two observed indices at $`S_f`$. Both permissions now compare the same data. Exactly when the two chosen digits differ, there is a detached blue–red–blue path, uniquely determined. Otherwise only the source edge exists. This holds for either map at each of the four indices.

Each observed index has a self read and one flag read. A bank position receives at most one use from each exchange. Companions are dedicated. The two addresses of a pair simply trade places, so the complete vector of core loads is unchanged. The assignment of deficits is identical and each step changes precisely **two** old name digits. No old single-position comparison could have this property under exact balance, since changing a name alone decreases one count and increases another.

## Moving actual endpoints

Install two further aligned banks, in increasing order. The first carries the pulse at odd parity, the second at even parity, with core zeros elsewhere. For a group of four ordinary indices use one adjacent pair of addresses in each bank. Give the first two indices the odd address in each bank in both maps and the other two the even one. Each cell already receives **four** references, two in each map. Take the default flag. At blue all these inputs vanish and the middle red data are zero. At red the first two indices see $`(1,0)`$ and the others $`(0,1)`$. Every setting still has exactly the source edge and one detached path.

Pair the first two indices bijectively to the other two. Independently in either map exchange the positive names inside any of these pairs. This moves one blue endpoint bit per exchange, leaving the complementary record at zero. The same holds using negative names instead. All counts stay fixed, including the absorbing records. Changing both slots in the same row need not double the effect. Different groups can use disjoint bank pairs. This gives $`\Theta(s)`$ simultaneous independent choices. With $s$ a sufficiently small fixed fraction of $m$ up to rounding down to a power of two this is linear.

## Paired permutations and many paths

Use a final bank of $s$ witness coordinates $j$. Give each $`S_j=\hat t\land j`$ and $`P_j=j\oplus Z`$. Disable in other tests by replacing the successor self input with a core zero, preserving the sorted table. When enabled, tag one admits a free common string $x$ on these cells before the flag. At tag zero all vanish.

Take $2s$ ordinary indices, one common map and column and any pairing. In the selected record at $i$ read bank cell $`a_i`$ with the chosen column. Use a high zero companion for the positive column and a low tag for the negative. The opposite record copies its own coordinate by $D$ with high zero. At tag one both ends have $`x_{a_i}`$ in the positive case and its complement in the negative case.

At $s$ successor gates compute the XORs for the paired data and at $`s-1`$ further gates their OR by a binary tree. Each gate's predecessor copies itself by XOR with a hole. Feed the root and a core zero to the flag. Disable the tree elsewhere with two distinct core zero names at every successor gate. Each selected index costs one self use and one XOR use. Each tree coordinate costs one self use and one parent or flag use. Each witness cell has two self uses and exactly **two** data uses when its addresses are given by one permutation on the first members of pairs and another on the second. Hence the deficit assignment is fixed across **all** choices of the two permutations for fixed pairing, column and direction.

The tag-zero data and tree are zero. At tag one each $x$ making some pair unequal gives a single detached path. Its middle word is common to both edges and separate strings give disjoint paths. The equations force these data and every other position. Equal permutations therefore leave only the source edge. For unequal permutations some pair reads different addresses, so one can set these two witness bits differently and obtain at least one path.

## Checks

[Balance.lean](Balance.lean) checks the absorbing triple, arbitrary cyclic padding, the active and masked values, flag and endpoint changes. All five results report no axioms. The allocation, sorted wiring and passage to whole graphs are by hand.

[balanced.py](balanced.py) prints and reparses old maps with $`1{,}686`$ coordinates, $`6{,}744`$ references and $`87{,}672`$ bits including all name and truth fields. Every coordinate has exactly four uses. All tests have one fixed truth vector. The script checks both source returns, evaluates the remaining mutuality equations after the forced zeros and enumerates the remaining free tag, colour and witness values. It checks $384$ two-exchange prints, $16$ individual endpoint changes, all $256$ simultaneous settings in the positive column and $192$ paired permutations. It checks the two- and four-digit differences and invariance of the remaining wiring in the permutation tests.
