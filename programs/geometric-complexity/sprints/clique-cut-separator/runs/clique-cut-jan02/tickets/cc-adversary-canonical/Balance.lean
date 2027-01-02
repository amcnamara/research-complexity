import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace CanonicalBalance

/-- At a missing bit the two tagged nonnegative contributions sum
    to its zero mismatch, so both vanish regardless of their size. -/
theorem tagged (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hz : a+b = 0) :
    a = 0 ∧ b = 0 := by constructor <;> linarith

/-- The two equal weighted masses recover the signed statistic after
    division by distance, even for signed test weights. -/
theorem untilt {ι : Type*} (I : Finset ι) (p q d f : ι → ℝ) (g : ℝ)
    (hd : ∀ i ∈ I, d i ≠ 0) :
    ∑ i ∈ I, ((g*p i*d i)-(g*q i*d i))/d i*f i =
        g * ∑ i ∈ I, (p i-q i)*f i := by
  rw [mul_sum]
  refine sum_congr rfl (fun i hi => ?_)
  rw [← sub_mul, mul_div_cancel_right₀ _ (hd i hi)]
  ring

/-- For any positive decrease, even arbitrarily small, nonnegative
    coefficients cannot pay the exact column under dominance. -/
theorem total {ι : Type*} (I : Finset ι) (b g : ι → ℝ) (e d : ℝ)
    (hb : ∀ i ∈ I, 0 ≤ b i) (hg : ∀ i ∈ I, 0 ≤ g i)
    (he : 0 < e) (hd : 0 < d) (h : ∑ i ∈ I, b i*g i = -e*d) :
    False := by
  have hs : 0 ≤ ∑ i ∈ I, b i*g i :=
    sum_nonneg (fun i hi => mul_nonneg (hb i hi) (hg i hi))
  linarith [mul_pos he hd]

/-- Quantitative normalization of the reciprocal distance gap. -/
theorem gap (n p z w g : ℝ) (hp : 2*p ≤ 1+w) (hn : 0 ≤ n)
    (hz : z ≤ n*p) (hg : 0 ≤ g) (he : g*z = 1) :
    2 ≤ g*(n*(1+w)) := by
  have h : 2*z ≤ n*(1+w) := by linarith [mul_le_mul_of_nonneg_left hp hn]
  linarith [mul_le_mul_of_nonneg_left h hg]

#print axioms tagged
#print axioms untilt
#print axioms total
#print axioms gap
end CanonicalBalance
