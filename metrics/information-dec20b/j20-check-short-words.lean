import Mathlib.Data.Complex.ExponentialBounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ShortWordCheck

/-- The accumulated branch leakage in the weighted sum over quotient depths. -/
theorem leak (r : ℝ) (hr : 0 ≤ r)
    (x F : ℕ → ℝ) (hx : ∀ j, 0 ≤ x j)
    (hF : F 0 = 0) (recF : ∀ j, F (j+1) = 2*r*(F j + x j))
    (m : ℕ) :
    (1-2*r) * (∑ j ∈ Finset.range m, F j) + F m =
      2*r * (∑ j ∈ Finset.range m, x j) ∧ 0 ≤ F m := by
  induction m with
  | zero => simp [hF]
  | succ m ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ, recF]
    constructor
    · linarith only [ih.1]
    · exact mul_nonneg (by linarith only [hr]) (add_nonneg ih.2 (hx m))

/-- Numerical branch inflation at reciprocal scale 4 D n. -/
theorem step (D n r V F U : ℝ) (hd : 2 ≤ D) (hn : 1 ≤ n)
    (scale : 4*D*n*r = 1) (hf : 0 ≤ F)
    (leakage : (1-2*r)*F ≤ 2*r*V) (prop : U ≤ V + D*F) :
    3*n*U ≤ (3*n+2)*V := by
  have hh : 2 ≤ D*n := by nlinarith
  have hs := mul_le_mul_of_nonneg_left leakage (show 0 ≤ 4*D*n by linarith)
  have he₁ := congrArg (fun w : ℝ => w * F) scale
  have he₂ := congrArg (fun w : ℝ => w * V) scale
  dsimp at he₁ he₂
  have hmain := mul_le_mul_of_nonneg_left prop (show 0 ≤ 3*n by linarith)
  nlinarith only [hs, he₁, he₂, hmain, mul_nonneg (sub_nonneg.mpr hh) hf]

/-- The total inflation on n levels stays below two. -/
theorem horizon (n : ℕ) (hn : 0 < n) :
    (1 + 2/(3*(n:ℝ)))^n < (2:ℝ) := by
  have h : 0 < (n:ℝ) := by exact_mod_cast hn
  have h₁ := Real.add_one_le_exp (2/(3*(n:ℝ)))
  rw [add_comm] at h₁
  apply lt_of_le_of_lt (pow_le_pow_left₀ (by positivity) h₁ n)
  rw [← Real.exp_nat_mul, show (n:ℝ)*(2/(3*(n:ℝ))) = 2/3 by field_simp; ring]
  calc
    _ < Real.exp (Real.log 2) := Real.exp_lt_exp.mpr (by linarith [Real.log_two_gt_d9])
    _ = 2 := Real.exp_log (by norm_num)

#print axioms leak
#print axioms step
#print axioms horizon
end ShortWordCheck
