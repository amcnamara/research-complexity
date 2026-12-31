import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Select each member of a finite list of subspaces with probability 2/3.
Count the remaining dimensions at the FINAL sum, truncating each at a cap.
This permits arbitrary overlaps, including repeated subspaces. -/

namespace TwoHits

open Module
variable {V : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]
local notation "Sp" => Submodule ℝ V

noncomputable def gain (P W : Sp) : ℕ := finrank ℝ (P ⊔ W : Sp) - finrank ℝ P

theorem gain_anti {P Q : Sp} (h : P ≤ Q) (W : Sp) : gain Q W ≤ gain P W := by
  have h₁ := Submodule.finrank_sup_add_finrank_inf_eq P W
  have h₂ := Submodule.finrank_sup_add_finrank_inf_eq Q W
  have h₃ := Submodule.finrank_mono (inf_le_inf_right W h)
  unfold gain
  omega

omit [FiniteDimensional ℝ V] in
theorem contained {P W : Sp} (hw : W ≤ P) : gain P W = 0 := by
  unfold gain
  rw [sup_eq_left.mpr hw, Nat.sub_self]

theorem at_one (P W : Sp) :
    min 1 (gain P W) = 0 ↔ W ≤ P := by
  constructor
  · intro hz
    by_contra hn
    have h := Submodule.finrank_lt_finrank_of_lt (left_lt_sup.mpr hn)
    unfold gain at hz
    omega
  · intro hw
    simp [contained hw]

noncomputable def residual (cap : ℕ) (P : Sp) : List Sp → ℕ
  | [] => 0
  | W :: ws => min cap (gain P W) + residual cap P ws

/-- Average of a statistic of the final sum. The initial subspace is P. -/
noncomputable def avg : List Sp → Sp → (Sp → ℝ) → ℝ
  | [], P, f => f P
  | W :: ws, P, f => (avg ws P f + 2 * avg ws (P ⊔ W) f) / 3

private theorem scalar {r x : ℝ} {a D δ : ℕ} (hx : 0 ≤ x) (hr : 1 ≤ r)
    (hcap : r ^ a ≤ 2) (hD : a + δ ≤ D) :
    (x * r ^ a * r ^ D + 2 * (x * r ^ δ)) / 3 ≤ x * r ^ D := by
  have hlo := one_le_pow₀ hr (n := a)
  have h : 2 ≤ (3 - r ^ a) * r ^ a := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hcap) (sub_nonneg.mpr hlo)]
  have h' := pow_le_pow_right₀ hr hD
  rw [pow_add] at h'
  have ht : 2 * r ^ δ ≤ (3 - r ^ a) * r ^ D := by
    apply le_trans (mul_le_mul_of_nonneg_right h (pow_nonneg (by linarith) δ))
    rw [mul_assoc]
    exact mul_le_mul_of_nonneg_left h' (by linarith)
  linarith [mul_le_mul_of_nonneg_left ht hx]

private theorem upper (ws : List Sp) (P U : Sp) (hP : P ≤ U)
    (hw : ∀ W ∈ ws, W ≤ U) (f : Sp → ℝ) (cap : ℕ) (r : ℝ)
    (hr : 1 ≤ r) (hc : r ^ cap ≤ 2) (x : ℝ) (hx : 0 ≤ x)
    (hf : ∀ Q, P ≤ Q → f Q ≤ x * r ^ residual cap Q ws) :
    avg ws P f ≤ x * r ^ (finrank ℝ U - finrank ℝ P) := by
  induction ws generalizing P x with
  | nil =>
    have h := hf P le_rfl
    simp only [residual, pow_zero, mul_one] at h
    exact h.trans (le_mul_of_one_le_right hx (one_le_pow₀ hr))
  | cons W ws ih =>
    let a := min cap (gain P W)
    have ht : ∀ Z ∈ ws, Z ≤ U := fun Z hz => hw Z (List.mem_cons_of_mem _ hz)
    have hub := sup_le hP (hw W (List.mem_cons_self ..))
    have hr0 : 0 ≤ r := by linarith
    have h0 : avg ws P f ≤ x * r ^ a * r ^ (finrank ℝ U - finrank ℝ P) := by
      apply ih P hP ht _ (mul_nonneg hx (pow_nonneg hr0 _))
      intro Q hQ
      refine (hf Q hQ).trans ?_
      rw [residual, pow_add, ← mul_assoc]
      have hle : min cap (gain Q W) ≤ a := min_le_min_left _ (gain_anti hQ W)
      exact mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hr hle) hx) (pow_nonneg hr0 _)
    have h1 : avg ws (P ⊔ W) f ≤ x * r ^ (finrank ℝ U - finrank ℝ (P ⊔ W : Sp)) := by
      apply ih _ hub ht x hx
      intro Q hQ
      have wq : W ≤ Q := le_sup_right.trans hQ
      simpa only [residual, contained wq, Nat.min_zero,
        zero_add] using hf Q (le_sup_left.trans hQ)
    have ha : r ^ a ≤ 2 := (pow_le_pow_right₀ hr (min_le_left cap (gain P W))).trans hc
    have hd : a + (finrank ℝ U - finrank ℝ (P ⊔ W : Sp)) ≤ finrank ℝ U - finrank ℝ P := by
      have h₂ := Submodule.finrank_mono hub
      have h₃ := Submodule.finrank_mono (show P ≤ P ⊔ W from le_sup_left)
      unfold a gain
      omega
    rw [avg]
    exact le_trans (by linarith only [h0, h1]) (scalar hx hr ha hd)

/-- The exponential moment costs only the dimension available above P.
Use cap m and r = (3/2)^(1/m) for left spaces, then cap 1 and r = 3/2
for the individual edges, in the sum of P and the incident spaces. -/
theorem final_residual (ws : List Sp) (P U : Sp) (hP : P ≤ U)
    (hw : ∀ W ∈ ws, W ≤ U) (cap : ℕ) (r : ℝ) (hr : 1 ≤ r) (hc : r ^ cap ≤ 2) :
    avg ws P (fun Q => r ^ residual cap Q ws) ≤ r ^ (finrank ℝ U - finrank ℝ P) := by
  simpa using upper ws P U hP hw (fun Q => r ^ residual cap Q ws) cap r hr hc
    1 zero_le_one (fun _ _ => by simp)

#print axioms TwoHits.at_one
#print axioms TwoHits.final_residual

end TwoHits
