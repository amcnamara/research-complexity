import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace ConditionalMixtures
open Finset

/-- The coefficient left after guessing one present label of a direct word. -/
theorem pin (p m u v : ℝ) :
    1-(p+m)+(u+v) = (1-p)-(m-u)+v := by ring

/-- The deletion sum for the remaining set of size n≥2. -/
theorem delete (n a b t : ℝ) (hn : 2 ≤ n) (ht : t < 0)
    (hd : 0 ≤ (n-2)*t + 2*a-b) : b ≤ 2*a := by
  have h := mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr hn) ht.le
  linarith

/-- At an inclusion-minimal negative profile, the present and absent
conditional masses together are below three, excluding the pin. -/
theorem conditional (p m u f : ℝ) (hp : 0 < p) (hp' : p < 1)
    (hz : f < 0) (hh : 0 ≤ f + p-u) (hd : m-u ≤ 2*(1-p)) :
    1+u/p+(m-u)/(1-p) < 4 := by
  have h₁ : u/p < 1 := (div_lt_one hp).mpr (by linarith)
  have h₂ : (m-u)/(1-p) ≤ 2 := (div_le_iff₀ (by linarith : 0 < 1-p)).mpr hd
  linarith

theorem variation {I : Type*} (s : Finset I) (u v : I → ℝ) (r : ℝ)
    (hu : ∑ j ∈ s, u j = r) (hv : ∑ j ∈ s, v j = r) :
    ∑ j ∈ s, max (u j) (v j) =
      r + (∑ j ∈ s, |u j - v j|)/2 := by
  have he : ∀ a b : ℝ, max a b = (a+b+|a-b|)/2 := by
    intro a b
    rcases le_total a b with h|h
    · rw [max_eq_right h, abs_of_nonpos (by linarith : a-b ≤ 0)]
      ring
    · rw [max_eq_left h, abs_of_nonneg (by linarith : 0 ≤ a-b)]
      ring
  simp_rw [he]
  simp_rw [div_eq_mul_inv]
  rw [← sum_mul, sum_add_distrib, sum_add_distrib, hu, hv]
  ring

/-- The telescoping bound on total perturbation from later directions. -/
theorem remainder (C H a b t : ℝ)
    (hh : 0 ≤ H) (hb : C*b ≤ a) (h : (C-1)*t ≤ H*b) :
    (C-1)*(H*b+t) ≤ H*a := by
  have hle := mul_le_mul_of_nonneg_left hb hh
  linarith

theorem leading (C H a b t : ℝ) (hc : H+1 < C) (hh : 0 ≤ H)
    (ha : 0 < a) (hb : 1 ≤ b) (h : (C-1)*|t| ≤ H*a) :
    0 < a*b+t := by
  have h' : |t| < a := by
    apply lt_of_mul_lt_mul_left _ (show 0 ≤ C-1 by linarith)
    linarith [mul_lt_mul_of_pos_right hc ha]
  linarith [neg_le_abs t, mul_le_mul_of_nonneg_left hb ha.le]

/-- A good row restored by increasing a finite allowance. -/
theorem allowance (v m d : ℝ) (hd : 0 < d)
    (h : v/d ≤ m) : v ≤ m*d :=
  (div_le_iff₀ hd).mp h

#print axioms pin
#print axioms delete
#print axioms conditional
#print axioms variation
#print axioms remainder
#print axioms leading
#print axioms allowance
end ConditionalMixtures
