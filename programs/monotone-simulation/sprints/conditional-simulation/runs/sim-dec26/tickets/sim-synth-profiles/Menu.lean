import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace Profiles
open Finset

/-- Cancel the two ordered injection counts and sum over the h possible
    old live sites on a specified high block. A, B count the common tails.
    c, d are the two probabilities of an individual group filling. -/
theorem reversal (A B n m h l c d : ℝ)
    (ha : 0 < A) (hb : 0 < B) (hm : 0 < m)
    (hl : 0 < l) (hd : 0 < d) :
    (h * (c / (A * (m * B))) / l) / (d / ((n * A) * B)) =
      c / d * (n / m) * (h / l) := by
  field_simp
  ac_rfl

/-- A one-sided product estimate written with normalized pool and slot
    factors. The two denominators include the new low site. -/
theorem oneStep (e u v w z : ℝ)
    (small : e ≤ 1/8)
    (lv : 0 < v) (lz : 0 < z)
    (hu : 1-e ≤ u) (hv : v ≤ 1+2*e)
    (hw : 1-e ≤ w) (hz : z ≤ 1+2*e) :
    1-6*e ≤ u/v * (w/z) := by
  have hl : 0 ≤ 1-3*e := by linarith
  have h1 : 1-3*e ≤ u/v := by
    apply (le_div_iff₀ lv).mpr
    nlinarith [mul_le_mul_of_nonneg_left hv hl, sq_nonneg e]
  have h2 : 1-3*e ≤ w/z := by
    apply (le_div_iff₀ lz).mpr
    nlinarith [mul_le_mul_of_nonneg_left hz hl, sq_nonneg e]
  have ht := mul_le_mul h1 h2 hl (le_trans hl h1)
  nlinarith [sq_nonneg e]

/-- Multiply lower bounds for all old one bits. -/
theorem multiply {I : Type} (s : Finset I) (e : ℝ) (f : I → ℝ)
    (he : 0 ≤ e) (tiny : (s.card : ℝ) * e ≤ 1 / 2)
    (step : ∀ i ∈ s, 1-e ≤ f i) :
    1 - (s.card : ℝ) * e ≤ ∏ i ∈ s, f i := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    rw [card_insert_of_not_mem hi, Nat.cast_add, Nat.cast_one] at tiny ⊢
    have nn := mul_nonneg (Nat.cast_nonneg (α := ℝ) s.card) he
    have it := ih (by linarith) (fun j hj => step j (mem_insert_of_mem hj))
    have here := step i (mem_insert_self i s)
    have together := mul_le_mul here it (by linarith) (by linarith)
    rw [prod_insert hi]
    nlinarith [mul_nonneg nn he]

#print axioms reversal
#print axioms oneStep
#print axioms multiply
end Profiles
