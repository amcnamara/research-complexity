# A polynomial payment valid on every genuine row

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** Fix the [full signed grid](../../../../MODEL.md#the-registered-test). Use **every** required row $X$, including zero and all cancellations. On the column side take the union $`Y_*`$ of all forbidden layouts in [the path test](paths.md#quantifiers). Include every signed name of each such array. At each sufficiently large size choose **one polynomial list** of the output signs allowed in the [earlier collision](https://github.com/amcnamara/research-complexity/blob/3b39d10be21ed8f3940d6f9fa442eee835282831/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-features/collision.md#operations-covered), before any labels, slots, activations, names or layout choices. Allow maximum height $`h_*\le(\log_2 r)/32`$.

Then $`H-a`$ on $`X\times Y_*`$ has an exact polynomial payment at one common $`a\gt0`$, with **every left factor a signed linear combination of these signs**. Here $H$ always uses the original two fields on every pair. The list, gates, coefficients and lift have polynomial descriptions and polynomial generation cost. Explicit expansion of the signs as elementary products can take $`k^{O(h_*)}`$ terms, polynomial at fixed height and quasipolynomial here. No adaptive cut replies are used.

In particular, one cannot force any of these forbidden words in the signed test even by adding arbitrary genuine rows from outside the layouts. The prescribed readings below are valid on the entire required set. The restriction is now solely on which columns they pay. The argument uses the digit observations permitted by the collision. The [earlier star-only payment](paths.md) has a smaller observation class and a smaller row set.

## A common set of sampled bits

Use $`k=3r`$, $`q=2r-1`$, $`L=r(r-1)`$ and the constants $`A,R,D,U,\ell,w`$ in [the layout definition](paths.md#quantifiers). Put $`b=\log_2 A`$. Work in parallel with every candidate pin $p$ and each offset $`\delta\in\{0,\ell\}`$. Use $Z$ for the decoded input array, with **no promise assumption** during construction. Each choice will make its own readings. For coverage of $`Y_*`$ it suffices that the true choices work.

For each pair with fields $`a^+,a^-`$ sample length $l$ starting at bit $i$ from the low end in each field. Subtract these two chunks modulo $`2^l`$. This gives

```math
 \left(\left\lfloor\frac{Z_e}{2^i}\right\rfloor+\eta\right)\bmod 2^l,
 \qquad \eta\in\{0,1\}.                                        \qquad (9)
```

Indeed the difference of the discarded low parts lies strictly between $`-2^i`$ and $`2^i`$. This is the only borrow uncertainty. Form the following **header**, meaning a fixed set of input bits for this pin and offset.

1. Read chunks of length $b$ at $`\delta,\delta+(R+1)b,\delta+(R+2)b`$ on all pairs. On pairs to $p$ the last chunk difference in $`\{L,L+1\}`$ selects the variables. The remaining labels other than $p$ are fillers. Among variable pairs the middle chunk in $`\{L,L+1\}`$ identifies the internal pairs of the triple $I$. The first chunk at least $`4L(q-3)`$ marks a fixed edge.
2. For every label other than $p$ and every slot $`1\le l\le R`$, take **three bits per field** on its pair to $p$ starting at $`\delta+lb+v`$, with $`v=\lfloor\log_2(2L)\rfloor-1`$. A variable belongs to that slot if the difference modulo eight is in $`\{2,3,4\}`$.

Here is the verification on every targeted column. Removing the low $`\delta`$ bits by floor recovers the unperturbed array $Y$ of [equation (10)](https://github.com/amcnamara/research-complexity/blob/4ad81628060c2548aa1f9b824088dc55ad30d8ed/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-features/twins.md#switches-of-constant-weighted-degree). All base digits are below $`A/2`$. Pin-filler top digits are greater than $`L+1`$. Pin-variable top digits are $L$. On variable pairs the triple digit is either zero or $L$. The [low-digit formula](paths.md#what-a-star-can-see) leaves a gap greater than one below the fixed-edge threshold on every nonedge. Thus the possible extra unit in (9) is harmless. At the pin the variable entry is $`LU+2Ld_i`$, where $`d_i`$ is weighted degree. The slot digit is $`2L`$ on its four endpoints, zero elsewhere, irrespective of the activation. Dividing that digit by $`2^v`$ and taking its integer part gives two or three on an endpoint, zero otherwise. Higher digits vanish modulo eight since $`v+3\le b`$. Lower digits cannot change that integer part before the possible unit in (9).

This sample sees **all four endpoints of every switch** even when it is inactive. Its bit count is $`O(k^2\log r+kR)=o(r^8)`$ since $`R=O(r^7/\log r)`$. Sampling whole pin fields instead could lose the required constant in the digit-pair budget.

## Which headers are used

Impose the following consistency tests using only the header. They specify a convenient domain on which a coloring proof works. Failed headers make no rejection.

* Require exactly $q$ variables, $r$ fillers and a triple of isolated variables as indicated by its three pairs. Pair the variables of positive fixed degree by the fixed edges between equal degrees. Require these edges to form a perfect matching on that set. These are the vertical twin edges. Any other variables are isolated. Require each nonempty slot to consist of four vertices comprising two twin pairs, disjoint across slots.
* Contract each twin pair to one vertex. Every fixed connection between distinct pairs must consist of a two-edge matching, giving one fixed link. Each occupied slot gives one optional link between its two pairs. Require a simple potential graph on these contracted vertices, including the optional links. Use the smaller label in each pair as representative.
* Call vertices of potential degree at least three terminals. Require all others to have degree two. Trace the potential paths between terminals through degree-two interiors. Require distinct endpoints, no leftover edges and no shared interiors. Group the paths by their unordered pair of terminals. The simple graph of these groups must be one cycle with at least three terminals. Require at most $`2h_*`$ optional links in each group, counting all its paths.

These tests use only finite comparisons and traversals of at most polynomially many links. They can be unrolled for all choices, with indices ordered by label and invalid cases assigned a fixed default. On the twin layouts vertical recognition follows from the distinct fixed degrees of all horizontal neighbors, as proved in [the path test](paths.md#what-a-star-can-see). The potential paths in one group are the one long path and the $h$ short paths. They have $`h+h`$ optional links together. Header tests pass even though the two copies may be named in different orders at every vertex.

## The local data after the header

For a usable header reconstruct an integral template $`\widehat Y`$. Use exactly the masks of (10), the indicated pin, fillers, variables, isolated triple and weight two on each fixed edge. At each occupied slot with index $l$ inspect **only the six pairs inside its four vertices**. Read the exact base digit at offset $`\delta+lb`$ of the signed difference by floor and reduction. If the pairs having digit $`2L(q-1)`$ form a perfect matching on the four labels, choose it. Otherwise choose the two vertical pairs. Add $`A^l`$ on each chosen pair. The vertical choice makes the link inactive. Either other matching makes it active, with a possible crossing.

For every targeted column this recovers its actual choice. The switch digit on a variable pair is $`2L(q-1)`$ on the matching and at most $`4L`$ otherwise. On arbitrary words this rule always produces a well-defined template. Put

```math
                W=\sum_e W_e,\qquad W_e=|Z_e-2^\delta\widehat Y_e|.
```

**Each $`W_e`$ needs at most one switch decision.** Changing the chosen matching of a slot preserves all four weighted degrees and total weight. Its effect on the bundle sum is confined to the six internal pairs by [the entry formulas](../cc-reflect-features/twins.md#locality-of-the-varying-entries). These sets are disjoint. Thus one can use the header alone to generate the template with all switches vertical, and adjust only the relevant term using that slot's six pairs. This works on every usable header, including malformed input arrays. The integer sizes are $`O(w+\log k)`$ bits by summing polynomially many masks and weights of this bit size.

## The guarded count

A color for a contracted vertex is the color of its representative. Its twin gets the opposite color. For a fixed or active link let $`a,b\in\{0,1\}`$ specify which physical endpoints of a matched edge are the nonrepresentatives. The required XOR of the representative colors is $`1\oplus a\oplus b`$, identical on both matched edges. Inactive links impose no constraint. Thus a complete path imposes the XOR of its link requirements. A broken path allows either endpoint relation, because each remaining piece contains at most one endpoint.

For each group $i$ let $`b_i`$ be one if at least one complete path demands XOR one, zero otherwise. Put $`e_i=1`$ if two complete paths disagree in this group, zero otherwise. Fix $k$ slots for groups, padding with zeros. Set

```math
 C=\sum_i b_i,\qquad E=[\text{unusable header}]+\sum_i e_i,
 \qquad \Lambda=L2^\delta .
```

For unusable headers take all $`b_i,e_i,W_e`$ zero. For $`0\le j\le k`$ form the signed readings

```math
             Q_{p,\delta,j}=\Lambda\big((C-2j)^2-1+E\big)+W .    \qquad (10)
```

**Soundness on the whole grid.** If (10) is negative, integrality forces $`C=2j`$, $`E=0`$ and $`W\lt\Lambda`$. Around the cycle prescribe the $`b_i`$ as successive color changes, including zero for a group with no complete path. The even sum gives consistent terminal colors. Every complete path agrees with its group, and broken paths can be colored independently. This colors all positive-weight pairs of the template oppositely, including the vertical edges.

Select the pin, one color class and one vertex of the isolated triple, with no fillers. The triple is outside the colored part. Unused isolated variables can be omitted. Every positive mask in (10) of the **twin construction** has one or two hits. The subtracted empty nonfiller mask has no hit. The homogeneous loss of this cut on $`\widehat Y`$ is therefore $`-L`$. The coefficient of a single edge in the homogeneous loss is $`2/L-t/(r-1)+[t=2]`$ with $t$ selected endpoints. It has magnitude at most one. Consequently

```math
                   f_Z(S)\le-\Lambda+W\lt0 .
```

A negative entry is already forbidden. Otherwise a strict negative loss is forbidden, including the fact that zero cannot give it. Hence **all** readings are nonnegative even on the full set surviving the registered tests. In particular they accept all genuine mixtures, all free-gap names, arbitrary cancellations, zero, the restored filler tie and the two odd components that invalidated the unguarded count.

**Coverage.** At the true pin and offset of each targeted column the template is the original unshifted array. It has an actual coloring by the even-ring argument. Thus all complete paths in a group agree. Each group has at least one complete path in this construction. The representative color changes around the cycle sum to an even number, regardless of twists introduced by relabeling. Also $`W=0`$ or $`W=\|T\|_1\lt2^\ell`$. Taking $`j=C/2`$ makes (10) at most $`-1`$. The proof works for every column admitting a usable reconstruction with $`E=0`$, even count and $`W\lt\Lambda`$. The converse for this particular family of readings follows directly from (10). No promises are imposed on fractional inputs.

## Charging the signs and the physical list separately

Use a Boolean network to produce only the header failure bits, the individual $`b_i,e_i`$, the pair products $`b_i b_{i'}`$ within each choice, and the bits of each $`W_e`$. Include raw bits as taps. The final (10) is affine in these taps since $`C^2=\sum_{ii'}b_i b_{i'}`$. **No row gate computes the global parity or takes the sign of (10).** For all pins and offsets together there are $`s=2k(k+1)`$ forms and polynomially many taps $t$ and binary gates $g$.

Here are the required details of this network.

1. Compute the header and the link and group tables solely from the fixed sample. Each group names at most $`2h_*`$ slot quadruples. Their addresses are functions of the header alone. Pad to this length. Retrieve all six pairs per named quadruple by multiplexing the raw fields, for example by OR of the address-masked bits. Do this before the local computation. For a discrepancy term also supply its own raw pair. Evaluate each group and each discrepancy separately. A pair-product gate may use two groups. No other step aggregates local answers. Arithmetic and bounded traversals have polynomial bit cost. Explicitly looping over slots, labels, wires and addresses and unrolling those bounded steps generates the network in polynomial time in $`k,w`$. It is permissible to duplicate all circuits for separate outputs.
2. Take as common output signs the recodings $`1-2u`$ of the raw bits, tap bits and the four input-pair indicators at each gate, plus a constant. Their **number and evaluation cost** are polynomial. To check membership in the earlier sign family, consider a single such bit. Gates computing the header use the sample only. Inside a multiplexer, on fixing the header, an intermediate OR sees at most the selected field bit. An unmasked raw port of a mask gate can also expose its own fixed bit. Afterwards the local gates, including pair indicators, use the sample with at most two groups of retrieved data or one discrepancy term. Thus after the header the relevant addresses belong to a list of $`O(h_*+1)`$ physical pairs determined by that header, with at most two further fixed raw ports. This holds on the entire binary domain.
3. Expand by possible address lists for this bit, **without enumerating header values**. For one fixed list, test the header giving that list and the indicated bit value using only the sample and the listed and fixed fields. This is one Boolean function on a fixed set of $`O(k^2\log r+kR+(h_*+1)w)=o(r^8)`$ digits. Its sign is an allowed elementary product, since even the number of all digit pairs is below $`r^{16}`$. Sum the disjoint indicators and recode. There are $`k^{O(h_*+1)}`$ lists, well within $`\exp(\lceil r^{1/4}\rceil)`$ terms per sign. The decomposition is exact, with no final threshold. The polynomial list, or even all these elementary signs, fits below $`\exp(\lfloor r^{1/8}\rfloor)`$ for large $r$. Explicitly printing the expansion costs quasipolynomial work, with polynomial descriptions per term. The network itself uses direct selection at polynomial cost.

Apply [the paid cover](covers.md#turning-a-cover-into-one-payment) simultaneously to all forms. Write $B$ for the maximum absolute tap coefficient or one, whichever is larger, and $`P=\max(1,t)2^g`$. There are at most

```math
           2N+4g+2t+s+1\quad\text{products for}\quad H-1/(BP)
```

on $`X\times Y_*`$. An extra constant product covers smaller positive decreases. The direct lift uses $`2N+4g+s`$ physical inequalities. The form coefficients have $`O(w+\log k)`$ bits. Gate demands, products and the shift require $`O(g+w+\log(2t))`$ bits. Choosing a violated form in a column by evaluating all forms is polynomial work. This is one generated list valid against all layouts including cross pairs. The statement for larger shifts is limited to the necessity in [the cover argument](covers.md#the-necessary-cover-at-every-shift).

## Consequence and checks

When the allowed heights include three, the collision may be applied to these very output signs to obtain matching joint laws on every short sublist and matching mixed moments of the signed readings. By [the signed affine test](squares.md#what-must-fail-simultaneously) no forbidden word in $`Y_*`$ passes even with signed combinations of **all of $X$** and no norm limit. This closes the suggested use of the paired layouts after real combination of the observations. Other columns may evade every form. This gives no full-grid price.

[Routes.lean](Routes.lean) checks the representative twist rule, composition through present and absent links and cyclic closure. At trust zero `twist` uses no axioms and the remaining four use only `propext` and `Quot.sound`. [Covers.lean](Covers.lean) checks the strict integer implication in (10). [guard.py](guard.py) reconstructs the template at the true pin and offset from compact examples, compares the parity result to two-coloring, and checks the signed loss bound. It runs all 576 configurations, permuting labels and slots, with legal random cancellations. It accepts 28 and 148 odd cases, rejects 36 and 364 even cases, and also checks six single-switch twists, two restored ties and rejection of two disconnected headers as unusable. It batches the reconstruction, asserts the indicated structural conditions on these test inputs and omits the full unused slot range. The derivation of the bit sample, mathematical promises, physical circuit accounting and general proof are by hand. No independent verdict is claimed.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-extension
python3 -B "$d/guard.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Routes.lean")
```
