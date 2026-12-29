# Restricting literal address fields under a physical read cap

Here is a necessary condition for the projection in [the explicit model](../../../../../../CONTROL.md). It is independent of any tensor lower bound. The elementary capacity argument of [the earlier comparison](../bit-linear-uses/names.md) at `88c2a2a5a876348c1a8fd3105b7e2ec99d3f5c34` can be strengthened from counting all variables to controlling **each surviving field** on one large subcube.

## Model

Fix $m$ and an ordered binary print for two maps with two argument places per row. All positions are fixed, including arities if present. Real names have unique binary codes. An unused argument may be represented by a null entry or a separate arity flag. An ignored argument with a real name counts. Allow variable source and target names. Each target bit is one fixed literal of an old print position or a constant, with unlimited repetition and complementation. This includes all bits of each new name. Allow a different layout for each width. Only source-valid inputs are needed.

A vertex of width $M$ has two lists of proposals. Each target coordinate occurs in at most $c=3$ genuine argument positions in the two lists together on every input. We require the exact answer correspondence with orientation, distinguished zero, and a fixed selection of the original label bits. In particular every nonzero source label of the old graph has exactly one nonzero source above it in the new graph. The proof uses only that last correspondence. A subdivision plus isolates and one loop suffices. Mere preservation of the answer colour, or a surjection allowing many copies of one answer, would be weaker.

## Local restriction lemma

Take any independent Boolean subcube of the old print on which all these guarantees hold. Keep all possibly active target name fields. The support of a field consists of its distinct free variables, including those controlling its own activation. Suppose each field's activation uses at most $a$ additional bits of local header, where $a$ is fixed. For null coding without local headers an inactive position must have a single fixed null code. The lemma also permits a local header followed by this null convention. Set

```math
 B=2^{2a+1}cM .
```

For every integer $`s\ge1`$, one can select at most $`2\lfloor B/2^s\rfloor`$ variables to fix. Under **any** fixing of them, every remaining possibly active field uses fewer than $2s$ free variables. The set to fix is selected before choosing any of the fixed values.

To prove this, consider any subcollection of $j$ fields. In one field let $r$ count variables private to it within the subcollection, including header variables. Freeze the shared variables at independent fair bits. Write $A$ for the set of genuine names that the field can take by varying its private variables. Holding the local header fixed leaves at least $r-a$ private variables in the address. They give distinct strings because each occurs literally.

* Condition on just the shared header variables matching a genuine setting, an event of probability at least $`2^{-a}`$. Fix private header variables accordingly. When at least one private address variable remains, at least half the distinct strings are genuine, without conditioning on anything else.
* With no private address variables left, conditional probability at least one half suffices for the one attainable string to be genuine. A constant non-null bit or a single remaining shared literal witnessing a difference suffices.

This gives $`\mathbb E\,|A|\ge 2^{r-2a-1}`$ in both cases. If inactive positions may contain arbitrary ignored bits, use the local header as the activation decision and count all names when active. Fields never active throughout the subcube are irrelevant.

For fixed shared variables the sets of attainable genuine names have multiplicity at most $c$ at each name. All choices witnessing a common name would be simultaneously possible since their private variables are disjoint. Averaging gives

```math
 \sum_{\mathrm{fields}} 2^{r}\le B .
```

Delete a field with the fewest private variables, recomputing privacy each time. With $i$ fields left this loses $`r_i`$ variables where $`i2^{r_i}\le B`$. Each variable in the union is lost exactly once. For any integer $`s\ge1`$ the union of the original $j$ supports therefore has size

```math
 \sum_{i=1}^j r_i
 \le js+\sum_{u>s}\left\lfloor B/2^u\right\rfloor
 \le js+\left\lfloor B/2^s\right\rfloor.
```

Now greedily select fields contributing at least $2s$ new variables until none is left. If the $j$ selected fields have union size $L$, then $`2js\le L\le js+\lfloor B/2^s\rfloor`$. Hence $`L\le 2\lfloor B/2^s\rfloor`$. Fix precisely this union. This proves the lemma. [Freeze.lean](Freeze.lean) checks the tail and the comparison of selection and deletion orders, assuming the integer loss inequalities and agreement of the union sizes.

## A simultaneous lookup consequence

Let $`n=2^k`$ be the largest power of two with $`2n+2\le m`$. Use the matching family of the earlier comparison. Its data $x$ occupy the physical positions $n$ through $2n-1$ with zero-based indexing. Use the other positions for colour, phase, $n$ bits $z$, and padding. In this logical order suppressing zero padding, use

```math
 S=(0,1,x,0),\qquad P=(0,0,x,(x_{A_i})_{i=0}^{n-1}).
```

Only the $nk$ low address bits of the last block in $P$ vary. Dummy arguments can be fixed below the data block to keep names distinct and ordered. This whole subcube has a valid zero source. Its only edges go from $`(0,0,x,(x_{A_i})_i)`$ to $`(0,1,x,0)`$ for every $x$. It has only blue answers, regardless of collisions.

Take $`M\le Cnk`$ for a fixed $C$. Choose a constant $s$ large enough that $`2B/2^s\le nk/16`$. At least $n/2$ addresses have at most $k/8$ marked variables to fix. Let $`b=\lfloor k/2\rfloor`$, $`p=\lfloor k/4\rfloor`$. In each such address choose $p$ unmarked positions in the last $b$ bits. Fix the first $b$ bits to the mask of these positions, any intervening bit to zero, and all undesignated last bits to zero. The remaining addresses can be fixed to zero. This fixes every marked variable and does not identify any two free positions.

A single table $x$ can read the mask of an address, extract its $p$ selected bits in order and apply **any one common function** $`H:\{0,1\}^p\to\{0,1\}`$ to them. Set $x$ to one at some address using a different mask weight to keep it nonzero. For variable $H$ the table is a list of copies of its truth entries and constants, with at most $n$ entries altogether. This is a substitution in the lower-bound argument, with no claim that the printer has any such freedom. In particular no pattern of removed variables can prevent the use of the same $H$ in all the surviving addresses.

For $`t=\lfloor n/2\rfloor`$ designated addresses write $`u_i`$ for the independent $p$-bit inputs. The following relation then has a fixed Boolean verification circuit of size $`O_C(nk)`$ with **exactly one** satisfying extension for a true tuple and none otherwise.

```math
             \bigwedge_{i=1}^t [\,z_i=H(u_i)\,].
```

The input includes the table of $H$ if desired. Guess a target word. Check that it is a nonzero source by evaluating both target compositions and requiring outgoing but no incoming incidence. On the projected label compare colour, phase, data and padding to the prescribed ones, and check only the specified $z$ positions. Every other $z$ position is forced by the old matching. Since $x$ is nonzero there is exactly one eligible old tail and exactly one lift if the specified bits are right. Every gate value of the verification circuit is then forced. This uses neither a promise test nor the length of a path.

Indeed each active target argument has fewer than $2s$ free variables, so it can retrieve its bit from the current word by a fixed binary multiplexer on these variables with fewer than $`2^{2s}`$ switches. Off a branch where the slot is inactive select zero. All truth, arity and constant-size row operations use boundedly many gates per evaluation, even if the same parameter occurs repeatedly. Use four full evaluations for the two compositions. Label comparisons, the nonzero check and the two equality tests have linear size. Counting every argument of every gate also pays for splitting all shared wires into binary copy trees.

Consequently there is a trivalent bit tensor network over **every** field of volume $`O(M\,2^{2s}+nk)`$ for this relation, with fixed topology. Use one truth constraint per binary gate, equality forks for copies, and pin acceptance to one. Each guessed bit is summed once and each exterior bit has one leg. The entry is a sum over consistent extensions and is exactly zero or one, so no cancellation assumption is needed. Even a never-read guessed bit would count both assignments. Such a bit cannot occur on a true tuple by uniqueness. This construction permits arbitrary internal sharing between the $t$ calls.
