# A parity restriction with independently testable feedback bits

Use the full [locality-two forced-colour promise](../../../../../../CONTROL.md), the ordered [print and sparse operation](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/law.md#model), and arbitrary completions. Write $`m=2^w`$ and $`N=2w+1+2m(2w+6)`$. After the fixed header, all $m$ successor records and then all $m$ predecessor records have two arity bits, two ordered $w$-bit names and four truth bits with zero padding. A mutual edge $`x\to y`$ requires $`S(x)=y`$ and $`P(y)=x`$. We use only graphs with the source path of length one or two and no other edges. The forced bit is the last vertex's colour, its coordinate zero. Mixed instances impose no constraints.

## Aligned pairs of blocks

For sufficiently large $w$ take

```math
r=w-\lceil\log_2 w\rceil-1,\qquad q=2^r,\qquad p=m-2q,\qquad f=2pr=(1/2-o(1))N .
```

Reserve $`[0,q)`$ for colour, a tag and unused positions, and $`[q,2q)`$ for data. The remaining $p$ coordinates are flags. Pair up their consecutive aligned blocks of size $q$ in adjacent pairs. There are an even number of blocks. On **both** lists of flag records call the low $r$ digits of the second names the feedback inputs $F$. Fix their high prefixes to the block paired with the output flag's block. There are $f$ individual feedback bits. Names in the paired block are nonzero, distinct from the output coordinate and distinct from all reserved names.

## Restricting to a permutation

Use a permutation $`\sigma`$ sending each flag block bijectively to its partner, with the two directions chosen independently. In successor record $j$ use feedback name $`\sigma(j)`$ and in predecessor record $`\sigma(j)`$ use feedback name $j$. The first names are independent addresses in the data block, called $`a_j`$ and $`b_j`$ for this matched pair. Write $c,t,z,u$ for colour, tag, data and flags. Set all spare coordinates to zero. Let $d$ be the parity table on the low $r$ digits in the data block. Take

```math
\begin{aligned}
 S(c,t,z,u)&=(t,\neg t,d,(z_{a_j}\land\neg u_{\sigma(j)})_j),\\[0pt]
 P(c,t,z,u)&=(0,c,c\,d,v),\qquad v_{\sigma(j)}=z_{b_j}\land u_j .
\end{aligned}
```

The source goes to $`A=(0,1,d,0)`$ and $`P(0)=P(A)=0`$. Mutual tails have $`c=0`$, $`z=t\,d`$ and $`u_{\sigma(j)}=d_{b_j}\land t\,d_{a_j}\land\neg u_{\sigma(j)}`$. Thus the only possible further tail is $A$, with red successor. It exists just when all the products at $`t=1`$ vanish. The bit on this full subcube is

```math
\bigwedge_j(\neg d_{a_j}\lor\neg d_{b_j}). \qquad (1)
```

This is the earlier [two-name restriction](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/wiring.md#a-subcube-with-two-independent-names-per-flag) with the feedback wires matched across the lists. By [physical block elimination](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/wiring.md#restrict-any-separator-and-eliminate-physical-gates), (1) requires at least $`3f-4p-1`$ AND or OR gates even with free signs. There are $`2p`$ disjoint parity blocks of length $r$, combined by an AND/OR tree on signed block outputs. We import that hand proof. Each permutation leaves all $f$ low first-name digits free and fixes every other input. A uniform random choice within the indicated bijections makes **each individual** fixed feedback digit unbiased, including in the inverse direction. Independence of the digits is unnecessary.

## Testing every assignment of the second slots

We also have the following different restriction.

> For every assignment of all $f$ feedback bits and each one of those bits, there are two promised prints with opposite colours differing only at that bit. The first has the given feedback assignment. The second has just the designated bit flipped.

Crucially the starting assignment need not give a permutation. The first slots and other bits may depend on the assignment and on the chosen digit, but must agree between the two prints.

Pick a spare coordinate $b$ with $`S_b=P_b=0`$. Use lower case $x$ for the successor input and $y$ for the predecessor input. Unless otherwise specified, set every nonflag record to nullary zero and every flag record with prescribed second name $h$ to the AND in order $`(b,h)`$. Both arguments are essential in the printed table. At a mutual edge the dummy bits at both ends are zero, so these records vanish. Use NAND in that same order for a flag successor meant to be one on potential tails.

**Vary a successor digit at flag $j$.** Its second name is $i$ or $`i'`$ in the paired block. Set $`S_0=x_i`$, set $`S_i`$ to the indicated NAND, and take $`S_j=\neg x_b\land x_a`$ in order $`(b,a)`$ with $`a=i,i'`$. Arrange $`P_i`$ to test $`y_j`$ at the relevant heads while respecting its prescribed second name $h$.

| Condition | Rule for $`P_i`$ in argument order |
|---|---|
| $`h=j`$ | $`\neg y_b\land y_h`$ |
| $`h\ne j`$ | $`y_j\land\neg y_h`$ |

Here $h$ belongs to the block of $j$, so $`h\ne i`$. The first head is $`e_i`$, on which the predecessor vanishes. The only further possible tail is $`e_i`$. Its proposed head is $`e_0+e_i+[a=i]e_j`$. Exactly when $`a=i`$ the edge exists and changes the last colour to one.

**Vary a predecessor digit at flag $j$.** Again its second name is $i$ or $`i'`$. Set $`P_j=\neg y_b\land y_a`$ in order $`(b,a)`$. Take $`S_0=x_j`$ and use NAND for $`S_j`$. For $`S_i`$ with second name $h$ use $`\neg x_b\land x_h`$ if $`h=j`$, and $`x_j\land\neg x_h`$ otherwise. The first head is $`e_j`$. The only possible further tail $`e_j`$ has proposed head $`e_0+e_j+e_i`$. It gives an edge precisely for $`a=i`$. All predecessor records vanish at zero and at the first head.

In both tests only the second name in the tested record changes, with distinct ordered arguments throughout. The source and path assertions follow by considering the possible tails after setting the dummy bit to zero. These pairs need not lie in the common error set. They provide the [simultaneous escape test](count.md) for fixed feedback positions.

## A second supply of pairs

Independently, every position of $F$ belongs to an opposite-colour single-bit pair **inside** the [parent common error set](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/law.md#common-errors-on-sensitive-pairs) $E$. For a low digit numbered $`0\le k\lt r`$, the only excluded noncolour index in that construction is $`2^k`$, whereas all flags have index at least $`2q`$. These latter pairs need not fix other digits to their permutation values. We use them solely to constrain the physical neighbourhood of a once-used input when requiring a stable root. The simultaneous and common-error tests serve different purposes.
