import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

/-! A finite proof that the rank cost and the cost of an atypical block add.
    Weights w describe the base experiment including the chosen block.
    For each selected interval i, σ i permutes outcomes by flipping the truth.
    The test c is a subprobability over intervals at any given outcome. -/
namespace SpacedReads
open Finset Real

variable {ι Ω : Type} [Fintype ι] [Fintype Ω]

/-- For overlapping (a,b] and (c,d], the total length minus twice
    their intersection is the sum of the endpoint displacements. -/
theorem overlap (a b c d : ℕ) (ab : a ≤ b) (cd : c ≤ d) (ad : a ≤ d) (cb : c ≤ b) :
    (b-a)+(d-c) - 2*(min b d - max a c) =
    (max a c - min a c) + (max b d - min b d) := by omega

/-- Lean indices ranks from zero. -/
noncomputable def weight (j : ℕ) : ℝ := 1 / (((j : ℝ)+1)*((j : ℝ)+2))

theorem weightPos (j : ℕ) : 0 < weight j := by unfold weight; positivity

theorem rankBudget {n : ℕ} (rank : ι ≃ Fin n) :
    ∑ i, weight (rank i).val ≤ 1 := by
  let v (j : ℕ) : ℝ := 1 / ((j : ℝ)+1)
  have telescopes (j : ℕ) : weight j = v j - v (j+1) := by
    dsimp [v, weight]
    push_cast
    have p : (0 : ℝ) < j + 1 := by positivity
    have q : (0 : ℝ) < (j : ℝ) + 2 := by positivity
    rw [show (j : ℝ) + 1 + 1 = j + 2 by ring]
    field_simp
    ring
  have e : ∑ i, weight (rank i).val = ∑ j : Fin n, weight j.val :=
    Equiv.sum_comp rank (fun j => weight j.val)
  rw [e, Fin.sum_univ_eq_sum_range weight n]
  simp_rw [telescopes]
  rw [sum_range_sub' v, show v 0 = 1 by norm_num [v]]
  exact sub_le_self _ (by dsimp [v]; positivity)

/-- Use a = C / M, where C bounds the mean of f and M counts alternatives. -/
theorem twoCosts (σ : ι → Equiv.Perm Ω) (w f : Ω → ℝ) (c : ι → Ω → ℝ)
    (a : ℝ) (ha : 0 < a) (hw : ∀ z, 0 < w z) (mass : ∑ z, w z = 1)
    (hf : ∀ z, 0 < f z) (hc : ∀ i z, 0 < c i z) (code : ∀ z, ∑ i, c i z ≤ 1)
    (budget : ∑ z, w z * f z ≤ Fintype.card ι * a) :
    ∑ i, ∑ z, w z * (log (f (σ i z)) + log (c i (σ i z)) - log a) ≤
      ∑ i, ∑ z, w z * (log (w z) - log (w (σ i z))) := by
  let u (i : ι) (z : Ω) := w z * f z * c i z
  have point (i : ι) (z : Ω) :
      a * (w z * (log (f (σ i z)) + log (c i (σ i z)) - log a)) ≤
      a * (w z * (log (w z) - log (w (σ i z)))) + (u i (σ i z) - a * w z) := by
    have hp := mul_pos ha (hw z)
    have hu := mul_pos (mul_pos (hw (σ i z)) (hf (σ i z))) (hc i (σ i z))
    have h := mul_le_mul_of_nonneg_left
      (log_le_sub_one_of_pos (div_pos hu hp)) hp.le
    rw [mul_sub, mul_div_cancel₀ _ hp.ne', mul_one,
      log_div hu.ne' hp.ne',
      log_mul (mul_pos (hw _) (hf _)).ne' (hc _ _).ne',
      log_mul (hw _).ne' (hf _).ne', log_mul ha.ne' (hw _).ne'] at h
    dsimp [u]
    linarith only [h]
  have sumU : ∑ i, ∑ z, u i (σ i z) ≤ ∑ i : ι, ∑ z, a * w z := by
    have perm (i : ι) : ∑ z, u i (σ i z) = ∑ z, u i z :=
      Equiv.sum_comp (σ i) (u i)
    have norm : (∑ z, a * w z) = a := by rw [← mul_sum, mass, mul_one]
    simp_rw [perm, norm]
    rw [sum_const, card_univ, nsmul_eq_mul, sum_comm]
    refine le_trans (sum_le_sum ?_) budget
    intro z _
    dsimp [u]
    rw [← mul_sum]
    simpa only [mul_one] using mul_le_mul_of_nonneg_left (code z)
      (mul_pos (hw z) (hf z)).le
  have total := sum_le_sum (s := univ) (fun i _ =>
    sum_le_sum (s := univ) (fun z _ => point i z))
  simp only [sum_add_distrib, sum_sub_distrib] at total
  apply le_of_mul_le_mul_left _ ha
  simp only [mul_sum]
  linarith only [total, sumU]

/-- The deterministic square inequality used with u the centered shifted count. -/
theorem deviation (a u : ℝ) : (a-u)^2 ≤ 2*(1+a^2)*(1+u^2) := by
  nlinarith [sq_nonneg (a+u), mul_nonneg (sq_nonneg a) (sq_nonneg u)]

#print axioms overlap
#print axioms weightPos
#print axioms rankBudget
#print axioms twoCosts
#print axioms deviation
end SpacedReads
