import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace SparseRequest
open Real Finset

/-- Requested samples alone pay their conditional divergence. -/
theorem retained (n l ρ d e total : ℝ) (hl : 0 < l)
    (h : n * ρ = l) (off : 0 ≤ n * (1-ρ) * e)
    (bound : n * (ρ*d + (1-ρ)*e) ≤ total) :
    d ≤ total / l := by
  rw [le_div_iff₀ hl, ← h]
  nlinarith only [off, bound]

/-- A divergence term with negligible atom mass may be negative.
It is bounded below by a linear function of both atom masses. -/
theorem atom (p q : ℝ) (hp : 0 < p) (hq : 0 < q) :
    p-q ≤ p*log (p/q) := by
  have a := mul_le_mul_of_nonneg_left (log_le_sub_one_of_pos (div_pos hq hp)) hp.le
  rw [log_div hq.ne' hp.ne', mul_sub p (q/p), mul_div_cancel₀ _ hp.ne'] at a
  rw [log_div hp.ne' hq.ne']
  linarith

/-- One term of the weighted log bound on requested support. -/
theorem localLog (p q c F : ℝ) (hp : 0 < p) (hq : 0 < q)
    (hc : 0 < c) (hF : 0 < F) :
    p*(log c - log (p/q)) - p*log F ≤ q*c/F-p := by
  have a := mul_le_mul_of_nonneg_left
    (log_le_sub_one_of_pos (div_pos (mul_pos hq hc) (mul_pos hp hF))) hp.le
  rw [log_div (mul_pos hq hc).ne' (mul_pos hp hF).ne',
    log_mul hq.ne' hc.ne', log_mul hp.ne' hF.ne'] at a
  rw [log_div hp.ne' hq.ne']
  have t : p*(q*c/(p*F)-1) = q*c/F-p := by field_simp; ring
  rw [t] at a
  linarith

theorem aggregate {I : Type} [Fintype I] (p q c : I → ℝ) (F : ℝ)
    (hp : ∀ i, 0 < p i) (hq : ∀ i, 0 < q i) (hc : ∀ i, 0 < c i)
    (hF : 0 < F) (mass : ∑ i, p i = 1)
    (price : ∑ i, q i * c i ≤ F) :
    ∑ i, p i*(log (c i) - log (p i/q i)) ≤ log F := by
  have h := Finset.sum_le_sum (s := univ)
    (fun i _ => localLog (p i) (q i) (c i) F (hp i) (hq i) (hc i) hF)
  rw [sum_sub_distrib, sum_sub_distrib, ← sum_mul, mass] at h
  conv_rhs at h => lhs; arg 2; ext; rw [div_eq_mul_inv]
  rw [← sum_mul, ← div_eq_mul_inv] at h
  linarith [(div_le_one hF).mpr price]

#print axioms retained
#print axioms atom
#print axioms localLog
#print axioms aggregate
end SparseRequest
