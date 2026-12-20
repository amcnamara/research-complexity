import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace OrientedTriples
open Finset Real

/-- Finite atom bound on the entropy cost of the signed perturbation. -/
theorem atom (p σ s d h : ℝ) (hs : 0 < s) (hd : 0 < d) (d1 : d ≤ 1)
    (hh : h = s*d/64) (hp : s/2 ≤ p) (sign : σ = 1 ∨ σ = -1) :
    0 < p+h*σ ∧ (p+h*σ)*log (p+h*σ) - p*log p ≤
      h * (σ * log p) + h*σ + h*d/32 := by
  have pp : 0 < p := by linarith
  have ph : 0 < h := by rw [hh]; exact div_pos (mul_pos hs hd) (by norm_num)
  have qp : 0 < p+h*σ := by rcases sign with he|he <;> rw [he] <;> nlinarith
  refine ⟨qp, ?_⟩
  have a := log_le_sub_one_of_pos (div_pos qp pp)
  rw [log_div qp.ne' pp.ne'] at a
  have b := mul_le_mul_of_nonneg_left a qp.le
  have rem : (p+h*σ)*((p+h*σ)/p-1) = h*σ + h^2/p := by
    have hsq : σ^2 = 1 := by rcases sign with he|he <;> rw [he] <;> norm_num
    field_simp
    nlinarith [congrArg (fun t => h^2*t) hsq]
  have small : h^2/p ≤ h*d/32 := by
    rw [div_le_iff₀ pp]
    have he : h ≤ p*d/32 := by nlinarith [mul_le_mul_of_nonneg_right hp hd.le]
    nlinarith [mul_le_mul_of_nonneg_left he ph.le]
  rw [rem] at b
  linarith

/-- A marginal below half the required oriented contrast pays at most
three quarters of the guaranteed expected log-target gain. -/
theorem entropyCost (p σ : Fin 8 → ℝ) (s d h : ℝ)
    (hs : 0 < s) (hd : 0 < d) (d1 : d ≤ 1) (hh : h = s*d/64)
    (hp : ∀ i, s/2 ≤ p i) (sign : ∀ i, σ i = 1 ∨ σ i = -1)
    (bal : ∑ i, σ i = 0) (low : ∑ i, σ i * log (p i) ≤ d/2) :
    (∑ i, ((p i + h*σ i)*log (p i + h*σ i) - p i*log (p i))) ≤ 3*h*d/4 := by
  have ph : 0 < h := by rw [hh]; exact div_pos (mul_pos hs hd) (by norm_num)
  have bound := sum_le_sum (s := univ) fun i _ =>
    (atom (p i) (σ i) s d h hs hd d1 hh (hp i) (sign i)).2
  simp only [sum_add_distrib, ← mul_sum, bal, sum_const, card_univ, Fintype.card_fin,
    nsmul_eq_mul, Nat.cast_ofNat] at bound
  linarith [mul_le_mul_of_nonneg_left low ph.le]

#print axioms atom
#print axioms entropyCost
end OrientedTriples
