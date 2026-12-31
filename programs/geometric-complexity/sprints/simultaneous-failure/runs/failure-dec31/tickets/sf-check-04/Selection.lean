import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! At a fixed time, each parent subspace is the sum of two possible
children. Draw one child per pair independently with fair bits. Bound the
moment of the count escaping the final span, allowing arbitrary overlaps. -/

namespace ResidualCheck
open Module
open scoped Classical
noncomputable section

variable {V : Type*} [AddCommGroup V] [Module ℝ V]
local notation "Sp" => Submodule ℝ V

def escapes (W : Sp) : List (Sp × Sp) → ℕ
  | [] => 0
  | (A,B) :: rest => (if A ⊔ B ≤ W then 0 else 1) + escapes W rest

def mean : List (Sp × Sp) → Sp → (Sp → ℝ) → ℝ
  | [], W, f => f W
  | (A,B) :: rest, W, f => (mean rest (W ⊔ A) f + mean rest (W ⊔ B) f) / 2

variable [FiniteDimensional ℝ V]

private theorem branch (W A B : Sp) :
    let u : ℝ := if A ⊔ B ≤ W then 1 else 4/3
    let w := finrank ℝ W
    let a := finrank ℝ (W ⊔ A : Sp)
    let b := finrank ℝ (W ⊔ B : Sp)
    (u * 2^w / 2^a + u * 2^w / 2^b) / 2 ≤ 1 := by
  dsimp only
  have lo (X : Sp) : (2:ℝ)^(finrank ℝ W) ≤ 2^(finrank ℝ (W ⊔ X : Sp)) :=
    pow_le_pow_right₀ (by norm_num) (Submodule.finrank_mono le_sup_left)
  have hi (X : Sp) (hx : ¬ X ≤ W) :
      (2:ℝ)^(finrank ℝ W) * 2 ≤ 2^(finrank ℝ (W ⊔ X : Sp)) := by
    rw [← pow_succ]
    exact pow_le_pow_right₀ (by norm_num)
      (Submodule.finrank_lt_finrank_of_lt (left_lt_sup.mpr hx))
  by_cases hab : A ⊔ B ≤ W
  · rw [if_pos hab, one_mul]
    linarith only [(div_le_one (by positivity : 0 < (2:ℝ)^(finrank ℝ (W ⊔ A : Sp)))).mpr (lo A),
      (div_le_one (by positivity : 0 < (2:ℝ)^(finrank ℝ (W ⊔ B : Sp)))).mpr (lo B)]
  · rw [if_neg hab]
    have weak (X : Sp) :
        (4:ℝ)/3 * 2^(finrank ℝ W) / 2^(finrank ℝ (W ⊔ X : Sp)) ≤ 4/3 := by
      apply (div_le_iff₀ (by positivity)).mpr
      linarith only [lo X]
    have strong (X : Sp) (hx : ¬X ≤ W) :
        (4:ℝ)/3 * 2^(finrank ℝ W) / 2^(finrank ℝ (W ⊔ X : Sp)) ≤ 2/3 := by
      apply (div_le_iff₀ (by positivity)).mpr
      linarith only [hi X hx]
    by_cases ha : A ≤ W
    · have hb : ¬B ≤ W := fun h => hab (sup_le ha h)
      linarith only [weak A, strong B hb]
    · linarith only [strong A ha, weak B]

private theorem dominated (pairs : List (Sp × Sp)) (W : Sp)
    (x : ℝ) (hx : 0 ≤ x) (f : Sp → ℝ)
    (hf : ∀ Q, W ≤ Q → f Q ≤ x * (4/3:ℝ)^(escapes Q pairs) / 2^(finrank ℝ Q)) :
    mean pairs W f ≤ x / 2^(finrank ℝ W) := by
  induction pairs generalizing W x with
  | nil => simpa [mean, escapes] using hf W le_rfl
  | cons ab rest ih =>
    obtain ⟨A,B⟩ := ab
    let u : ℝ := if A ⊔ B ≤ W then 1 else 4/3
    have hu : 0 ≤ u := by unfold u; split <;> norm_num
    have down (X : Sp) :
        mean rest (W ⊔ X) f ≤ (x*u) / 2^(finrank ℝ (W ⊔ X : Sp)) := by
      apply ih _ _ (mul_nonneg hx hu)
      intro Q hQ
      have wq : W ≤ Q := le_sup_left.trans hQ
      apply (hf Q wq).trans
      rw [escapes, pow_add, ← mul_assoc]
      have a : (4/3:ℝ)^(if A ⊔ B ≤ Q then (0:ℕ) else 1) ≤ u := by
        unfold u
        by_cases h : A ⊔ B ≤ W
        · rw [if_pos h, if_pos (h.trans wq), pow_zero]
        · rw [if_neg h]
          split <;> norm_num
      exact div_le_div_of_nonneg_right
        (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left a hx) (by positivity))
        (by positivity)
    rw [mean]
    apply le_trans (div_le_div_of_nonneg_right (add_le_add (down A) (down B)) (by norm_num))
    have h := mul_le_mul_of_nonneg_left (branch W A B) (show 0 ≤ x / 2^(finrank ℝ W) by positivity)
    rw [mul_one] at h
    apply le_trans _ h
    unfold u
    apply le_of_eq
    generalize (if A ⊔ B ≤ W then (1:ℝ) else 4/3) = v
    field_simp
    ring

/-- An exact finite average for any fixed set of labels and fixed prefix. -/
theorem one_time (pairs : List (Sp × Sp)) :
    mean pairs ⊥ (fun Q => (4/3:ℝ)^(escapes Q pairs)) ≤ 2^(finrank ℝ V) := by
  have h := dominated pairs ⊥ ((2:ℝ)^(finrank ℝ V)) (by positivity)
    (fun Q => (4/3:ℝ)^(escapes Q pairs))
  rw [finrank_bot, pow_zero, div_one] at h
  apply h
  intro Q _
  apply (le_div_iff₀ (by positivity)).mpr
  rw [mul_comm]
  exact mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) (Submodule.finrank_le Q))
    (by positivity)

#print axioms ResidualCheck.one_time

end
end ResidualCheck
