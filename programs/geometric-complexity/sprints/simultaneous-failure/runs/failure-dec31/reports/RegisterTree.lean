import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Scalar steps for the conditional intersection count and the common packing. -/
namespace RegisterTree

def twiceCost (s y : ℤ) := s * (s - 1) + 2 * (1 - s) * y

theorem consecutive (s : ℤ) : 0 ≤ s * (s - 1) := by
  by_cases h : s ≤ 0
  · exact mul_nonneg_of_nonpos_of_nonpos h (by linarith)
  · exact mul_nonneg (by linarith) (by linarith)

theorem admissible (s y : ℤ) (hy : y = 0 ∨ y = 1) : 0 ≤ twiceCost s y := by
  unfold twiceCost
  rcases hy with rfl | rfl
  · linarith [consecutive s]
  · linarith [consecutive (s - 1)]

theorem unit_test (y : ℤ) : twiceCost 0 y = 2 * y := by unfold twiceCost; ring
theorem hit_test (y : ℤ) : twiceCost 1 y = 0 := by unfold twiceCost; ring
theorem pair_test : twiceCost 2 1 = 0 := by rfl

theorem inherited_zero (current previous multiplier : ℝ)
    (hc : 0 ≤ current) (hp : 0 ≤ previous) (hm : 0 < multiplier)
    (h : current + multiplier * previous = 0) :
    current = 0 ∧ previous = 0 := by
  have hz : multiplier * previous = 0 := by
    linarith [mul_nonneg hm.le hp]
  exact ⟨by linarith, (mul_eq_zero.mp hz).resolve_left hm.ne'⟩

theorem earlier_term (coef slack rest : ℝ) (hc : 0 < coef) (hf : 0 ≤ slack)
    (hr : 0 ≤ rest) (hz : coef * slack + rest = 0) : slack = 0 := by
  by_contra h
  linarith [mul_pos hc (lt_of_le_of_ne hf (Ne.symm h))]

theorem block_cost (m q n atom : ℝ) (hn : 0 < n)
    (ha : atom ≤ q) (h : 2*n*q ≤ m) :
    n * (q + atom) ≤ m := by
  linarith [mul_le_mul_of_nonneg_left ha hn.le]

theorem surviving_load (entire paid remainder : ℝ)
    (h : entire ≤ paid + remainder) (hp : paid ≤ 0) : entire ≤ remainder := by
  linarith

#print axioms consecutive
#print axioms admissible
#print axioms unit_test
#print axioms hit_test
#print axioms pair_test
#print axioms inherited_zero
#print axioms earlier_term
#print axioms block_cost
#print axioms surviving_load
end RegisterTree
