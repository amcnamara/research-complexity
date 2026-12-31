import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith

/-! Local checks for the selector flag argument. -/
namespace MaskFaces
open Finset

theorem store_product (x y z : ℤ) (hx : x = 0 ∨ x = 1)
    (hy : y = 0 ∨ y = 1) (hz : z = 0 ∨ z = 1) :
    0 ≤ x*y - 2*x*z - 2*y*z + 3*z ∧
    (x*y - 2*x*z - 2*y*z + 3*z = 0 ↔ z = x*y) := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;>
    rcases hz with rfl | rfl <;> decide

/-- Evaluation on independent lifted row tests isolates one coefficient vector. -/
theorem isolate {ι : Type*} [Fintype ι] [DecidableEq ι] (c u : ι → ℝ) (j : ι)
    (dual : ∀ i, c i = if i = j then 1 else 0)
    (rel : ∑ i, c i * u i = 0) : u j = 0 := by
  rw [Finset.sum_eq_single j] at rel
  · simpa [dual] using rel
  · intro i _ hi
    simp [dual, hi]
  · simp

theorem small_menu (d p s l : ℕ)
    (budget : s*l ≤ d) (bad : 2*d < p*l) : 2*s < p := by
  by_contra! bigger
  have := Nat.mul_le_mul_right l bigger
  nlinarith

theorem full_cost (a b p t r C z : ℕ) (hits : t*r ≤ z)
    (price : p*z ≤ 2*(C*(a+b))) : p*(t*r) ≤ 2*C*(a+b) := by
  rw [mul_assoc]
  exact le_trans (Nat.mul_le_mul_left p hits) price

end MaskFaces

#print axioms MaskFaces.store_product
#print axioms MaskFaces.isolate
#print axioms MaskFaces.small_menu
#print axioms MaskFaces.full_cost
