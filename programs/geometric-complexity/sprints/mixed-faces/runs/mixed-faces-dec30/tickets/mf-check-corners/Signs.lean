import Mathlib.Analysis.SpecialFunctions.Trigonometric.Series
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
open Finset Real

namespace CornerCheck
noncomputable section
variable {I : Type} [Fintype I] [DecidableEq I]

def sgn (b : Bool) : ℝ := if b then 1 else -1
def p (_ : I → Bool) : ℝ := ∏ _ : I, (1/2 : ℝ)
def score (a : I → ℝ) (h : I → Bool) : ℝ := ∑ i, a i * sgn (h i)
def energy (a : I → ℝ) : ℝ := ∑ i, (a i)^2

theorem mass : ∑ h : I → Bool, p h = 1 := by
  unfold p
  rw [← Fintype.prod_sum (fun (_ : I) (_ : Bool) => (1/2 : ℝ))]
  norm_num [Fintype.sum_bool]

theorem mgf (a : I → ℝ) :
    ∑ h, p h * exp (score a h) ≤ exp (energy a / 2) := by
  have split (h : I → Bool) :
      p h * exp (score a h) = ∏ i, ((1/2:ℝ) * exp (a i * sgn (h i))) := by
    rw [prod_mul_distrib, ← Real.exp_sum]
    rfl
  simp_rw [split]
  rw [← Fintype.prod_sum (fun (i : I) (b : Bool) => (1/2:ℝ) * exp (a i * sgn b))]
  have e : energy a / 2 = ∑ i, (a i)^2 / 2 := by
    simp only [energy, div_eq_mul_inv, Finset.sum_mul]
  rw [e, Real.exp_sum]
  apply Finset.prod_le_prod
  · exact fun _ _ => sum_nonneg (fun _ _ => by positivity)
  intro i _
  refine le_trans (le_of_eq ?_) (Real.cosh_le_exp_half_sq _)
  rw [Fintype.sum_bool, Real.cosh_eq]
  simp [sgn]
  ring

/-- w is the tilted law of the complete matrix. a contains all its sign means.
    No independence under w is required. -/
theorem tilt (w : (I → Bool) → ℝ) (a : I → ℝ) (R : ℝ) (hr : 0 < R)
    (pos : ∀ h, 0 ≤ w h) (one : ∑ h, w h = 1) (rel : ∀ h, w h ≤ R * p h)
    (mean : ∀ i, ∑ h, w h * sgn (h i) = a i) :
    energy a ≤ 2 * log R := by
  have av : ∑ h, w h * score a h = energy a := by
    simp only [score, Finset.mul_sum, mul_left_comm (w _) (a _)]
    rw [sum_comm]
    simp only [← Finset.mul_sum, mean, energy, pow_two]
  have key : exp (energy a) ≤ R * exp (energy a / 2) := by
    calc
      _ = ∑ h, w h * ((score a h - energy a + 1) * exp (energy a)) := by
        simp only [← mul_assoc, ← sum_mul, mul_add, mul_sub, mul_one, sum_add_distrib,
          sum_sub_distrib, av, one, one_mul, sub_self, zero_add]
      _ ≤ ∑ h, R * (p h * exp (score a h)) := by
        apply sum_le_sum
        intro h _
        refine (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right
          (Real.add_one_le_exp _) (exp_nonneg _)) (pos h)).trans ?_
        rw [← Real.exp_add, sub_add_cancel, ← mul_assoc]
        exact mul_le_mul_of_nonneg_right (rel h) (exp_nonneg _)
      _ ≤ _ := by rw [← mul_sum]; exact mul_le_mul_of_nonneg_left (mgf a) hr.le
  have eq : R * exp (energy a / 2) = exp (log R + energy a / 2) := by
    rw [Real.exp_add, Real.exp_log hr]
  rw [eq, Real.exp_le_exp] at key
  linarith

/-- A cell with correlation at least 7n/15 to its center has probability
    at most exp(-n/10). Use the moment at one half of that center. -/
theorem ball (S : Finset (I → Bool)) (u : I → Bool)
    (corr : ∀ h ∈ S, (7:ℝ) * Fintype.card I / 15 ≤ ∑ i, sgn (u i) * sgn (h i)) :
    ∑ h ∈ S, p h ≤ exp (-(Fintype.card I : ℝ) / 10) := by
  let n := (Fintype.card I : ℝ)
  let a : I → ℝ := fun i => (1/2:ℝ) * sgn (u i)
  have e : energy a = n / 4 := by
    have sq (i : I) : (a i)^2 = (1:ℝ)/4 := by
      cases hi : u i <;> norm_num [a, hi, sgn]
    simp only [energy, sq, sum_const, card_univ, nsmul_eq_mul, n]
    ring
  have sc (h) (hS : h ∈ S) : 7*n/30 ≤ score a h := by
    simp only [score, a, mul_assoc, ← Finset.mul_sum]
    unfold n
    linarith [corr h hS]
  have key : (∑ h ∈ S, p h) * exp (7*n/30) ≤ exp (energy a/2) := by
    rw [sum_mul]
    apply le_trans _ (mgf a)
    apply le_trans _ (sum_le_sum_of_subset_of_nonneg (subset_univ S)
      (fun h _ _ => mul_nonneg (show 0 ≤ p h by unfold p; positivity) (exp_nonneg (score a h))))
    exact sum_le_sum (fun h hS => mul_le_mul_of_nonneg_left
      (Real.exp_le_exp.mpr (sc h hS)) (by unfold p; positivity))
  refine ((le_div_iff₀ (exp_pos _)).mpr key).trans ?_
  rw [← Real.exp_sub, Real.exp_le_exp, e]
  unfold n
  linarith [Nat.cast_nonneg (α := ℝ) (Fintype.card I)]

#print axioms mass
#print axioms tilt
#print axioms ball
end
end CornerCheck
