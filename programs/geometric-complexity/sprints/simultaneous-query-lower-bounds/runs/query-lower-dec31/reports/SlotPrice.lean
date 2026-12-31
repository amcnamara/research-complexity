import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SlotPrice

open Finset

/-- Sum the projected frequency charges. Each slot pays only for the
distinct classes meeting its frequency space. -/
theorem buckets {Q H : Type*} [Fintype Q] [Fintype H]
    (used : Q → H → ℚ) (cost : Q → ℚ) (cap : ℚ)
    (rank : ∀ q, cost q ≤ ∑ h, used q h)
    (small : ∀ h, ∑ q, used q h ≤ cap) :
    ∑ q, cost q ≤ Fintype.card H * cap := by
  calc
    ∑ q, cost q ≤ ∑ q, ∑ h, used q h := sum_le_sum fun q _ => rank q
    _ = ∑ h, ∑ q, used q h := sum_comm
    _ ≤ ∑ _h : H, cap := sum_le_sum fun h _ => small h
    _ = _ := by simp

/-- Average a bound holding for every sample, counting the mass
of each column only once even if several selected slots meet it. -/
theorem hit {S A : Type*} [Fintype S] [Fintype A]
    (w : S → ℚ) (h : S → A → ℚ) (p cap : ℚ)
    (hw : ∀ s, 0 ≤ w s)
    (lower : ∀ s, Fintype.card A * p ≤ ∑ a, h s a)
    (upper : ∀ a, ∑ s, w s * h s a ≤ cap) :
    Fintype.card A * p * (∑ s, w s) ≤ Fintype.card A * cap := by
  calc
    _ = ∑ s, w s * (Fintype.card A * p) := by rw [← sum_mul, mul_comm]
    _ ≤ ∑ s, w s * ∑ a, h s a :=
      sum_le_sum fun s _ => mul_le_mul_of_nonneg_left (lower s) (hw s)
    _ = ∑ a, ∑ s, w s * h s a := by simp_rw [mul_sum]; rw [sum_comm]
    _ ≤ ∑ _a : A, cap := sum_le_sum fun a _ => upper a
    _ = _ := by simp

/-- The final two regimes. J counts output columns with pivots,
   H the mass on the columns of degree at least t. -/
theorem price (d n b J t H : ℚ)
    (hp : 0 < n) (hb : 1 ≤ b) (hj : 0 < J) (hj' : J ≤ 2*n)
    (hd : d = 2*J*t) (hh : d ≤ 2*H)
    (bound : 16*b ≤ t → H * min 1 (t^2 / (16*n*b^2)) ≤ 8*n*b^2) :
    d ≤ 64*n*b^2 ∨ d^3 ≤ 1024*n^2*b^4*J^2 := by
  have bp : 0 < b := by linarith
  have pos : 0 < 16*n*b^2 := mul_pos (mul_pos (by norm_num) hp) (pow_pos bp _)
  by_cases h : 16*b ≤ t
  · have e := bound h
    rcases le_total 1 (t^2 / (16*n*b^2)) with g|g
    · rw [min_eq_left g, mul_one] at e
      left
      linarith
    · rw [min_eq_right g, ← mul_div_assoc] at e
      have c := (div_le_iff₀ pos).mp e
      have c' : d*t^2 ≤ 256*n^2*b^4 := by
        linarith [mul_le_mul_of_nonneg_right hh (sq_nonneg t)]
      right
      calc
        d^3 = (d*t^2) * (4*J^2) := by rw [hd]; ring
        _ ≤ (256*n^2*b^4) * (4*J^2) :=
          mul_le_mul_of_nonneg_right c' (mul_nonneg (by norm_num) (sq_nonneg J))
        _ = _ := by ring
  · left
    have h1 := mul_le_mul_of_nonneg_left (le_of_not_ge h) (le_of_lt hj)
    have h2 := mul_le_mul_of_nonneg_right hj' (le_of_lt bp)
    have h3 := mul_le_mul_of_nonneg_left (show b ≤ b^2 by nlinarith) (le_of_lt hp)
    linarith

#print axioms buckets
#print axioms hit
#print axioms price

end SlotPrice
