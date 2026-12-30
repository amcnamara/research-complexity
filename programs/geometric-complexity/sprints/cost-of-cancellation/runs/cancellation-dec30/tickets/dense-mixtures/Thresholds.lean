import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace DenseMixtures

/-- After removing inside vertices has bounded their totals, it suffices
that adding an outside pair cannot increase the objective. One outside
set is then wholly above the corresponding rounded threshold. -/
theorem outside {ι κ : Type*} (l : ι → ℝ) (r : κ → ℝ) (x : ι → κ → ℝ)
    (u v α : ℝ) (ha : 2 * α < 1)
    (hx : ∀ i j, 1 ≤ x i j)
    (h : ∀ i j, u + v + x i j ≤ l i + r j) :
    (∀ i, u + α < l i) ∨ (∀ j, v + α < r j) := by
  by_cases hleft : ∀ i, u + α < l i
  · exact Or.inl hleft
  rw [not_forall] at hleft
  obtain ⟨i, hi⟩ := hleft
  exact Or.inr fun j => by linarith [h i j, hx i j]

/-- Contribution of a single left label at length k. At its rounded
index h the true residual d must be clipped, even when exactly zero. -/
theorem prefixCharge (k h : ℕ) (w b α d : ℝ)
    (lo : (k : ℝ) ≤ w) (hi : w ≤ k + (1:ℝ)/8)
    (a : (1:ℝ)/8 ≤ α) (aa : α < 1)
    (lb : (h : ℝ) - 1 + α < b) (ub : b ≤ h + α)
    (heq : k = h → d = w - b) :
    max (w - b) 0 =
      if k < h then 0 else if k = h then max d 0 else d + (w - b - d) := by
  rcases lt_trichotomy k h with hk | hk | hk
  · have step : (k : ℝ) + 1 ≤ h := by exact_mod_cast hk
    rw [if_pos hk, max_eq_right (by linarith : w - b ≤ 0)]
  · rw [if_neg (not_lt.mpr hk.ge), if_pos hk, heq hk]
  · have step : (h : ℝ) + 1 ≤ k := by exact_mod_cast hk
    rw [if_neg (not_lt.mpr hk.le), if_neg hk.ne', max_eq_left (by linarith : 0 ≤ w - b)]
    linarith

#print axioms outside
#print axioms prefixCharge

end DenseMixtures
