import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Ring.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PrivateDraw
open Finset

/-- For each sign a pair of likelihood factors has the same product. -/
theorem factors (x k : ℝ) (hx : x^2 = 1) :
    (1 - k*x)*(1 + k*x) = 1-k^2 := by
  calc
    _ = 1-k^2*x^2 := by ring
    _ = _ := by rw [hx, mul_one]

/-- Apply to weighted word probabilities, then to prior-weighted letter
probabilities. The square-root argument follows FreeOrderCheck.diagonal. -/
theorem aggregate {ι : Type*} (s : Finset ι) (a b c : ι → ℝ) (u : ℝ)
    (hu : 0 ≤ u) (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i) (hc : ∀ i, 0 ≤ c i)
    (h : ∀ i, u*(b i)^2 ≤ a i*c i) :
    u*(∑ i ∈ s, b i)^2 ≤ (∑ i ∈ s, a i)*(∑ i ∈ s, c i) := by
  have ht : Real.sqrt u * (∑ i ∈ s, b i) ≤
      ∑ i ∈ s, Real.sqrt (a i)*Real.sqrt (c i) := by
    rw [mul_sum]
    refine sum_le_sum fun i _ => ?_
    rw [← Real.sqrt_mul (ha i)]
    apply Real.le_sqrt_of_sq_le
    rw [mul_pow, Real.sq_sqrt hu]
    exact h i
  have hcs := sum_mul_sq_le_sq_mul_sq s (fun i => Real.sqrt (a i))
    (fun i => Real.sqrt (c i))
  simp only [Real.sq_sqrt (ha _), Real.sq_sqrt (hc _)] at hcs
  have hh := (pow_le_pow_left₀ (mul_nonneg (Real.sqrt_nonneg u)
    (sum_nonneg fun i _ => hb i)) ht 2).trans hcs
  rw [mul_pow, Real.sq_sqrt hu] at hh
  exact hh

/-- The three masses at tolerance e and total active mass 20e. -/
theorem cap (a b c e k : ℝ) (n : ℕ)
    (he : 0 < e) (hk : k^2 ≤ 1) (ha : a ≤ e)
    (hb : 9*e ≤ b) (hc : c ≤ 11*e) (hp : 0 ≤ c)
    (h : (1-k^2)^n * b^2 ≤ 4*a*c) :
    37/81 ≤ n*k^2 := by
  have hs : (9*e)^2 ≤ b^2 := pow_le_pow_left₀ (by linarith) hb 2
  have hu : 4*a*c ≤ 4*e*(11*e) := by
    exact mul_le_mul (by linarith) hc hp (by linarith)
  have hv := (mul_le_mul_of_nonneg_left hs (pow_nonneg (sub_nonneg.mpr hk) n)).trans
    (h.trans hu)
  have hq : (1-k^2)^n ≤ 44/81 := by
    apply le_of_mul_le_mul_right _ (show 0 < e^2 from pow_pos he _)
    nlinarith
  have hm := one_add_mul_le_pow (show -2 ≤ -(k^2) by linarith) n
  rw [← sub_eq_add_neg] at hm
  nlinarith

#print axioms factors
#print axioms aggregate
#print axioms cap
end PrivateDraw
