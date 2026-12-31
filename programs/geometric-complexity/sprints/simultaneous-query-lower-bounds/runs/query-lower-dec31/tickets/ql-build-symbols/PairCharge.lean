import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace JointCharge

open Finset

variable {I : Type*} [Fintype I]

/-- Vary the number of orthonormal columns supported on each event.
Here d may be an upper bound before limiting rank loss. -/
theorem groups (p c d : I → ℝ) (joint z : I → I → ℝ) (K : ℝ)
    (pos : ∀ i, 0 ≤ c i) (nn : ∀ i l, 0 ≤ z i l)
    (diag : ∀ i, z i i = 0) (sym : ∀ i l, z i l = z l i)
    (cap : ∀ i, ∑ l, p l * z i l ≤ K * d i)
    (cover : ∀ i l, i ≠ l → joint i l ≤ c i * p l + c l * p i) :
    ∑ i, ∑ l, joint i l * z i l ≤ 2 * K * ∑ i, d i * c i := by
  have left : ∑ i, ∑ l, c i * p l * z i l ≤ K * ∑ i, d i * c i := by
    rw [mul_sum]
    refine sum_le_sum fun i _ => ?_
    simp_rw [mul_assoc, ← mul_sum]
    exact (mul_le_mul_of_nonneg_left (cap i) (pos i)).trans (le_of_eq (by ring))
  have right : ∑ i, ∑ l, c l * p i * z i l ≤ K * ∑ i, d i * c i := by
    rw [sum_comm]
    conv_lhs =>
      enter [2, l, 2, i]
      rw [sym i l]
    exact left
  have bound : ∀ i l, joint i l * z i l ≤ (c i * p l + c l * p i) * z i l := by
    intro i l
    by_cases h : i = l
    · subst l
      simp [diag]
    · exact mul_le_mul_of_nonneg_right (cover i l h) (nn i l)
  calc
    _ ≤ ∑ i, ∑ l, (c i * p l + c l * p i) * z i l :=
      sum_le_sum fun i _ => sum_le_sum fun l _ => bound i l
    _ ≤ _ := by simp_rw [add_mul, sum_add_distrib]; linarith

#print axioms groups

end JointCharge

namespace PairCharge

open Finset

variable {I : Type*} [Fintype I]

/-- The second inequality of (5). Pair loads are symmetric and
vanish on the diagonal. The cover is required only off-diagonal. -/
theorem charge (p c : I → ℝ) (joint z : I → I → ℝ) (K : ℝ)
    (pos : ∀ i, 0 ≤ c i) (nn : ∀ i l, 0 ≤ z i l)
    (diag : ∀ i, z i i = 0) (sym : ∀ i l, z i l = z l i)
    (cap : ∀ i, ∑ l, p l * z i l ≤ K)
    (cover : ∀ i l, i ≠ l → joint i l ≤ c i * p l + c l * p i) :
    ∑ i, ∑ l, joint i l * z i l ≤ 2 * K * ∑ i, c i := by
  have h := JointCharge.groups p c (fun _ => 1) joint z K pos nn diag sym
    (fun i => by simpa only [mul_one] using cap i) cover
  simpa only [one_mul] using h

/-- Retained trace from the averaged weight identity. -/
theorem trace_bound (K j J n w mass : ℝ)
    (pos : 0 < K) (size : 4 * n ≤ K * j) (keep : j ≤ 2 * J)
    (budget : mass ≤ n) (identity : K * (J - w) = mass) :
    j/4 ≤ w := by
  apply le_of_mul_le_mul_left _ pos
  nlinarith only [size, budget, identity, mul_le_mul_of_nonneg_left keep pos.le]

/-- Final energy accounting in (2). -/
theorem energy (m j n H logq e K C F w : ℝ)
    (mass : j/4 ≤ w) (rows : 0 ≤ m)
    (rank : F ≤ 2*K*C)
    (estimate : m*w ≤ 8*n*(H+logq+1) + 4*(4*F+e) + 4*j*H) :
    m*j/4 ≤ 8*n*(H+logq+1) + 4*j*H + 4*e + 32*K*C := by
  nlinarith only [rank, estimate, mul_le_mul_of_nonneg_left mass rows]

#print axioms charge
#print axioms trace_bound
#print axioms energy

end PairCharge
