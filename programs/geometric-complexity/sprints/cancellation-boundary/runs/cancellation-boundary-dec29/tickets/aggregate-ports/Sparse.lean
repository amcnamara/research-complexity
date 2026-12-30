import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Linarith

namespace SparseSwitch

/-- In the routed chart a selected first endpoint forces its own flag.
    The second flag is its complement. -/
theorem incidence (x y f : ℤ)
    (hx : x = 0 ∨ x = 1) (hy : y = 0 ∨ y = 1) (hf : f = 0 ∨ f = 1) :
    x + f - 2*x*f + 2*y*f = 0 ↔ x+y ≤ 1 ∧ f = x := by
  rcases hx with rfl | rfl <;> rcases hy with rfl | rfl <;>
    rcases hf with rfl | rfl <;> decide

/-- Once the bridges have complemented the two bound flags, all
    completions of the row equations are equivalent to this affine table. -/
theorem center (x y l r z : ℤ) :
    l = 1-x ∧ l+r = 1 ∧ r+z = 1-y ∧ 0 ≤ z ↔
    x+y ≤ 1 ∧ l = 1-x ∧ r = x ∧ z = 1-x-y := by
  omega

/-- The two switch masks use the same data. Only the fallback or mate
    permission on the first external row changes. -/
theorem gate (x e t a b : ℤ) (he : e = 0 ∨ e = 1)
    (pair : 0 ≤ t) (exitA : 0 ≤ a)
    (ha : t+a = x) (hb : t+b = 1) (disabled : t ≤ e) (forced : a ≤ 1-e) :
    t = e*x ∧ a = x-e*x ∧ b = 1-e*x := by
  rcases he with rfl | rfl <;> simp <;> omega

#print axioms incidence
#print axioms center
#print axioms gate
end SparseSwitch
