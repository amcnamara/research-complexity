import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace ConditionalTransport
open Finset

/-- Convert an excess at a normalized price to the budget at full scale. -/
theorem rescale (D c P γ ρ K T : ℝ) (hp : 0 < D)
    (h : T / D - K / D ≤ γ * ρ / (128*c^3*P*D^2)) :
    T - K ≤ γ * (ρ / (128*c^3*P*D)) := by
  rw [← sub_div, div_le_iff₀ hp] at h
  apply h.trans
  rw [sq, ← mul_assoc (128*c^3*P), ← div_div, div_mul_cancel₀ _ hp.ne']
  exact mul_div_assoc _ _ _ |>.le

/-- Transfer two nonnegative column costs through a signed reading. -/
theorem signed {I : Type*} [Fintype I] (f x y u : I → ℝ) (M ε : ℝ)
    (fm : ∀ i, 0 ≤ f i) (xm : ∀ i, 0 ≤ x i) (ym : ∀ i, 0 ≤ y i)
    (mp : 0 ≤ M) (control : ∀ i, |u i| ≤ M * f i)
    (costX : ∑ i, f i*x i ≤ ε) (costY : ∑ i, f i*y i ≤ ε) :
    |∑ i, u i * (x i-y i)| ≤ M*(ε+ε) := by
  calc
    _ ≤ ∑ i, |u i * (x i-y i)| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ i, M*(f i*x i + f i*y i) := by
      apply sum_le_sum
      intro i _
      have h := abs_sub (x i) (y i)
      rw [abs_of_nonneg (xm i), abs_of_nonneg (ym i)] at h
      rw [abs_mul, ← mul_add, ← mul_assoc]
      exact mul_le_mul (control i) h (abs_nonneg _) (mul_nonneg mp (fm i))
    _ ≤ _ := by
      rw [← mul_sum, sum_add_distrib]
      exact mul_le_mul_of_nonneg_left (add_le_add costX costY) mp

/-- The same width estimate uses γ = 1 for R and the weight of
one summand for T. The d rows are combined by one inverse row. -/
theorem width {I : Type*} [Fintype I] {d : ℕ} (c P D γ ρ t : ℝ)
    (hc : 1 ≤ c) (hp : 0 < P) (hd : 0 < D) (hg : 0 < γ)
    (hr : 0 ≤ ρ) (ht : 1 ≤ t) (dim : (d : ℝ) ≤ t)
    (f x y : I → ℝ) (u : Fin d → I → ℝ) (coef W : Fin d → ℝ)
    (fm : ∀ i, 0 ≤ f i) (xm : ∀ i, 0 ≤ x i) (ym : ∀ i, 0 ≤ y i)
    (control : ∀ j i, |u j i| ≤ (16*c^2*t*P*D) * f i)
    (costX : ∑ i, f i*x i ≤ γ*(ρ/(128*c^3*P*D)))
    (costY : ∑ i, f i*y i ≤ γ*(ρ/(128*c^3*P*D)))
    (cross : ∀ j, γ * W j = ∑ i, u j i * (x i-y i)) (inv : ∀ j, |coef j| ≤ 4) :
    |∑ j, coef j * W j| ≤ ρ * t^3 := by
  have cp : 0 < c := by linarith
  have tp : 0 < t := by linarith
  have bound (j) : |W j| ≤ ρ*t/(4*c) := by
    have use := signed f x y (u j) _ _ fm xm ym (by positivity) (control j) costX costY
    rw [← cross j, abs_mul, abs_of_pos hg] at use
    refine le_of_mul_le_mul_left ?_ hg
    apply use.trans
    apply le_of_eq
    field_simp
    ring
  calc
    _ ≤ ∑ j, |coef j * W j| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ _j : Fin d, 4 * (ρ*t/(4*c)) := by
      apply sum_le_sum
      intro j _
      rw [abs_mul]
      exact mul_le_mul (inv j) (bound j) (abs_nonneg _) (by norm_num)
    _ = d*(4*(ρ*t/(4*c))) := by simp
    _ ≤ t*(4*(ρ*t/(4*c))) := mul_le_mul_of_nonneg_right dim (by positivity)
    _ = ρ*t^2/c := by field_simp; ring
    _ ≤ ρ*t^2 := div_le_self (by positivity) hc
    _ ≤ _ := by
      have h := mul_le_mul_of_nonneg_left ht (show 0 ≤ ρ*t^2 by positivity)
      linarith only [h]

/-- v is the fixed bank value divided by D. The approximation errors
in the selector and the leading coordinate are bounded separately. -/
theorem entry (a a' r r' β β' D v ξ : ℝ)
    (unit : |v| ≤ 1) (ha : |r-a| ≤ ξ) (ha' : |r'-a'| ≤ ξ)
    (hb : |β-D| ≤ ξ) (hb' : |β'-D| ≤ ξ) :
    |((r-β*v) - (r'-β'*v)) - (a-a')| ≤ 4*ξ := by
  have h (x : ℝ) (bound : |x-D| ≤ ξ) : |(x-D)*v| ≤ ξ := by
    rw [abs_mul]
    exact (mul_le_of_le_one_right (abs_nonneg _) unit).trans bound
  rw [show (r-β*v) - (r'-β'*v) - (a-a') =
    ((r-a) - (β-D)*v) - ((r'-a') - (β'-D)*v) by ring]
  apply (abs_sub _ _).trans
  linarith only [ha, ha', h β hb, h β' hb',
    abs_sub (r-a) ((β-D)*v), abs_sub (r'-a') ((β'-D)*v)]

#print axioms entry
#print axioms rescale
#print axioms signed
#print axioms width
end ConditionalTransport
