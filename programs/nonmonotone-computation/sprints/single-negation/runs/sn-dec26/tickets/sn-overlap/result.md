# Exact support-only realization can cost exponentially more than the decision

**No.** Even when one rectangle per node suffices to cover the misses of the zero cofactor, every redesigned producer realizing the entire target by support-only acceptance can require exponential cost. Adding the positive decision size to the budget does not help.

Let $`f=H(x,\neg G(x))`$ be increasing on the full cube, $`A=H(x,0)`$ and $`B=H(x,1)`$. A positive producer must compute $B$ exactly. Its enabled answer $`J_K`$ tests for an accepted proof whose set of raw labels is contained in the input. Use the [physical one-hole convention](source.md#model) with independent proof choices on repeated reads. Count each binary AND, OR and source NOT once, including ancestors. Inputs, constants, wires and sharing are free. There is no restriction on depth or nonuniform redesign.

## Comparison

On the [fixed alphabet family](fixed.md), at infinitely many raw input lengths $N$, there is a source of size $s$, a supplied producer of size $b$ and a support-only language $K$ with total rectangle count $R$ satisfying

```math
 A\lor J_K=f,\qquad s+b+R+1+S_0(f)=O(N\log^4 N),
```

where $`S_0(f)`$ is minimum positive decision size. **Every** redesigned producer with $g$ gates and support-only $L$ satisfying $`J_L=f`$ obeys

```math
 g+\max_v \mathrm{cover}_1(v,L)\ \ge\ 2^{\Omega(N)}.
```

The maximum ranges over physical nodes, so this also defeats a polynomial bound on the total. The family uses a nonuniform choice of a binary matrix proved to exist. The [explicit variant](source.md) needs no such choice and gives $`N^{\Omega(\sqrt N)}`$ against an old price of $`O(N^{3/2})`$. Both are exact single-output comparisons.

## Why redesign fails

1. The producer must recognize prescribed pure words from a code. At a selected selector value those words are false for the target. We cut **rejected** proofs of those words. Splicing an inside proof into an outside context still gives a producer proof.
2. If the two words agree on the repeated positions, the splice stays pure. The outside positions then determine the entire codeword. For any small producer this [forces many repeated positions](cut.md#why-many-positions-must-be-used-twice) in one group of cuts at the same physical gate.
3. On a suitable submatrix the positive entries have exactly $t$ positions with two different symbols, where $t$ is the family parameter. The parity of their binary inner products decides truth. Every such true support is **minimal for the target**. Whatever proof certifies it, support consistency forces the same answer on the splice. A [distance count and a signed sum](distance.md) give many ones and a bound on the area of each rectangle.
4. Each of these true supports contains a strictly smaller input satisfying $B$. The initial prediction that minimal inputs of $B$ alone would force the obstruction was incomplete. The decisive issue is the production of **nonminimal** supports of $B$ from mandatory proofs. They arise even if a separate branch already certifies all the needed positives.

## Controls and first missing premise

The [preceding result](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/result.md#prediction-controls-and-decision) was known to me. There a single extra AND removed a restriction on a positive replacement. Here the question is the cost of realizing $f$ by the enabled bit itself. On the present family, retaining the unsimplified continuation and adding one shared AND both permit exact maximal acceptance. In both cases the covers are expensive. Evaluating the rule on a given support is cheap.

[Appending the zero cofactor](overlap.md#testing-the-redesigns) still works universally with branch tags. In the new example every realization with polynomial gates and covers using tags must give opposite proof answers on $`2^{\Omega(N)}`$ distinct identical supports. Equation (1) of [the count](overlap.md) bounds this price even if the permitted disagreements form an arbitrary exceptional set. With unrestricted new covers, accepting all true supports still suffices after appending the zero cofactor.

**How much of the producer truth table is needed?** The lower bound already holds if the producer agrees with $B$ on pure words with selector $`(1,0)`$ and rejects pure codewords with no selector. Indeed any proof at a selected codeword must use $`u_0`$, or it would still fire without selection. It must use every data position, or changing just that symbol to a different one would enable the same proof on a pure noncodeword. Both codes have distance greater than one. The rest of the production argument tests only pure splices with this selector. The enabled target is still required on the whole cube.

If no-selector inputs are exempt from the producer requirement, the positive circuit $`B_0\lor f`$ agrees with $B$ whenever any selector is present. Use disjoint internal gates, with $`B_0`$ reading no selector and the positive decision requiring one. Accept a support if it contains a selector. This realizes $f$ and uses at most one rectangle per node. Separately, if producer agreement is required only where $G$ vanishes, the positive decision itself is an admissible producer with all proofs accepted. These two relaxations remove different tests.

**Decision for reuse.** A conversion requiring small exact support-only covers on an exact one-cofactor producer is too strong even for cheap positive decisions. The comparison does not separate adjacent decision sizes. A distinct next test is to allow agreement only at guard zero, retain support-only semantics and charge the producer and its covers without assuming a positive implementation of $f$. The present counterexample admits that relaxation.

[Verification and attribution](checks.md) separate the hand proof, partial formal checks, finite tests and unresolved priority.
