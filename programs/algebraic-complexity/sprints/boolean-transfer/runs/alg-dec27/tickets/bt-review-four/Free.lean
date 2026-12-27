import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-!
The finite product measure after revealing the retained factors.
The independence assertion is explicit in the left side of free_moment.
-/

namespace DepthFiveCheck
open Finset

private theorem chord (b : ℝ) (lo : 0 ≤ b) (hi : b ≤ 1) :
    Real.exp (192 * Real.log 2 * b) ≤ 1 + 2^192 * b := by
  have h := convexOn_exp.2 (Set.mem_univ (192 * Real.log 2)) (Set.mem_univ 0)
    lo (sub_nonneg.mpr hi) (by ring)
  have top : Real.exp (192 * Real.log 2) = 2 ^ 192 := by
    simpa only [Nat.cast_ofNat, Real.exp_log (by norm_num : (0:ℝ) < 2)] using
      Real.exp_nat_mul (Real.log 2) 192
  rw [smul_eq_mul, smul_eq_mul, smul_eq_mul, smul_eq_mul, mul_zero, add_zero,
    top, Real.exp_zero, mul_comm b (192 * Real.log 2)] at h
  linarith

variable {E A : Type} [Fintype E] [DecidableEq E] [Fintype A]

/-- For each fixed reveal, the retained bias at a location is in [0,1].
The size of the address set does not enter except through the point cap. -/
theorem free_moment (p : E → A → ℝ) (b : A → ℝ) (ρ η : ℝ)
    (hp : ∀ e x, 0 ≤ p e x) (norm : ∀ e, ∑ x, p e x = 1)
    (cap : ∀ e x, p e x ≤ ρ) (lo : ∀ x, 0 ≤ b x) (hi : ∀ x, b x ≤ 1)
    (budget : 2^192 * ρ * ∑ x, b x ≤ η) :
    (∑ a : E → A, (∏ e, p e (a e)) * Real.exp (192 * Real.log 2 * ∑ e, b (a e))) ≤
      (1+η)^Fintype.card E := by
  let f (e : E) (x : A) := p e x * Real.exp (192 * Real.log 2 * b x)
  have one (e : E) : ∑ x, f e x ≤ 1+η := by
    calc
      _ ≤ ∑ x, (p e x + 2^192 * ρ * b x) := by
        refine sum_le_sum fun x _ => ?_
        apply (mul_le_mul_of_nonneg_left (chord (b x) (lo x) (hi x)) (hp e x)).trans
        have h := mul_le_mul_of_nonneg_right (cap e x) (lo x)
        linarith
      _ ≤ 1+η := by rw [sum_add_distrib, norm, ← mul_sum]; exact add_le_add_left budget 1
  calc
    _ = ∏ e, ∑ x, f e x := by
      rw [Fintype.prod_sum (κ := fun _ : E => A) f]
      refine sum_congr rfl fun a _ => ?_
      rw [mul_sum, Real.exp_sum]
      exact (prod_mul_distrib (s := univ) (f := fun e => p e (a e))
        (g := fun e => Real.exp (192 * Real.log 2 * b (a e)))).symm
    _ ≤ ∏ _e : E, (1+η) := prod_le_prod
      (fun e _ => sum_nonneg fun x _ => mul_nonneg (hp e x) (Real.exp_pos _).le)
      (fun e _ => one e)
    _ = _ := by simp

#print axioms free_moment
end DepthFiveCheck
