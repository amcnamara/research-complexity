# A change of the NOT inputs can save an unbounded gate factor

**MERGE · candidate for reuse.** Consider a simulation that can use all raw inputs and internal wires, share gates freely and change the schedule. Require only that the **new NOT inputs as a word** be determined by the old NOT word and the weight rank. This includes the [permanent prefix search](https://github.com/amcnamara/research-complexity/blob/be92ba0c94c3661a3eb96aabe6df069bacb40972/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost/interval.md) and arbitrary recodings of its two arguments. We exhibit a superconstant cost for this requirement, even when the only requested answer is **one bit** and no records are requested. Dropping it gives a linear construction on the same example. The final section specifies precisely what transfers to the [remaining decision](guard.md).

## Scale and result

Use the physical cube of that comparison and its weight rank $R$ with $m$ possible values. Choose an integer $`n\ge k_0=\lceil\log_2 m\rceil`$ with $`N=2^n=o(P)`$. This includes $`n=k_0`$. Take

```math
 M=\lfloor m/8\rfloor,\qquad
 L=\left\lfloor\frac18\log_2(nM/N)\right\rfloor,\qquad
 I=L\left\lfloor\frac{n}{4L}\right\rfloor .
```

Then $`n=\Theta(\ell)`$, $M=O(N)$, $`nM/N=\Theta(P/N)\to\infty`$ and $`L\to\infty`$. Logs are binary. We construct a circuit with $n+1$ NOTs whose producer word is the integer $`p'\in[0,2N)`$. Its size $`s_*`$ is $`\Theta(P^8/\sqrt L)=o(P^8)`$. It has $`\Theta(n)`$ adjacent layers of comparable physical size, different changing inputs, and sharing across layers. The following conclusions are purely structural.

1. Suppose a new network has at most $n+O(1)$ NOT gates, and their inputs in some topological order are a function of $(p',R)$ on the specified test domain. If it recovers the two records, even in positive binary notation, it needs $`\Omega(P^8\sqrt L)`$ binary gates.
2. The same cost holds with that condition on the new NOTs if one asks for just

```math
 D=[p'\text{ is even}]\land [R\text{ is even}].
```

3. With new NOTs allowed to use other information, even both records and $D$ together cost $n+O(1)$ NOTs and $`O(s_*)+o(P^8)`$ gates.

The ratio in the first two statements is $`\Omega(L)`$, of order $`\log\ell`$ at $`n=k_0`$. The proof counts gates of **every** implementation with that code condition. It does not require the temporary passes, any specific decoding, or that a single old binary gate be retained. This strengthens the [prefix lookahead obstruction](https://github.com/amcnamara/research-complexity/blob/be92ba0c94c3661a3eb96aabe6df069bacb40972/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-residual-cost/grid.md) for a compiler serving arbitrary producer networks.

## A costly Boolean function with few inputs

Put $`t=\lceil10\ell\rceil`$ and $`b=\lfloor P^8/(n\sqrt L)\rfloor`$. Choose a monotone function $f$ of $t$ bits with minimum positive binary gate count between $Lb$ and $Lb+t$. Indeed the subsets of the middle layer give at least $`2^{\binom{t}{\lfloor t/2\rfloor}}`$ monotone functions by upward closure. The log of the number of circuits of size at most $Lb$ is $`O((Lb+1)\log(t+Lb+2))`$, less than the middle layer size for large $P$. Build a harder function by adding its terms one by one from zero. Each term increases minimum size by at most $t$ via a conjunction followed by OR. Take the first crossing. This uses counting only. This gives no explicit hard function.

## Install a program on the raw ports

For the test subdomain fix every zero star present. The two controls for the following modes are ordinary **positive** inputs. Use $(1,0)$ in the first mode and $(0,1)$ in the second. Select by two ANDs and an OR per producer. Both branches use the same old NOT outputs. On untested settings just take the resulting circuit value.

* In the first mode load $p'$ by the count of $2N-1$ designated raw ports. A positive threshold table and flags of the producer prefix select its next bit at each position. The selected producer and its physical complement extend the prefix flags. This is the ordinary binary search on an integer with unary tests.
* In the second mode program its leading $n$ bits as described below. Its last bit is zero. Call the leading integer $p$. Only the first $I$ bits of $p$ need a programmable binary tree. The rest copy the $I$th producer.

For positions $1$ through $I$, each node $z$ of the binary prefix tree at position $a$ has a separate raw control $`u_z`$. A flag for that prefix is built using both the producers and the supplied NOT outputs, starting with one at the root. At an active node take $`u_z`$ for the digit, with the following exceptions.

Group the positions into intervals of length $L$. For a group ending at $i$, the prefix of length $i-L$ selects one of $`2^{i-L}`$ private banks of $t$ raw bits by AND/OR gating. Different groups have disjoint banks. Evaluate **one** copy of $f$ on the selected vector, shared among the possible nodes in the group. At its last position the node rule is $`u_z\lor(v_z\land f)`$, with $`v_z`$ another raw bit. Keep these bank computations separate across groups. This circuit is chosen before any code of the competing network.

Here are explicit details for imposing the layer stress. Take a topological list of the $f$ gates in each group after the first, divided into $L$ chunks of $b$ gates with any excess in the last chunk. Use the chunk between the preceding NOT and the next producer, including the chunk ending at the last producer in the group. The bank selection is available after the preceding group. To make the dependence at every interface explicit, replace each old binary result $g$ in the chunk before position $a$ by

```math
 g\lor(e_a\land s_{a-1})\lor(d_a\land s_j)\lor(w_a\land F).
```

Here $`s_j`$ is a supplied old NOT output. Cycle $j$ through $`1,\ldots,a-1`$ over the gates of this chunk, using a different starting offset at each position of a group. Use fresh control ports $`e_a,d_a,w_a`$ per position. $F$ is the completed first group's $f$ wire, with unrestricted fan-out. The first group can use its unmodified copy. Feed the OR of the modified chunk outputs gated by another raw control into the next producer by OR in the second mode. Use the modified results everywhere downstream. Thus the layers have actual directed paths between successive NOTs, with many earlier signals entering each one. Charge all these operations. Even rebuilding every term uses only constantly many gates per original gate. Zero these additional controls on the lower-bound inputs. The bank choice remains active there. No hardness is attributed to the decorative wires.

The number of raw controls and bank ports in the second mode is $`O(n t 2^I)=o(N)`$. The first mode needs $2N-1$ more, and the zero stars consume $v=P/16$ other ports. The positive selection overhead is $`O(P^2+nt2^I)`$. There are $I/L$ actual copies of $f$, giving the stated $`s_*`$. All other raw ports may act as ballast. No new physical inputs have been added.

## Force a strict array

Restrict to ranks $R=2M+r'$ for $`0\le r'\lt 2M`$ and to either of the two test modes above. Suppose the new NOT word is a function of just $p',R$ on this subdomain. Pad it on the right with zeros to length $H=n+c$ for a fixed constant $`c\ge2`$ large enough.

The first mode realizes every adjacent horizontal or vertical step in this rectangle by a pair of comparable words. Start with the required count ports and ballast giving weight $Rw$, where $w$ is the rank width. Add one count port for a horizontal step or $w$ ballast ports for a vertical step. The former preserves $R$ since $`w\ge2`$. All the other mode-specific ports can be zero. There is room because the ranks occupy weights from about $P/4$ to $P/2$, $2N=o(P)$, and the zero stars take only $P/16$. Distinct representatives can be used for different steps.

The first unequal NOT input must rise on each comparable step, as all earlier NOT outputs agree. If an output falls, the word must therefore strictly increase. Between consecutive even indices, a positive binary record falls in its last bit on the second step. For $D$ with the other coordinate even, acceptance instead falls on the first step. In either problem this forces strict increase on **both** axes of

```math
 W(p,r)=\text{new NOT word at }(p',R)=(2p,2M+2r).
```

We can now apply [the nested comparison lemma](array.md). Monotonicity also puts every intermediate odd rank's prefix between the two even ones, so stable prefixes across the lemma's row band persist at all intervening ranks.

## Program the hard comparisons on successive faces

For each selected $j$ from that lemma, program a face of the raw cube with just the $t$ bits of one bank free. Its two possible $p$ values are the endpoints of the selected depth-$`i(j)-1`$ block. They share the prefix through $i(j)-1$, then have respectively all zeros or all ones. The larger containing block of depth $i(j)-L$ specifies exactly the bank to be used. On this face the first $j-1$ new NOT inputs equal the reference bits and the $j$th new producer must give $f$ of the free bank.

We justify that all these programs can be ordered, with **every** point of an earlier face below every point of every later one. The depth-$`i(j)-L`$ blocks are disjoint and increasing. A bank is used for at most one face. Set its bits to zero earlier and one later. For a node needed to branch on $f$, take $`(u_z,v_z)=(0,1)`$ there, $`u_z=0`$ earlier and $`u_z=1`$ later, using $`v_z=0`$ earlier and one later. Such a node's entire prefix interval lies in the chosen larger block. It is never needed for another selected face. For all other nodes keep the optional $`v_z`$ at zero. The needed $`u_z`$ values can be filled nondecreasingly over the ordered faces. At a node shared by different faces the selected prefixes on its two sides occur in left-to-right order. Inside the chosen block after a branch, left and right descendants are different nodes. Prescribe zero on the all-zero continuation and one on the all-one continuation. No other face uses these descendants. This establishes the programming by induction, including choices in the earlier groups. All stress controls remain zero.

Keep the first mode's count ports zero and a single ballast setting throughout, chosen so that with all programmable bits zero the rank is $`2M+2r_*`$. Even setting all $`O(nt2^I)`$ programmable bits to one changes the weight by less than $`S=\lfloor N^{1/3}\rfloor`$ eventually. Hence both possible endpoints always have the prescribed new prefix by the lemma, regardless of the varying weight of the free bank. This is why a single antichain or an assumption of fixed weight on a free cube is unnecessary.

## Count physical gates, allowing arbitrary sharing

On the face for $j$, freeze the first $j-1$ NOT outputs of the new circuit to constants. The binary cone of the $j$th producer becomes a monotone circuit for $f$ of that bank. The number of binary gates in this cone that vary on the face is at least $Lb$, since constant gates can be replaced by constants. Charge those physical gates to $j$.

Suppose a gate were charged also to $`k\gt j`$. The gate feeding the earlier producer uses only NOTs before $j$. They have the same values on both faces, since the later test has the reference prefix up to $k-1$. With these substitutions the gate is monotone across the ordered faces, and cannot vary on both. This proves disjointness **without** assuming that the competing circuit uses the given groups, cuts, or any traversal. There are $`\Omega_c(n)`$ charged producers. The total price is therefore $`\Omega_c(nLb)=\Omega_c(P^8\sqrt L)`$ binary gates. This rules out even a constant multiple of the cap in this code model.

## A cheaper implementation on the very same inputs

Take as observations the count ports, mode controls, program and bank ports and every stress control. Their number $q=2N+o(N)$ includes everything feeding the old circuit. Use the [guard construction](guard.md) with **every** complement restored on the whole cube. Equivalently select the single sum $`R+\sum z_i`$ of range length $m+q$, then use the leave-one-out counts and old rank thresholds. Its $n+O(1)$ NOTs supply both orientations of every controlling input and all rank flags. Dualizing the given circuit gives both rails of all the old wires in at most twice its binary size. For $D$ take the OR of the even rank flags and AND with the last old NOT output. This costs at most $`\lceil m/2\rceil`$ extra binary gates. Even preserving **both** records and this answer fits the cap, with the [literal price](guard.md#literal-price) using $J=m+q$, full demands and the cost of the raw weight cuts. This works on the entire physical cube. Its NOT inputs can depend on the number of active control ports separately from the old word and the total rank.

## Scope on the specified residual

The synthetic $D$ does not replace the full separator. It tests the proposed way of combining calculations. For a residual of size $s$ with $`k\le n`$ NOTs one can realize the same record experiment on unused inputs. Let $`J_0`$ be the conjunction of the $v$ zero stars. On this set $`F_-=1`$ by the zero responses, so the set is disjoint from $Z$. Use $`J_0`$ and its one NOT to select each old producer of the test when $`J_0=1`$ or of the residual otherwise, padding to $n+1$. At each position route the common physical NOT output to its downstream consumers in **both** networks. By induction the chosen branch is exact. Leave the final output as the residual's wire. This takes $n+2$ NOTs and

```math
 (s-k)+(s_*-(n+1))+(v-1)+3(n+1)+(n+2)
```

total gates, so it fits for $`s=o(P^8)`$ and a growing saving. Fixing the extra initial NOT input to one in the test makes the enlarged producer word a fixed prefix followed by the test word. Thus even on residual circuits at that budget a compiler required to recover both records everywhere with the code restriction would fail, conditionally on the stated saving. No existence of such an initial growing saver is assumed for the synthetic test or concluded for the host.

On all the test inputs the **full decision** is one. Erasing both reports and computing just that decision breaks the first implication to strictness of the array, even if the new code were restricted. Moreover the upper for $D$ shows that merely abandoning the restriction on the new code suffices even when preserving the reports. No lower bound for a general redesigned separator follows.

## Local checks

Run from the checkout root.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-changing-layers
python3 -B "$d/nested.py"
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean || exit 1
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Charge.lean"
)
```

[nested.py](nested.py) tests 120 increasing arrays and 141,354 aligned jumps, including multiplicity at a common threshold, the square estimate and the entropy identity. A separate test programs five ordered faces of a toy tree, evaluates all 40 choices of the free bank and checks the required prefixes across a band including every intermediate odd row. It uses majority on three bits, a prescribed code and convenient small group lengths. The limiting claims, counting argument, hostile construction and lower bound are hand proofs.

[Charge.lean](Charge.lean) verifies the jump from vertical distances, prefix agreement at earlier gates, disjointness given monotonicity, and the strict increase from a forced descent. The Lean axiom reports for `pay`, `common` and `strict` use `propext` and `Quot.sound`. The proof of `disjoint` is axiom free.
