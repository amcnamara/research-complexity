import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Series

/-! Independent fair signs. The same exponential moment controls
the rare threshold patterns and the total correlation of a factor row. -/
namespace VisibleRank.Signs
noncomputable section
open Finset Real
variable {I : Type*} [Fintype I] [DecidableEq I]

def sign (b : Bool) : ℝ := if b then 1 else -1

def score (a : I → ℝ) (x : I → Bool) := ∑ i, a i * sign (x i)

def coin (I : Type*) [Fintype I] : ℝ := (1/2 : ℝ)^Fintype.card I

theorem moment (a : I → ℝ) :
    (∑ x : I → Bool, coin I * exp (score a x)) ≤ exp ((∑ i, a i^2)/2) := by
  have entry (i : I) :
      (∑ b : Bool, (1/2 : ℝ) * exp (a i * sign b)) ≤ exp (a i^2 / 2) := by
    rw [Fintype.sum_bool]
    apply le_trans _ (cosh_le_exp_half_sq (a i))
    simp [sign, cosh_eq]
    linarith
  have h := prod_le_prod (s := univ)
    (fun i _ => sum_nonneg fun b _ =>
      show 0 ≤ (1/2 : ℝ) * exp (a i * sign b) by positivity)
    (fun i _ => entry i)
  rw [Fintype.prod_sum, ← exp_sum] at h
  simp only [prod_mul_distrib, prod_const, card_univ, ← exp_sum, div_eq_mul_inv,
    ← sum_mul, coin, score, one_mul, one_pow] at h ⊢
  exact h

theorem exceptional (a : I → ℝ) (h : ∀ i, (a i)^2 = 1) (ρ : ℝ) (pos : 0 ≤ ρ) :
    ((univ.filter fun x : I → Bool => ρ * Fintype.card I ≤ score a x).card : ℝ) *
      coin I ≤ exp (-(ρ^2 * Fintype.card I)/2) := by
  let E := univ.filter fun x : I → Bool => ρ * Fintype.card I ≤ score a x
  let v (i : I) := ρ * a i
  have sq : ∑ i, v i^2 = ρ^2 * Fintype.card I := by
    simp only [v, mul_pow, h, mul_one, sum_const, card_univ, nsmul_eq_mul, mul_comm]
  have m := moment v
  rw [sq] at m
  have pc : 0 ≤ coin I := by unfold coin; positivity
  apply le_of_mul_le_mul_right _ (exp_pos (ρ^2 * Fintype.card I))
  calc
    _ = ∑ _x ∈ E, coin I * exp (ρ^2 * Fintype.card I) := by
      rw [sum_const, nsmul_eq_mul, mul_assoc]
    _ ≤ ∑ x ∈ E, coin I * exp (score v x) := by
      apply sum_le_sum
      intro x hx
      have h' : ρ * Fintype.card I ≤ score a x := (mem_filter.mp hx).2
      have e : score v x = ρ * score a x := by simp only [score, v, mul_assoc, mul_sum]
      rw [e, pow_two, mul_assoc]
      exact mul_le_mul_of_nonneg_left (exp_le_exp.mpr (mul_le_mul_of_nonneg_left h' pos)) pc
    _ ≤ ∑ x, coin I * exp (score v x) :=
      sum_le_sum_of_subset_of_nonneg (subset_univ E) (fun _ _ _ => by positivity)
    _ ≤ _ := by
      rw [← exp_add]
      exact m.trans (exp_le_exp.mpr (by linarith))

/-- Use the probability proportional to a nonnegative row. Having mean
at least exp(-K) times its maximum implies the atom bound below. -/
theorem squared (p : (I → Bool) → ℝ) (v : I → ℝ) (K : ℝ)
    (nn : ∀ x, 0 ≤ p x) (prob : ∑ x, p x = 1)
    (cap : ∀ x, p x ≤ coin I * exp K)
    (coord : ∀ i, ∑ x, p x * sign (x i) = v i) :
    (∑ i, v i^2) ≤ 2*K := by
  let B := (∑ i, v i^2)/2
  have h (x) : p x * (score v x - B - K + 1) ≤ coin I * exp (score v x) / exp B := by
    have lo := mul_le_mul_of_nonneg_left (add_one_le_exp (score v x - B - K)) (nn x)
    refine lo.trans ((mul_le_mul_of_nonneg_right (cap x) (exp_pos _).le).trans_eq ?_)
    rw [exp_sub, exp_sub]
    field_simp
    ring
  have total := sum_le_sum (s := univ) fun x _ => h x
  have bound : (∑ x, coin I * exp (score v x) / exp B) ≤ 1 := by
    simp only [div_eq_mul_inv, ← sum_mul]
    exact (mul_inv_le_iff₀ (exp_pos _)).mpr (by rw [one_mul]; exact moment v)
  have e : ∑ x, p x * score v x = ∑ i, v i^2 := by
    simp only [score, mul_sum]
    rw [sum_comm]
    apply sum_congr rfl
    intro i _
    simp only [mul_left_comm (p _) (v i), ← mul_sum, coord, sq]
  have step := total.trans bound
  simp only [mul_add, mul_sub, mul_one, sum_add_distrib, sum_sub_distrib, ← sum_mul,
    prob, one_mul, e] at step
  unfold B at step
  linarith

#print axioms moment
#print axioms exceptional
#print axioms squared
end
end VisibleRank.Signs
