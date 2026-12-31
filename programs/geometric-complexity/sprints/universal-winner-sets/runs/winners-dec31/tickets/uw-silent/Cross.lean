import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Scores after subtracting the common B guard, in units of M η ‖p‖∞. -/
namespace Cross
open Finset

theorem large (z l h c f g o : ℝ)
    (hz : -(1/2) ≤ z) (hl : -(1/32) ≤ l)
    (hc : l + z ≤ h) (hf : l + (z/2+1/4) ≤ h)
    (hg : l + (z/4+1/4) ≤ h)
    (nn : 0 ≤ c ∧ 0 ≤ f ∧ 0 ≤ g ∧ 0 ≤ o) (total : c+f+g+o = 1) :
    c*(l+z) + f*(l+(z/2+1/4)) + g*(l+(z/4+1/4)) + o*(1/32) ≤ h-o/16 := by
  rcases nn with ⟨h₁,h₂,h₃,h₄⟩
  have ho : 1/32 + 1/16 ≤ h := by linarith
  linarith only [mul_le_mul_of_nonneg_left hc h₁, mul_le_mul_of_nonneg_left hf h₂,
    mul_le_mul_of_nonneg_left hg h₃, mul_le_mul_of_nonneg_left ho h₄,
    congrArg (fun x => x * h) total]

theorem small (z l h c f g o r : ℝ)
    (hz : z ≤ -(1/2)) (hg : l + (z/4+1/4) ≤ h) (hr : r ≤ h)
    (nn : 0 ≤ c ∧ 0 ≤ f ∧ 0 ≤ g ∧ 0 ≤ o) (total : c+f+g+o = 1) :
    c*(l+z) + f*(l+(z/2+1/4)) + g*(l+(z/4+1/4)) + o*r + (c+f)/16 ≤
    h - (c+f)/16 := by
  rcases nn with ⟨h₁,h₂,h₃,h₄⟩
  have hc : l+z+1/8 ≤ h := by linarith
  have hf : l+(z/2+1/4)+1/8 ≤ h := by linarith
  linarith only [mul_le_mul_of_nonneg_left hc h₁, mul_le_mul_of_nonneg_left hf h₂,
    mul_le_mul_of_nonneg_left hg h₃, mul_le_mul_of_nonneg_left hr h₄,
    congrArg (fun x => x * h) total]

theorem core_loses (z l h : ℝ) (hz : z ≤ 0) (hg : l + (z/4+1/4) ≤ h) :
    1/4 ≤ h - (l + z) := by linarith

/-- The witness may vary with the price, but never with the multiplier. -/
theorem strict {I : Type*} [Fintype I] (w s : I → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hs : ∀ i, 0 < s i)
    (optimal : (∑ i, w i * s i) ≤ 0) : ∀ i, w i = 0 := by
  have hn (i : I) (_ : i ∈ (univ : Finset I)) := mul_nonneg (hw i) (hs i).le
  have eq := le_antisymm optimal (sum_nonneg hn)
  intro i
  exact (mul_eq_zero.mp ((sum_eq_zero_iff_of_nonneg hn).mp eq i
    (mem_univ i))).resolve_right (hs i).ne'

/-- Uniform relative bound for arbitrary choices at either endpoint. -/
theorem relative {I : Type*} [Fintype I] (w s : I → ℝ)
    (L B scale ρ gap : ℝ) (hw : ∀ i, 0 ≤ w i) (hs : ∀ i, s i ≤ B)
    (hb : 0 ≤ B) (hr : 0 ≤ ρ) (hn : 0 ≤ scale)
    (bound : (∑ i, w i) ≤ L * scale)
    (choose : L * B ≤ ρ / 4) (loss : scale / 4 ≤ gap) :
    (∑ i, w i * s i) ≤ ρ * gap := by
  calc
    _ ≤ ∑ i, w i * B := sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hs i) (hw i)
    _ = (∑ i, w i) * B := by rw [sum_mul]
    _ ≤ (L * scale) * B := mul_le_mul_of_nonneg_right bound hb
    _ = (L * B) * scale := by ring
    _ ≤ (ρ / 4) * scale := mul_le_mul_of_nonneg_right choose hn
    _ = ρ * (scale / 4) := by ring
    _ ≤ ρ * gap := mul_le_mul_of_nonneg_left loss hr

#print axioms large
#print axioms small
#print axioms core_loses
#print axioms strict
#print axioms relative
end Cross

namespace Cross

/-- On one lift, every position in both surviving lists pays in a
    comparison anchored at every tested price. The choice on each
    axis is fixed before the anchor is supplied. -/
theorem all_anchors {W P I : Type*} (embed : W → P)
    (slack : W → I → ℝ) (dual : P → I → ℝ)
    (complete : ∀ w i, 0 < slack w i ∨ 0 < dual (embed w) i)
    (i : I) (strict_at : ∃ v, 0 < slack v i) (used : ∃ p, 0 < dual p i) :
    ∃ v p, ∀ w, 0 < dual (embed w) i * slack v i ∨
                    0 < dual p i * slack w i := by
  obtain ⟨v, hv⟩ := strict_at
  obtain ⟨p, hp⟩ := used
  refine ⟨v, p, fun w => ?_⟩
  rcases complete w i with h | h
  · exact Or.inr (mul_pos hp h)
  · exact Or.inl (mul_pos h hv)

/-- Any point satisfying the reduced equations and remaining rows
    passes the old certificates on the full price family. -/
theorem preserve {I : Type*} [Fintype I]
    (s u : I → ℝ) (tight used : I → Prop) (nonneg : ∀ i, 0 ≤ u i)
    (eqs : ∀ i, tight i → s i = 0)
    (keep : ∀ i, ¬tight i → used i → 0 ≤ s i)
    (seen : ∀ i, 0 < u i → used i) (loss : ℝ)
    (identity : loss = ∑ i, u i * s i) : 0 ≤ loss := by
  rw [identity]
  apply Finset.sum_nonneg
  intro i _
  by_cases h : tight i
  · simp [eqs i h]
  rcases (nonneg i).eq_or_lt with he | hp
  · simp [← he]
  exact mul_nonneg hp.le (keep i h (seen i hp))

#print axioms all_anchors
#print axioms preserve
end Cross
