import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! The mixed induction for depth.md. The slice, polynomial operations and family
    are abstract. The reserve implication is the separate estimate in stability.md. -/
namespace ConditionalDepth

/-- Recover a weak inequality when a reweighting has zero total mass. -/
theorem limitAtZero (x y : ℝ) (h : ∀ ε : ℝ, 0 < ε → 0 ≤ x + ε*y) :
    0 ≤ x := by
  by_contra! hx
  by_cases hy : 0 < y
  · have hε : 0 < (-x / 2) / y := div_pos (by linarith) hy
    have h' := h _ hε
    rw [div_mul_cancel₀ _ hy.ne'] at h'
    linarith
  · linarith [h 1 one_pos]

/-- W represents polynomials, A indexes the signed readings. The inequality at node
    i is q i, tested with multipliers through degree scale i. A parent may be any
    earlier node. 'base' denotes the homogeneous slice before these tests. -/
theorem survival {A W : Type} (n d t : ℕ) (one : W) (deg : W → ℕ)
    (mul loc : W → W → W) (read : A → W → W → ℝ)
    (base : (W → ℝ) → Prop) (q : ℕ → W) (scale cost : ℕ → ℕ)
    (edge : ℕ → ℕ → Prop) (reserve : ℕ → Prop)
    (hOne : deg one = 0)
    (hMul : ∀ f u, deg (mul f u) ≤ deg f + deg u)
    (hLoc : ∀ a f u v, read a f (loc u v) = read a (mul f u) v)
    (hBase : ∀ a f, deg f + d ≤ t → ∀ ε : ℝ, 0 < ε →
      base (fun v => read a f v + ε * read a one v) ∧
      0 < read a f one + ε * read a one one)
    (hOrder : ∀ i, i < n → ∀ j, edge i j → j < i)
    (hBudget : ∀ i, i < n → cost i + d ≤ t)
    (hScale : ∀ i, i < n → reserve i → scale i + 1 ≤ d)
    (hPay : ∀ i, i < n → ¬reserve i → scale i ≤ cost i ∧
      ∀ j, edge i j → scale i + cost j ≤ cost i)
    (hExact : ∀ i, i < n → ¬reserve i → ∀ T : W → ℝ, base T → 0 < T one →
      (∀ j, edge i j → ∀ v, deg v ≤ scale j → 0 ≤ T (loc v (q j))) →
      0 ≤ T (q i))
    (hReserve : ∀ i, i < n → reserve i →
      (∀ a j, edge i j → ∀ v, deg v ≤ scale j → 0 ≤ read a one (loc v (q j))) →
      ∀ a w, deg w < t → 0 ≤ read a w (q i)) :
    ∀ i, i < n → ∀ a f, deg f + d + cost i ≤ t →
      ∀ u, deg u ≤ scale i → 0 ≤ read a f (loc u (q i)) := by
  intro i
  induction i using Nat.strong_induction_on with
  | h i ih =>
    intro hi a f hf u hu
    have hm := hMul f u
    have parent := fun j (e : edge i j) =>
      ih j (hOrder i hi j e) (lt_trans (hOrder i hi j e) hi)
    have root : ∀ b j, edge i j → ∀ v, deg v ≤ scale j →
        0 ≤ read b one (loc v (q j)) := by
      intro b j e
      have := hBudget j (lt_trans (hOrder i hi j e) hi)
      exact parent j e b one (by omega)
    rw [hLoc]
    by_cases hr : reserve i
    · have := hScale i hi hr
      exact hReserve i hi hr root a (mul f u) (by omega)
    · obtain ⟨hs, hp⟩ := hPay i hi hr
      apply limitAtZero _ (read a one (q i))
      intro ε hε
      obtain ⟨hb, hmass⟩ := hBase a (mul f u) (by omega) ε hε
      apply hExact i hi hr _ hb hmass
      intro j e v hv
      have := hp j e
      exact add_nonneg (parent j e a (mul f u) (by omega) v hv)
        (mul_nonneg hε.le (root a j e v hv))

#print axioms limitAtZero
#print axioms survival
end ConditionalDepth
