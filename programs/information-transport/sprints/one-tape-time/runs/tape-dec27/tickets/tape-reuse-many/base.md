# Two aligned orders in the full circuit catalogue

**REUSE · base case.** I get the [08:15 alignment claim](../../reports/2026-12-27-081544-paired.md) at `7a90f360e315e162395dee9d4dfa0d8aa5231bf7`, including the prefix and seed tails, under the packing condition below. The proof uses a product of two projections to handle correlated seeds within a record. This is a derivation for the extension, with prior exposure to the alignment and authorship of the order argument. There has been no independent review of this derivation.

## Model and shared packing

All logarithms are binary. Let $`N=2^n`$, $`S\ge n^2`$ integral and

```math
\begin{aligned}
L&=\lfloor\log S\rfloor,\quad H=\lceil\log L\rceil,\quad
u=L-6H,\quad w=2^{3H},\\[0pt]
D&=w\lfloor S(L-10H)/w\rfloor,\quad
m=2^{\lfloor\log D\rfloor},\quad b=D-m .
\end{aligned}
```

Take sufficiently large $`n`$, any $`r\ge2`$ with $`b+rm\le N`$, and the full threshold catalogue $`Y`$. Addresses increase in binary with bit zero least significant. Gates are binary AND or OR and unary NOT with free inputs, fan-out and output choice. Either free or charged constants work. The prefix is $`P=X0^{N-b-rm}`$ with uniform $`b`$-bit $`X`$. The remaining $`r`$ aligned slots are prescribed permutations of one independent uniform $`m`$-bit $`U`$. The map from slot and offset to the coordinate of $`U`$ is fixed before either draw. Assume it costs $`o(SH/L)`$ gates, including calculation of slot number. No promise about this format is made to the decider.

Use one fixed finite control, separate pausable read-only one-way input with permanent endmarker, one initially blank two-way work tape over a fixed finite alphabet and one final bit. Each transition reads the two symbols, can write the old work cell and moves each head by at most one. No clock, position query or reset. Grant arbitrary free preparation of state, head and tape from $`n,S,P`$. At arrival on the suffix **before testing its first bit**, one such configuration must serve every suffix. The deterministic answer must be exact on all of them. Charge only unit work-head moves from that arrival through halt, including after the last advance. Drain after an early answer in a fixed state with no work moves, preserving that answer. These conventions include an empty prefix.

The [UPDATE packing](../tape-update-edits/packed.md) at `d2639566200a659073e5c1d7261819fc8c8fbe0e` gives $`m=\Theta(SL)`$, $`0\le b\lt m`$ and eventually $`w\mid m,b`$. Use **two** banks of indicators, on the original low address for $`X`$ and on the single routed address for $`U`$. In each bank branch on the low $`\log w`$ bits to get $`w`$ indicators. Split them into groups of at most $`u`$ and form every subset OR within each group by adjoining one member at a time. Each arbitrary group of $`w`$ data bits needs at most $`\lceil w/u\rceil-1`$ more OR gates. Mask and combine the $`D/w`$ outputs by high group indicators. For $`X`$ round up its group count to a power of two, check the common leading zeros and omit surplus groups or the entire bank when empty. For $`U`$ use internal routed high bits and enable the bank on the last $`r`$ slots. Testing this final interval and subtracting its start on high bits cost $`O(n)`$. One constant zero can be synthesized. There is just one lookup of $`U`$ no matter how many slots occur.

```math
D/u+2\lceil w/u\rceil 2^u+O(n+w+D/w)+o(SH/L)\le S .
```

Indeed $`S-D/u\ge4SH/u`$, $`w=\Theta(L^3)`$, $`2^u\le S/L^6`$ and $`n\le\sqrt S`$. This proves membership for all draws at the actual threshold.

In the opposite direction delete unreachable gates and discover the output cone depth first, in fixed predecessor order. For $`j`$ reached gates, $`j-1`$ predecessor slots discover new gates among at most $`2j`$ slots. The others need at most $`j+1`$ references to numbered gates, inputs or two constants. Types, discovery flags, sizes and a possible direct output add $`O(S)`$ bits. Hence $`\log|Y|\le SL+O(S)\le D+12SH`$ eventually. Distinct $`X`$ give disjoint whole words, so for $`Y_P=\{z\in\{0,1\}^{rm}:Pz\in Y\}`$,

```math
\Pr_X[|Y_P|\gt 2^{m+16SH}]\le 2^{-4SH}. \qquad (1)
```

Call every remaining prefix good. Goodness precedes the machine and bounds **all** YES continuations. Even two unequal copies may easily have small circuits, for example the all-zero and all-one slots with $`X=0^b`$.

## Two slots

Set $`r=2`$. Use identity then the [five-port order](../tape-reuse-order/order.md) at `7537ff71260e96a50c3e106df94b4b73373e31ee`. Write $`k=\lfloor\sqrt{m/5}\rfloor`$, $`p=k^2`$. Send port $`j`$ of point $`(a,z)`$, at offset $`5(ka+z)+j`$, to port $`j`$ of the corresponding point in this list, with arithmetic modulo $`k`$.

```math
(a,z),\quad (a+2z,z),\quad(a+2z+1,z),\quad
(a,z+2a),\quad(a,z+2a+1).
```

Leave the tail after $`5p`$ fixed. Addressing the second slot uses the inverse shear. Division with remainder by five and then by $`k`$, subtraction and modular correction, and recombination all use $`O(L^2)`$ gates. A division by a fixed positive integer takes $`O(L)`$ stages of doubling a remainder, adjoining a bit and conditional subtraction. Each stage costs $`O(L)`$ gates. Multiplication by a constant uses shifted additions. This fits the packing.

**Claim.** For every good prefix and every valid preparation, except for a fraction at most $`2^{-p/400}`$ of seeds, the run makes $`\Omega_M(m^2)`$ moves. Constants and the starting length can depend on the fixed machine. In particular $`S=\lfloor N/(2n)\rfloor`$ meets $`D+m\le N`$ eventually and gives quadratic motion in $`N`$.

Give each of the $`2m`$ positions a label of capacity $`h=\lfloor p/2\rfloor`$. Let $`R`$ count changes inside bundles and $`F`$ count matched seed indices with different labels. The first two slots alone give $`R+F\gt p/20`$. Indeed color points by the first slot's port zero. The four forward shears and their inverses form the degree-eight graph of [Hoory, Linial and Wigderson, Construction 8.1 and Theorem 8.2, p. 503](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65). Applying the stated second eigenvalue bound to each color indicator after subtracting its mean gives at least $`(8-5\sqrt{2})|C|(1-|C|/p)`$ outgoing edges for color $`C`$. Each has size at most $`p/2`$. Sum over colors and halve for reverses to get more than $`p/5`$ forward edges changing color. Travel within the first bundle to the designated port, across its matching pair, back to zero in the second bundle, then across the matching identity pair. Each internal adjacency or split pair is charged by at most four such routes, proving the inequality.

Use the [global record](../tape-reuse/motion.md) at `597c14ed1efc2016ca3a85d33b982768adb7ea3b`. For tile width $`\ell=\lfloor\alpha p\rfloor`$ and at most $`\ell c`$ moves with $`c=\lfloor\beta p\rfloor`$, some shift gives at most $`c`$ crossings. Each move crosses in exactly one shift. Mark every $`h`$-th advance on each departure tile, counting across visits. Label by tile and previous marks there. With $`s=\lfloor2m/h\rfloor\le120`$ and $`a=c+s`$, record shift, then each crossing or mark once with type, post-state, consumed count and exposed symbol. On marks include the updated old tile and any internal landing offset. Write $`q`$ for state count after draining and $`g\ge2`$ for an alphabet bound. Weakly increasing counts and five event types give at most

```math
B=\ell(a+1)\binom{2m+a}{a}(15q)^a(\ell g^\ell)^s
```

records. As $`m\le20p`$, the limsup of $`\log B/p`$ is at most $`120\alpha\log g+\beta\log(15qe(1+40/\beta))`$. Choose fixed positive $`\alpha,\beta`$ small enough for $`\log B\le p/1000`$ and $`a\le p/40`$ eventually. Visits end with the event step. The record fixes their consumed intervals through the final visit to halt. Thus $`R\le a`$ and $`F\gt p/40`$.

Use one donor from this record per label, independently. Each visit consuming $`[i,j)`$ can see at most those bits and the common exit symbol at $`j`$, including empty visits. Each tile starts common, only its active donor writes it, and a mark fixes the contents for the next donor. Controls, cursors and head positions match between visits. Hence concatenation accepts the mixed suffix, with no bound required on its duration.

For a nonempty seed class $`A`$ in this record, split **labels** into two sides separating $`t\ge F/2`$ matched indices, by averaging fair colors. Let $`I,J`$ be the sets of distinct seed coordinates on the two sides. Then $`|I|+|J|=m+t`$. The first projection has at least $`|A|2^{|I|-m}`$ patterns, by the number of possible missing bits. The second has at least $`|A|2^{|J|-m}`$. All pattern pairs yield distinct accepted words. Consequently

```math
|A|^2 2^{t-m}\le |Y_P|,\qquad
\Pr_U[\text{moves}\le\ell c]\le B2^{-p/160+8SH}\le 2^{-p/400}
```

eventually since $`SH=o(p)`$. This avoids any independence assumption inside the class. The count agrees with the ordered-pair multiplicity in the alignment.

**Checks and boundary.** Replayed `python3 -B ../../reports/paired-cuts.py` from this directory at the alignment revision. It checked 512 lengths, 10 packing cases, 6,564 cuts and 98,412 nonempty classes. The [order review](../tape-check-order/review.md) at `6966ce399a53c9731153b4da869d6fde832e0ff5` applies to the earlier language only. The present result is by hand. It uses the common configuration before the first copy. After that copy even the entire tape can depend on the seed. Applying this argument afresh to the next pair would lose that premise.
