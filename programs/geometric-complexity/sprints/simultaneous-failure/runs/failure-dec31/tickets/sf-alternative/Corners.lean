import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

/-! Local parts of the test for weighted order cones. Conditional
probabilities and the passage to the two lifts are separate hand arguments. -/
namespace OrderCorners
open Finset

/-- One conditional bit. The scalar c is the signed difference of
the two opposing cell masses, z their sum, M the mass cap. -/
theorem exp_credit (c z M : ℝ) (hm : 0 < M)
    (hz : z ≤ M) (hl : -z ≤ c) (hr : c ≤ z) :
    Real.exp ((2*c-z)/(8*M)) ≤ 1+c/(4*M) := by
  have hp : 0 < 4*M+c := by linarith
  have hq : 0 < 1+c/(4*M) := by
    rw [← div_self (show (4:ℝ)*M ≠ 0 by positivity), ← add_div]
    exact div_pos hp (by positivity)
  apply (Real.le_log_iff_exp_le hq).mp
  apply le_trans _ (Real.one_sub_inv_le_log_of_pos hq)
  have hrew : 1-(1+c/(4*M))⁻¹ = c/(4*M+c) := by
    rw [show (1 : ℝ)+c/(4*M) = (4*M+c)/(4*M) by field_simp]
    rw [inv_div]
    field_simp
  rw [hrew, div_le_div_iff₀ (by positivity) hp]
  have h0 : 0 ≤ z := by linarith
  nlinarith [mul_nonneg h0 (show 0 ≤ M-z by linarith),
    mul_nonneg h0 (show 0 ≤ z+c by linarith),
    mul_nonneg (show 0 ≤ z-c by linarith) (show 0 ≤ z+c by linarith)]

theorem fair_exp (c z M : ℝ) (hm : 0 < M)
    (hz : z ≤ M) (hl : -z ≤ c) (hr : c ≤ z) :
    (Real.exp ((2*c-z)/(8*M)) + Real.exp ((2*(-c)-z)/(8*M))) / 2 ≤ 1 := by
  have h₁ := exp_credit c z M hm hz hl hr
  have h₂ := exp_credit (-c) z M hm hz (by linarith) (by linarith)
  rw [neg_div] at h₂
  linarith

theorem tie_penalty (a b l : ℝ) (h : 0 < a+b-3*l) :
    l - (a+b) < -(a+b+l)/2 := by
  linarith

noncomputable def fourth : List ℝ → ℝ → ℝ
  | [], s => s^4
  | x :: r, s => (fourth r (s+x) + fourth r (s-x))/2

noncomputable def energy : List ℝ → ℝ
  | [] => 0
  | x :: r => x^2 + energy r

/-- The fourth moment of a Rademacher sum, with a fixed shift. -/
theorem fourth_est (r : List ℝ) (s : ℝ) :
    fourth r s ≤ s^4 + 6*s^2*energy r + 3*(energy r)^2 := by
  induction r generalizing s with
  | nil => simp [fourth, energy]
  | cons x r ih =>
    rw [fourth, energy]
    linarith [ih (s+x), ih (s-x), sq_nonneg (x^2)]

variable {Ω : Type}

theorem moment_product (S : Finset Ω) (f g : Ω → ℝ) (A B : ℝ)
    (ha : 0 ≤ A) (hb : 0 ≤ B)
    (hf : ∑ i ∈ S, f i ^ 2 ≤ 3*(S.card:ℝ)*A^2)
    (hg : ∑ i ∈ S, g i ^ 2 ≤ 3*(S.card:ℝ)*B^2) :
    ∑ i ∈ S, f i * g i ≤ 3*(S.card:ℝ)*A*B := by
  have h := (sum_mul_sq_le_sq_mul_sq S f g).trans
    (mul_le_mul hf hg (by positivity) (by positivity))
  have h₀ : 0 ≤ 3*(S.card:ℝ)*A*B := by positivity
  nlinarith

noncomputable def bank (r : List ((Ω → ℝ) × ℝ)) (i : Ω) : List ℝ :=
  r.map (fun x => x.1 i)

noncomputable def mass (r : List ((Ω → ℝ) × ℝ)) : ℝ := (r.map Prod.snd).sum

theorem mass_nonneg (r : List ((Ω → ℝ) × ℝ))
    (h : ∀ x ∈ r, 0 ≤ x.2) : 0 ≤ mass r := by
  induction r with
  | nil => simp [mass]
  | cons x r ih =>
    have h₁ := h x (by simp)
    have h₂ := ih (fun y hy => h y (by simp [hy]))
    simpa [mass] using add_nonneg h₁ h₂

/-- The same second bank of random signs can be used in every row. -/
theorem rows_est (S : Finset Ω) (r : List ((Ω → ℝ) × ℝ))
    (h : ∀ x ∈ r, 0 ≤ x.2 ∧ ∑ i ∈ S, (x.1 i)^4 ≤ 3*(S.card:ℝ)*x.2^2) :
    ∑ i ∈ S, (energy (bank r i))^2 ≤ 3*(S.card:ℝ)*(mass r)^2 := by
  induction r with
  | nil => simp [bank, energy, mass]
  | cons x r ih =>
    have hx := h x (by simp)
    have hr := ih (fun y hy => h y (by simp [hy]))
    have hn := mass_nonneg r (fun y hy => (h y (by simp [hy])).1)
    have hcross := moment_product S (fun i => (x.1 i)^2)
      (fun i => energy (bank r i)) x.2 (mass r) hx.1 hn
      (by simpa only [← pow_mul] using hx.2) hr
    have hv (i : Ω) : energy (bank (x::r) i)^2 =
        (x.1 i)^4 + (energy (bank r i))^2 + 2*((x.1 i)^2 * energy (bank r i)) := by
      simp only [bank, List.map_cons, energy]
      ring
    simp_rw [hv]
    rw [sum_add_distrib, sum_add_distrib, ← mul_sum,
        show mass (x::r) = x.2 + mass r by simp [mass]]
    linarith [hx.2]

theorem bipartite_fourth (S : Finset Ω) (r : List ((Ω → ℝ) × ℝ))
    (h : ∀ x ∈ r, 0 ≤ x.2 ∧ ∑ i ∈ S, (x.1 i)^4 ≤ 3*(S.card:ℝ)*x.2^2) :
    ∑ i ∈ S, fourth (bank r i) 0 ≤ 9*(S.card:ℝ)*(mass r)^2 := by
  calc
    _ ≤ ∑ i ∈ S, 3 * (energy (bank r i))^2 := by
      apply sum_le_sum
      intro i _
      simpa using fourth_est (bank r i) 0
    _ ≤ _ := by rw [← mul_sum]; linarith [rows_est S r h]

#print axioms exp_credit
#print axioms fair_exp
#print axioms tie_penalty
#print axioms fourth_est
#print axioms moment_product
#print axioms mass_nonneg
#print axioms rows_est
#print axioms bipartite_fourth
end OrderCorners
