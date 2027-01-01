import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DenseCover.Deficit

/-- Last support uses only pairs that were live at their own exposure. -/
theorem signed_count {I : Type} (s : Finset I) (live final drop : I → ℝ)
    (r : ℝ) (prev : ∀ i ∈ s, final i ≤ live i)
    (half : ∀ i ∈ s, live i ≤ 2 * drop i) (loss : ∑ i ∈ s, drop i ≤ r) :
    ∑ i ∈ s, final i ≤ 2*r := by
  calc
    _ ≤ ∑ i ∈ s, live i := Finset.sum_le_sum prev
    _ ≤ ∑ i ∈ s, 2 * drop i := Finset.sum_le_sum half
    _ ≤ _ := by rw [← Finset.mul_sum]; linarith

theorem discard (m r t k a : ℝ) (hm : 0 ≤ m)
    (hr : t ≤ r) (hr' : r ≤ 2*t) (ht : 0 < t)
    (he : k*r ≤ 2*t^2) (hk : 0 ≤ k) (late : a ≤ 4*m*r) :
    k*(m*(m-1)/2)+a*m ≤ 9*m^2*t := by
  have h : k ≤ 2*t := by
    apply le_of_mul_le_mul_right _ ht
    nlinarith
  have g : a ≤ 8*m*t := by nlinarith
  linarith [mul_le_mul_of_nonneg_right h (sq_nonneg m),
    mul_nonneg hk hm, mul_le_mul_of_nonneg_right g hm]

/-- Keep the missing-column term rather than charging the event of any miss. -/
theorem row_update (b u a a' e : ℝ) (hb : 0 < b) (hu : u ≤ b*e)
    (rank : (a-b*u)/(2*b) ≤ a-a') :
    a' ≤ (1-1/(2*b))*a + b*e/2 := by
  have h := (div_le_iff₀ (show 0 < 2*b by linarith)).mp rank
  rw [sub_mul, one_mul, div_mul_eq_mul_div, one_mul]
  have g : a/(2*b) ≤ a + b*e/2 - a' := by
    rw [div_le_iff₀ (show 0 < 2*b by linarith)]
    linarith [mul_le_mul_of_nonneg_left hu hb.le]
  linarith

/-- The recurrence at an arbitrary exponent. -/
theorem iterate (a : ℕ → ℝ) (ρ u : ℝ) (n : ℕ)
    (hp : 0 ≤ ρ)
    (step : ∀ i, i < n → a (i+1) ≤ ρ*a i + (1-ρ)*u) :
    a n ≤ ρ^n*(a 0-u)+u := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h := mul_le_mul_of_nonneg_left
      (ih (fun i hi => step i (Nat.lt.step hi))) hp
    rw [pow_succ]
    linarith [step n (Nat.lt_succ_self n)]

theorem finish (a b u e w : ℝ) (h0 : a ≤ b^2) (hu : u = b^2*e)
    (hw : 0 ≤ w) (hw' : w ≤ e) :
    w*(a-u)+u ≤ 2*b^2*e := by
  have g : 0 ≤ u := by rw [hu]; exact mul_nonneg (sq_nonneg b) (hw.trans hw')
  linarith [mul_nonneg hw g, mul_le_mul_of_nonneg_left h0 hw,
    mul_le_mul_of_nonneg_left hw' (sq_nonneg b)]

theorem level (m t : ℝ) (hm : 512 ≤ m) (ht : t ≤ m/256) :
    m^3/4 ≤ 4*(m*(m-1)*(m-2)/6-9*m^2*t) := by
  linarith [mul_le_mul_of_nonneg_left ht (sq_nonneg m),
    mul_le_mul_of_nonneg_right hm (sq_nonneg m),sq_nonneg m]

#print axioms signed_count
#print axioms discard
#print axioms row_update
#print axioms iterate
#print axioms finish
#print axioms level

end DenseCover.Deficit
