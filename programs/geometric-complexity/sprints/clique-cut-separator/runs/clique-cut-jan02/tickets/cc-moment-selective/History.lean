import Mathlib.Data.Real.Archimedean
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace ExactProfiles
open Finset

/-- The scalar value in a sufficiently exposed cell respects rounding. -/
theorem rounded (h : ℝ) (z : ℤ) (hz : h ≤ (z : ℝ)) :
    0 ≤ (z : ℝ) - (⌈h⌉ : ℤ) := by
  have hi := Int.ceil_le.mpr hz
  exact sub_nonneg.mpr (by exact_mod_cast hi)

/-- Cell weights are readings of squares after Boolean reduction. -/
theorem weight {W : Type} (P : W → ℝ) (mul : W → W → W)
    (deg : W → ℕ) (t : ℕ)
    (ps : ∀ w, deg w ≤ t → 0 ≤ P (mul w w))
    (dm : ∀ f g, deg (mul f g) ≤ deg f + deg g)
    (f b : W) (h : deg f + deg b ≤ t)
    (hid : mul b (mul f f) = mul (mul b f) (mul b f)) :
    0 ≤ P (mul b (mul f f)) := by
  rw [hid]
  exact ps _ ((dm _ _).trans (by omega))

/-- U indexes localized checks, possibly products. Test i uses a finite
    set of possible answers among C. At each such answer a member of A
    exposes the entire collapse of the queried expectation. Certificates
    may use every earlier check. The response function permits rounding. -/
theorem survives {A C U : Type} (n : ℕ) (cells : ℕ → Finset C)
    (value : ℕ → C → ℝ) (eval : ℕ → A → ℝ) (result : ℕ → C → ℝ)
    (threshold : ℕ → ℝ) (check : ℕ → A → U → ℝ)
    (uses : ℕ → U → Finset ℕ) (mass : ℕ → A → U → C → ℝ)
    (hExpose : ∀ i, i < n → ∀ c ∈ cells i, ∃ a, eval i a = value i c)
    (hBound : ∀ i, i < n → ∀ a, (∀ j, j < i → ∀ f, 0 ≤ check j a f) →
        threshold i ≤ eval i a)
    (hLocal : ∀ i, i < n → ∀ c ∈ cells i, threshold i ≤ value i c →
        0 ≤ result i c)
    (hUses : ∀ i, i < n → ∀ f, ∀ j ∈ uses i f, j ≤ i)
    (hMass : ∀ i, i < n → ∀ a f, ∀ c ∈ cells i, 0 ≤ mass i a f c)
    (hAgreement : ∀ i, i < n → ∀ f, ∀ j ∈ uses i f, ∀ c ∈ cells i,
       ∃ c' ∈ cells j, result j c = result j c')
    (hSum : ∀ i, i < n → ∀ a f, check i a f =
       ∑ c ∈ cells i, mass i a f c * ∏ j ∈ uses i f, result j c) :
    ∀ i, i < n → (∀ c ∈ cells i, 0 ≤ result i c) ∧
        ∀ a f, 0 ≤ check i a f := by
  intro i
  induction i using Nat.strong_induction_on with
  | h i ih =>
    intro hi
    have hc : ∀ c ∈ cells i, 0 ≤ result i c := by
      intro c h
      obtain ⟨a, ha⟩ := hExpose i hi c h
      apply hLocal i hi c h
      rw [← ha]
      exact hBound i hi a fun j hj => (ih j hj (lt_trans hj hi)).2 a
    refine ⟨hc, ?_⟩
    intro a f
    rw [hSum i hi a f]
    apply sum_nonneg
    intro c h
    apply mul_nonneg (hMass i hi a f c h)
    apply prod_nonneg
    intro j hj
    obtain ⟨c', hc', eq⟩ := hAgreement i hi f j hj c h
    rw [eq]
    rcases (hUses i hi f j hj).eq_or_lt with he|hl
    · subst j
      exact hc c' hc'
    · exact (ih j hl (lt_trans hl hi)).1 c' hc'

#print axioms rounded
#print axioms weight
#print axioms survives
end ExactProfiles
