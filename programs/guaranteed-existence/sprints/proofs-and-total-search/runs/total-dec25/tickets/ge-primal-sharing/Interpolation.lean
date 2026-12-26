import Mathlib.LinearAlgebra.Lagrange

/- For an ordered prefix and fixed bottom positions, k marked labels
   must land among s core positions and l in the remaining N-s positions.
   Counts are unnormalized. Absorb the common denominator in the payoffs. -/
namespace CoreSize

open Finset Polynomial
variable {K I : Type*} [Field K] [DecidableEq I]

noncomputable def weight (A : Finset I) (node : I → K) (i : I) : K :=
  eval 0 (Lagrange.basis A node i)

def count (N s : K) (k l : ℕ) : K :=
  (∏ a ∈ range k, (s - a)) * ∏ a ∈ range l, (N - a - s)

noncomputable def law (N : K) (k l : ℕ) : K[X] :=
  (∏ a ∈ range k, (X - C (a : K))) * ∏ a ∈ range l, (C (N - a) - X)

lemma values (N s : K) (k l : ℕ) : eval s (law N k l) = count N s k l := by
  simp only [law, count, eval_mul, eval_prod, eval_sub, eval_C, eval_X]

lemma cost (N : K) (k l : ℕ) : (law N k l).natDegree ≤ k + l := by
  apply natDegree_mul_le.trans
  apply Nat.add_le_add
  · apply (natDegree_prod_le _ _).trans
    simp only [natDegree_X_sub_C]
    simp
  · apply (natDegree_prod_le _ _).trans
    calc
      _ ≤ ∑ _a ∈ range l, 1 := sum_le_sum fun a _ =>
        (natDegree_sub_le _ _).trans (by rw [natDegree_C, natDegree_X]; decide)
      _ = l := by simp

variable {A : Finset I} {node : I → K}

/-- Interpolation at the empty core for every prescribed placement. -/
theorem atEmpty (hn : Set.InjOn node A) (N : K) {k l : ℕ} (hw : k + l < #A) :
    (∑ i ∈ A, weight A node i * count N (node i) k l) = count N 0 k l := by
  have deg : (law N k l).degree < ↑(#A) :=
    degree_le_natDegree.trans_lt (WithBot.coe_lt_coe.mpr ((cost N k l).trans_lt hw))
  have hi := congrArg (eval (0 : K)) (Lagrange.eq_interpolate hn deg)
  simp only [Lagrange.interpolate_apply, eval_finset_sum, eval_mul, eval_C, values] at hi
  exact (sum_congr rfl fun _ _ => mul_comm _ _).trans hi.symm

/-- For a triangle, the contribution with no marked core labels is zero.
    The coefficients can encode any probabilities of internal orientations. -/
theorem cancel (hn : Set.InjOn node A) (N : K) {w : ℕ} (hw : w < #A)
    (pay : ℕ → K) (h0 : pay 0 = 0) :
    (∑ i ∈ A, weight A node i *
      ∑ k ∈ range (w+1), pay k * count N (node i) k (w-k)) = 0 := by
  simp_rw [mul_sum]
  rw [sum_comm]
  refine sum_eq_zero fun k hk => ?_
  have bound : k + (w-k) < #A := by
    rw [Nat.add_sub_of_le (Nat.le_of_lt_succ (mem_range.mp hk))]
    exact hw
  simp_rw [mul_left_comm (weight A node _) (pay k), ← mul_sum, atEmpty hn N bound]
  by_cases hk0 : k = 0
  · rw [hk0, h0, zero_mul]
  have hp : 0 ∈ range k := mem_range.mpr (Nat.pos_of_ne_zero hk0)
  unfold count
  rw [prod_eq_zero hp (by simp), zero_mul, mul_zero]

/-- A star sampled by omitting q comparisons acts as an exact first-rank
    test on a transitive prefix with fewer than #A predecessors. -/
theorem rankTest (hn : Set.InjOn node A) {k : ℕ} (hk : k < #A) :
    (∑ i ∈ A, weight A node i * ∏ a ∈ range k, (node i - a)) =
      if k = 0 then 1 else 0 := by
  have h := atEmpty hn (0 : K) (k := k) (l := 0) (by simpa using hk)
  simp only [count, range_zero, prod_empty, mul_one] at h
  rw [h]
  split
  · next e => simp [e]
  · next ne => exact prod_eq_zero (mem_range.mpr (Nat.pos_of_ne_zero ne)) (by simp)

#print axioms atEmpty
#print axioms cancel
#print axioms rankTest
end CoreSize
