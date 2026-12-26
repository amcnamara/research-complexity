import Mathlib.Data.Real.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith

namespace ForestTest

/-- Reciprocal of the conditional incidence ratio for d+1 missing leaves.
    Index n counts the factors in the product preceding the last addend. -/
noncomputable def prod (p : ℕ → ℝ) : ℕ → ℝ
  | 0 => 1
  | n+1 => prod p n / (1-p n)

theorem enclose (p : ℕ → ℝ) (n : ℕ)
    (bounds : ∀ i < n, (498:ℝ)/1000 ≤ p i ∧ p i ≤ 502/1000) :
    ((1000:ℝ)/502)^n ≤ prod p n ∧ prod p n ≤ ((1000:ℝ)/498)^n := by
  induction n with
  | zero => simp [prod]
  | succ n ih =>
    obtain ⟨hl,hu⟩ := bounds n (by omega)
    obtain ⟨il,iu⟩ := ih (fun i hi => bounds i (by omega))
    have pos : 0 < 1-p n := by linarith
    rw [prod, pow_succ, pow_succ]
    constructor
    · apply (le_div_iff₀ pos).mpr
      apply le_trans _ il
      rw [mul_assoc]
      have aux : 1000 / 502 * (1-p n) ≤ 1 := by linarith
      exact mul_le_of_le_one_right (by positivity) aux
    · apply (div_le_iff₀ pos).mpr
      apply le_trans iu
      rw [mul_assoc]
      have aux : 1 ≤ 1000 / 498 * (1-p n) := by linarith
      exact le_mul_of_one_le_right (by positivity) aux

theorem boundary (p : ℕ → ℝ) (n : ℕ)
    (bounds : ∀ i ≤ n, (498:ℝ)/1000 ≤ p i ∧ p i ≤ 502/1000) :
    1 < prod p n + p n ∧ (prod p n + p n ≤ 16 ↔ n ≤ 3) := by
  obtain ⟨hl,hu⟩ := bounds n le_rfl
  obtain ⟨il,iu⟩ := enclose p n (fun i hi => bounds i hi.le)
  constructor
  · have h : 1 ≤ ((1000:ℝ)/502)^n := one_le_pow₀ (by norm_num)
    linarith
  constructor
  · intro small
    by_contra above
    have h : ((1000:ℝ)/502)^4 ≤ ((1000:ℝ)/502)^n :=
      pow_le_pow_right₀ (by norm_num) (by omega)
    linarith
  · intro below
    have h : ((1000:ℝ)/498)^n ≤ ((1000:ℝ)/498)^3 :=
      pow_le_pow_right₀ (by norm_num) below
    linarith

#print axioms enclose
#print axioms boundary
end ForestTest
