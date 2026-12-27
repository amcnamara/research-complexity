import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! ListPrice. The two triangle and packing steps in the report.
The joint success probabilities and concentration estimates are premises. -/
namespace ListPrice

theorem errors {α : Type*} (f g r : α → Bool) (xs : List α) :
    (xs.filter (fun i => f i != g i)).length ≤
    (xs.filter (fun i => f i != r i)).length +
    (xs.filter (fun i => g i != r i)).length := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.filter_cons]
    cases h : f x <;> cases j : g x <;> cases k : r x <;>
      simp [h, j, k] <;> omega

theorem packing (a t m : ℝ) (ha : 0 < a) (small : a^2 ≤ 1/2)
    (ht : 0 ≤ t) (first : t*a ≤ m)
    (second : m^2 ≤ m + t^2 * a^4) : t*a ≤ 2 := by
  have h : (t*a)^2 ≤ m^2 := by
    have hp := mul_nonneg (sub_nonneg.mpr first)
      (add_nonneg ((mul_nonneg ht ha.le).trans first) (mul_nonneg ht ha.le))
    nlinarith
  have b : t^2*a^4 ≤ m^2*(1/2) := by
    calc
      t^2*a^4 = (t*a)^2*a^2 := by ring
      _ ≤ m^2*(1/2) := mul_le_mul h small (sq_nonneg a) (sq_nonneg m)
  by_contra! bad
  have hm : 2 < m := bad.trans_le first
  nlinarith [mul_pos (show 0 < m by linarith) (show 0 < m-2 by linarith)]

end ListPrice
#print axioms ListPrice.errors
#print axioms ListPrice.packing
