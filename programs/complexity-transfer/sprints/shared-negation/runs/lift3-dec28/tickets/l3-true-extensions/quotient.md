# What remains after using all exterior signs

CERT · circuit · candidate

Use the [ordered split experiment](../../../../SPRINT.md#one-fixed-comparison) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Fix the labelled graph, matching, requests and split trees before any circuit. At $`P=16v`$ ports, accept the full upward closure $U$ of coherent edge rows, reject the full downward closure $V$ of common two-entry table columns with singleton charge at the first core vertex, and leave the gap free. Count physical binary AND and OR and unary NOT gates once each, including input complements and shared gates. Inputs, constants, wires, fan-out and depth are free. The circuits are nonuniform and exact. Keep the literal $`P^8`$ cap and the three [lower inputs](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) of induced packing, full-alphabet Index lifting and connected rational Tseitin degree. The new structural arguments need the graph and the earlier placement. They do not improve the unrestricted lower bound.

Write $`\ell=\log_2P`$, $`L=\log_2\ell`$. All references to [the true-set comparison](../l3-slack-sets/result.md) use `f6fc5a15935f9d2d69df4be39946bb20d0779f7e`.

## The actual branch

Take $`u\to\infty`$, $`u\le W\le2u\le c_C\ell`$ with $`C\ge2`$ integral and $`c_C`$ sufficiently small. Use the prescribed $`g=CW`$ balanced consecutive groups and the raw rank $`\lfloor |z|/W\rfloor`$. The [color tables](../l3-slack-sets/branches.md#live-inputs-and-their-physical-cost) compute a unique vector $c$ at each live color. With $`m_i`$ missing ports out of $`n_i`$ in group $i$, its slack $`\sigma_i=c_i-m_i`$ is nonnegative and sums to the raw weight remainder. The [required case (11)](../l3-slack-sets/reserve.md#the-sufficient-hypothesis) inside $`Z^\dagger=\{A^\dagger=0,B_*=1\}`$ has

```math
 T=\{i:\sigma_i\gt0\},\quad |T|=\lfloor W/8\rfloor,\quad
 W/3\le\sum_i\sigma_i\le 3W/5,\quad
 \min_{i\in T}\sigma_i\ge2,\quad n_i-c_i\ge n_i/32.
```

Outside $T$ both signs of each input are correct by omitted counts. Inside give the raw inputs, with the positive auxiliaries after the earlier paid flags. Correctness is simultaneous at every required positive and negative, with no advice about the actual hidden weights.

For a star $s$ at vertex $i$ of charge $`b_i`$ take the binary column and target

```math
 a_{i,s}=b_i e_*+\sum_{e\ni i}e_{e,s_e},\qquad t=e_* .          \qquad (1)
```

A coherent row sums to $t$. On any covered word the common tables and value one on $t$ define a functional zero on every enabled column. This proves both closure requirements for the span test. Let $E$ be the span of the enabled exterior columns. Replace **both** the remaining columns and $t$ by their images modulo $E$. Membership is preserved since a residual in $E$ can be supplied by those enabled columns. If the target becomes zero the answer is already yes.

Computing the quotient data costs $`O(P^3)`$ positive gates per branch after supplying both exterior signs. Use the [reviewed dual-rail linear computation](../l3-review-projections/review.md#paying-for-the-two-outputs-together) with one slot per ambient coordinate and zero for absent exterior columns. Once the exterior pivot rows are fixed, clearing their pivot coordinates in order is a linear map with kernel exactly $E$. It changes a vector by an element of $E$ and kills every pivot row. Apply the same map to all candidate columns and the target, independently of hidden permissions. There are $`O(P)`$ slots and $`O(P)`$ coordinates for each of $`O(P)`$ columns, with constant binary cost per bit update, including the two rails. Hidden enable bits are separate positive inputs. No complement of one of them is needed for this step. One copy suffices across all allocations and ranks for that branch. In particular arbitrary downstream tests on the quotient must charge their dependence on its varying entries over the full branch.

## Exact representation on the concentrated placement

There is a sharper fact than equivalence of two answers. Use the [physical terminals](../l3-slack-sets/host.md#routing-and-the-actual-signs) and [improved placement size](../l3-slack-sets/mixing.md#charge-the-larger-pattern) for $n$ binary columns $`A_i`$, target $`\tau`$, and $h$ entries equal to one, where

```math
 n+h+\ell^2\le c_0P/\ell^2.                                     \qquad (2)
```

Denote the one raw switch column per permission by $`p_i`$. Let $B$ be the span of **all** permanently enabled physical columns, including hidden constants. These constants are fixed by the restriction. Contracting them for the proof does not assume the circuit has identified them. All changing permissions are hidden, so $`E\subseteq B`$. For every $`y\in\mathbb F_2^n`$ and $`\delta\in\mathbb F_2`$,

```math
 \delta t+\sum_i y_i p_i\in B
 \quad\Longleftrightarrow\quad
 \delta\tau+\sum_i y_i A_i=0.                                   \qquad (3)
```

**From right to left.** Recall that the routed logical network imposes $`Ay=\tau t_0`$ with control $`t_0`$ forced to one by the single odd parity body. All other used constraints are homogeneous. The two kinds of two-leg links transmit equality. When $`\delta=1`$, extend the given coefficient assignment with $`t_0=1`$ to a coherent row using exactly the indicated switch choices. The tree and padding use their fixed reference stars. Subtracting the switching columns from (1) proves the inclusion. When $`\delta=0`$, use $`t_0=0`$ and the homogeneous equations, keeping the odd body out of this assignment. At every ordinary used site take the binary difference of the chosen star column and its zero-star column. The charge cancels. Each participating edge contributes the same difference at both ends, and the leg into the omitted body is zero. At a unary control with bit one the difference involves $`p_i`$ and one permanent column. All other terms are permanent. Thus the desired sum is in $B$ also in this case.

**From left to right.** Give each used edge a vector-valued slope. At a ternary parity constraint require all three slopes equal, and at a ternary equality require their sum zero. A wire transmits the slope. Give each row of $`Ay=\tau t_0`$ its coordinate unit on the parity tree. Summing repeated occurrences up the equality trees gives exactly $`A_i`$ on the permission legs and $`\tau`$ on the control leg. Repetitions in pairs cancel and triples have the effect of one. Redundant two-occurrence equations may use zero labels. Empty false rows, if present, can be kept separately when their number fits (2). Equivalently, collapse identical such rows and copy their coordinate in the assigned slope vector. Empty identities need no label.

On each parity link use a constant slope and on each equality link carry the common external slope along one internal path, zero elsewhere. On the odd body use constant slope $`\tau`$. Give every unused incidence slope zero. At every permanent star the sum of the slopes selected by one bits is therefore zero except at the odd site, where it is $`\tau`$. Write $`d_i`$ for this contribution at physical vertex $i$. Since $`\sum_i(d_i+b_i\tau)=0`$, choose edge offsets with these incidence sums by a spanning tree. Map $t$ to $`\tau`$, $`e_{e,0}`$ to the offset and $`e_{e,1}`$ to the offset plus the slope. The resulting linear map kills all permanent columns, even arbitrary exterior additions allowed by the placement, and takes $`p_i`$ to $`A_i`$. This proves necessity.

Thus the generated quotient of (1) on these columns is isomorphic to the specified representation, with the target distinguished. We may use the linear image even on subspaces before contracting hidden constants. In particular a common fact that a physical direction belongs to the enabled span implies the same fact about its image. There is no claim that projecting a missing direction preserves its absence without checking the kernel.

## Test the entire earlier window first

Use the [single-group configuration](../l3-slack-sets/transfer.md#smaller-orders-literal-cap-and-sharing) in (17) with $p$ smaller-host columns (1) and $`2p`$ zero columns. The four ranks of the supplier, the live color, its vector and true support, and the exterior signs are fixed on a common interval of $`d'=\Omega(u)`$ weights inside $`[p,p+\lfloor u/16\rfloor-1]`$. This uses the earlier affine variation of **both** pruning counts. For every input setting in that interval (3) realizes precisely the smaller column dependencies, with all the dummy columns zero. Every weight of the smaller host is reached by the one-copy padding in (17). The conclusion holds for the entire interval before selecting any one layer.

Consequently the quotient alone has not removed the smaller decision. At $`P=\Theta(p\log_2^2p)`$ a positive continuation of cost $s$ on this one placement would give the full smaller decision with $`s+O(P^7)+O(p^2)`$ gates and $`\log_2 p-\log_2 u+O(1)`$ NOTs. Here a cost $`s=o(P^8/\ell^{16})`$ suffices for $`p^8`$. A bare $`P^8`$ transfers at every fixed degree greater than eight. The same-order route uses the entire [reassignment](../l3-slack-sets/reserve.md#reassign-slack-without-moving-a-port), which charges the color reconstruction and every physical copy. At that order $`O(P^{8-\epsilon})`$ per width, color and set for fixed $`\epsilon\gt0`$ suffices under the literal cap after shrinking $`c_C`$, since there are only $`2^{O_C(u)}`$ choices and $`O_C(P^7)`$ other gates. The question is now what the continuation can share.
