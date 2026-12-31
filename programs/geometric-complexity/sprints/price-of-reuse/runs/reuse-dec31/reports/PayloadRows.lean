import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Real.Basic

/-! Local steps for the payload row argument. -/
open Finset
namespace PayloadRows

/-- A sufficiently large multiple restores a signed coordinate even if the
new summand points the other way. -/
theorem amplify (x y L T : ℝ) (h : T + |y| < L * |x|) (pos : 0 ≤ L) :
    T < |y + L * x| := by
  have a := abs_add_le (y + L*x) (-y)
  rw [show y + L*x + -y = L*x by ring, abs_mul, abs_neg, abs_of_nonneg pos] at a
  linarith

/-- Carry the change in an ancestor forward, keeping the current reading. -/
theorem carry (new old L M f : ℝ) :
    f + (L+M)*new = f + L*old + L*(new-old) + M*new := by ring

/-- A linear functional vanishing on all earlier rows also vanishes on
their span. Evaluate it only on the coordinates that were retained. -/
theorem survives {α β : Type} (kept : Finset α) (steps : Finset β)
    (test current : α → ℝ) (row : β → α → ℝ) (c : β → ℝ)
    (early : ∀ i ∈ steps, ∑ g ∈ kept, test g * row i g = 0)
    (now : ∑ g ∈ kept, test g * current g ≠ 0) :
    ∃ g ∈ kept, current g ≠ ∑ i ∈ steps, c i * row i g := by
  by_contra! h
  apply now
  calc
    _ = ∑ g ∈ kept, ∑ i ∈ steps, c i * (test g * row i g) := by
      apply sum_congr rfl
      intro g hg
      rw [h g hg, mul_sum]
      apply sum_congr rfl
      intro i _
      ring
    _ = ∑ i ∈ steps, c i * ∑ g ∈ kept, test g * row i g := by
      rw [sum_comm]
      exact sum_congr rfl (fun _ _ => (mul_sum _ _ _).symm)
    _ = 0 := sum_eq_zero fun i hi => by rw [early i hi, mul_zero]

/-- Erasing k-r positions still leaves room for each independent row. -/
theorem budget (width earlier k r : ℕ) (le : r ≤ k)
    (enough : earlier + 1 ≤ width - (k - r)) :
    earlier + k + 1 ≤ width + r := by
  omega

/-- Sum of the physical cap cannot exceed the number of distinct slots
times the cap even when every incidence is paid. -/
theorem shared {ι : Type} (g : Finset ι) (useCount : ι → ℕ) (m k B : ℕ)
    (width : g.card = m + k) (cap : ∀ i ∈ g, useCount i ≤ B) :
    ∑ i ∈ g, useCount i ≤ (m+k)*B := by
  simpa [width] using (sum_le_sum cap)

#print axioms amplify
#print axioms carry
#print axioms survives
#print axioms budget
#print axioms shared
end PayloadRows
