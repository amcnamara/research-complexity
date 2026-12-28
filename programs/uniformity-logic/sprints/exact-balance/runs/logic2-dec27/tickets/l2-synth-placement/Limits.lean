import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PlacementLimit
open Finset

/-- Domination is local, before taking the absolute sum over refinements. -/
theorem dominate (P Q d : ℚ) (hp : 0 ≤ P) (h : P ≤ 3*Q) (hd : d = P-Q) :
    0 ≤ Q ∧ |d| ≤ 2*Q := by
  refine ⟨by linarith, abs_le.mpr ⟨?_, ?_⟩⟩ <;> linarith

theorem dominateSum {ι : Type*} [Fintype ι] (w d q : ι → ℚ)
    (hw : ∀ i, 0 ≤ w i) (hd : ∀ i, |d i| ≤ q i) :
    |∑ i, w i * d i| ≤ ∑ i, w i * q i := by
  refine (abs_sum_le_sum_abs _ _).trans ?_
  apply sum_le_sum
  intro i _
  rcases abs_le.mp (hd i) with ⟨lo, hi⟩
  have lower := mul_le_mul_of_nonneg_left lo (hw i)
  rw [mul_neg] at lower
  exact abs_le.mpr ⟨lower, mul_le_mul_of_nonneg_left hi (hw i)⟩

/-- Exact partition average of absolute differences with winner and loser slots. -/
theorem average (d h j p : ℚ) (hh : 0 < h) (hj : 0 < j) (hp : 0 < p) :
    p * (h / (h+j)) * (d / (2*p*h)) +
      p * (j / (h+j)) * (d / (2*p*j)) = d / (h+j) := by
  have hsum : h+j ≠ 0 := ne_of_gt (add_pos hh hj)
  field_simp
  ring

/-- The path weight pi is the ideal probability of the loser pattern. -/
theorem amplify (p : ℚ) (hp : 0 < p) (hp1 : p ≤ 1) :
    1/2 ≤ (p/p) / (1-p+p/p) := by
  rw [div_self hp.ne', le_div_iff₀ (show 0 < 1-p+1 by linarith)]
  linarith

/-- If first-event odds are R, one more loser multiplies each component
    by its own ratio. The normalizer of the whole table cancels. -/
theorem odds (small big u v R M : ℚ) (h : small = R*big)
    (hm : M ≠ 0) (hb : big ≠ 0) (hv : v ≠ 0) :
    (small*u/M)/(big*v/M) = R*u/v := by
  rw [h]
  field_simp
  ring

#print axioms dominate
#print axioms dominateSum
#print axioms average
#print axioms amplify
#print axioms odds
end PlacementLimit
