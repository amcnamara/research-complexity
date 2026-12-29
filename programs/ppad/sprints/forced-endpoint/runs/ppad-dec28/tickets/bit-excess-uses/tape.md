# Seventeen third uses give exponential source paths

Use the [forced-bit model](../../../../../../CONTROL.md) at `0f325eaa7ad7e8675514cfd78627ced9a66aa3bd`. Count a read each time an input coordinate is named in one output row, summed over both maps. Every row below has at most two names. Write $e$ for the number of coordinates used three times, with all others used at most twice.

**Candidate for `local`.** For every $`n\ge1`$ put $`N=n+1`$. An explicit family with the following parameters has a valid all-zero source. Its path length $L$ counts mutual edges.

```math
M=45N+10,\qquad e=17,\qquad L=15N2^N+6.
```

Both maps set the first bit to zero. A red vertex has neither incidence, since it is the image of neither map. Every endpoint on any other component is therefore blue. The family is promised even on malformed internal states, with a constant answer. This tests the source-path obstruction in [bit-occurrence](../bit-occurrence/two.md) at `35be748c1f539418f2a954ecfce889e1b1f267cc`. No decision hardness follows.

## Binary rows

First work before an XOR translation. There are fifteen banks numbered zero through fourteen. Each has these $`3N`$ coordinates.

* The data $`x_0,\ldots,x_n`$ form a circular tape. One position acts as a delimiter. The bits $`d_0,\ldots,d_n`$ mark it.
* A bit $c$ indicates a carry at position zero. A one at $`r_j`$, $`1\le j\le n`$, indicates a return at position $j$.

Banks zero through six also have one launch bit $z$ each. Banks eleven and twelve each have one helper bit $h$. The only other coordinate is the first bit, for colour. Unmentioned coordinates of any bank are zero in a word supported on a different bank.

For each link from bank $i$ to the next bank cyclically, $F$ writes the next bank from $i$, and $G$ writes $i$ from the next. All links act **simultaneously** on every word. No output is used as an input in the same map. Within a link, copy all common coordinates except as specified. A toggle $`a\gets a\oplus b`$ uses the identical two-input rule in reverse.

| Sending bank $i$ | Forward exception | Backward exception |
|---|---|---|
| 0 | Copy | Write the launch bit in bank zero as the OR of the launch bits in banks zero and one |
| 1 | Toggle $`r_1`$ by $z$ | Same |
| 2 | Copy | Copy |
| 3 | Toggle $`d_1`$ by $z$ | Same |
| 4 | Copy | Copy |
| 5 | Toggle $`x_1`$ by $z$ | Same |
| 6 | Drop $z$ | Restore $`z=r_1\land d_1`$ |
| 7 | Toggle $`r_1`$ by $c$ | Same |
| 8 | Copy | Copy |
| 9 | Toggle $`x_0`$ by $c$ | Same |
| 10 | Append $`h=x_0\land r_1`$ | Drop $h$ |
| 11 | Toggle $c$ by $h$ | Same |
| 12 | Drop $h$ | Restore $`h=x_0\land r_1`$ |
| 13 | Toggle $`r_1`$ by $c$ | Same |
| 14 | Rotate as below and write $z=0$ in bank zero | Undo rotation, ignore $z$ |

The rotation moves both $x,d$ one place left modulo $N$ and moves $r$ one place left on indices $`1,\ldots,n`$, so $`r_1`$ moves to $`r_n`$. It copies $c$. The first bit is handled separately. This defines the two maps on the entire cube, including words with multiple nonzero banks.

Let $U$ have just the launch bit in bank zero set. The OR rule and the reverse of link fourteen give $`G(U)=U`$. Its forward image has just the launch bit in bank one, and maps back. Conjugate both maps by XOR with $U$, modifying only table entries. The distinguished source becomes zero. Colour, incidences and the names read by each row are unchanged.

## Dynamics on the specified path

A scan is fifteen successive forward steps starting in bank zero. All other banks remain empty during each step except for the moving bank, since every row preserves zero before translation. The exceptional OR in $G$ acts as a copy when recovering bank zero from bank one. Its other input in bank zero is then zero. On a destination supported in bank zero with $z=0$ the OR outputs zero as required by link fourteen.

All toggles are reversible. The helper $h$ is restored exactly since its two defining inputs are unchanged on link eleven. Consequently the only possible failure along these scans is the drop of $z$ on link six. On the first scan the three launch toggles set $`r_1=d_1=x_1=1`$ and the drop is valid. On later scans $z=0$, so recovery fails precisely when the return and delimiter are both at position one.

Here is the action from bank seven through bank fourteen. Write $`x=x_0`$ and $`r=r_1`$ at entry. The intermediate return value is $`t=r\oplus c`$. The three outputs before rotation are

```math
x'=x\oplus c,\qquad c'=c\oplus(x'\land t),\qquad r'=t\oplus c'.
```

When both flags are zero nothing changes. When exactly one is set, $`c'=x`$ and $`r'=1-x`$. Thus a carry flips the current digit. On an old one it continues to the next digit, and on an old zero it starts a return at the just processed position. A return waiting at position one examines the position on its left. On a zero it moves there. On a one it becomes a carry at the next position. A return just sent to index $n$ takes exactly $n$ scans until its next update, counting the scan that processes it. This includes $n=1$.

**Launch.** The first scan acts on a zero with a return at one, giving a return at the most significant digit after rotation and a marked delimiter with value one at position zero. All $n$ digits are zero. After $n$ return updates, the last at the delimiter, there is a carry at the least significant digit. This takes $`1+n^2`$ scans from $U$. Throughout these updates the return occupies only digit positions.

**Increments.** At a carry on the least significant digit, read positions zero through $`n-1`$ as little-endian digits, with the delimiter last. If there are $`k\lt n`$ trailing ones, the next $`k+1`$ scans clear them and set the following zero. The return then crosses those $k$ cleared digits and encounters the delimiter. These $`k+1`$ return updates consume $`n(k+1)`$ further scans, returning to the initial orientation with the value increased by one. No return occupies the delimiter. Summing over the increments before the all-ones value, the number of scans used by the increments is

```math
N\sum_{j=0}^{n-1}(2^{n-j}-1)=N(2^{n+1}-2-n).
```

Indeed, $`2^{n-j}-1`$ of these inputs have at least $j$ trailing ones.

**Overflow.** The carry clears all $n$ digits, then the delimiter's data bit, leaving its mark unchanged. It sets the bottom digit and starts a return there. In $n$ further scans the return sees zero on the delimiter and moves onto it. After another $`n-1`$ idle scans they are together at position one. This takes $`n+2+n+(n-1)=3n+1`$ complete scans from the all-ones value. The following scan succeeds for six steps and then fails on link six. Its inverse would restore one instead of zero.

The complete scan count is $`1+n^2+N(2^{n+1}-2-n)+3n+1=N2^N`$. The final bank-six word has an incoming edge and no outgoing edge. Since a source has no predecessor and every mutual successor has a unique predecessor, no successful prefix can repeat a vertex. This proves the exact length without making any assertion about other orbit lengths.

## Physical cost

Count inputs in the table above across both directions. Each coordinate below has three uses. Bank indices refer to input words.

| Coordinate | Banks | Number |
|---|---|---:|
| $z$ | 1 through 5 | 5 |
| $`r_1,d_1`$ | 7 | 2 |
| $c$ | 7, 8, 9, 10, 13, 14 | 6 |
| $`x_0,r_1`$ | 10, 13 | 4 |

Every other tape, marker or helper coordinate has two uses. In particular $z$ in bank six has no forward transport, and $h$ at either end of link eleven is read twice on that link and nowhere else. The source OR reads the launch bit of bank zero once beyond its forward copy. The colour coordinate has no reads.

There are $`2M+15`$ names. The two maps have three constant rows, eighteen binary rows and $`2M-21`$ unary rows. They require $`4M+33`$ truth bits and $`(2M+15)\lceil\log_2 M\rceil`$ wiring bits using zero-based names. Allow two arity bits per row and $`O(\log M)`$ framing. The description length is $`\Theta(M\log M)`$, so the path is superpolynomial in the entire printed size. The rows can be generated directly from the bank indices without traversing the path.

[Table audit](tape.py) generates both translated maps and checks names, counts and every step through the failed proposal for $`1\le n\le6`$. The measured lengths are $`126,366,966,2406,5766,13446`$.

[Enciso and Just, Part I, Theorem 1 and section 1](https://arxiv.org/pdf/0711.2799v2#page=3) already use a circular tape and a small control to obtain long periodic orbits in one Boolean network. The result here needs a reciprocal source path, joint incidence counts for both printed maps and a genuine stop. The time separation into banks and the source rule supply these properties. This derivation assumes no external theorem and has no independent review or priority verdict.
