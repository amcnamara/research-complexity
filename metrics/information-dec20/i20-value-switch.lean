import Mathlib.Data.Finset.Max
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace ValueSwitch
open Finset

/-- After lifting arcs through a common point, every compatible path
lies in all length-K integer intervals with these distinct starts. -/
theorem arcBound (K : ℕ) (starts paths : Finset ℕ) (pos : starts.Nonempty)
    (compatible : ∀ a ∈ starts, ∀ p ∈ paths, a ≤ p ∧ p < a + K)
    (bounded : starts.card ≤ K) : starts.card + paths.card ≤ K + 1 := by
  let lo := starts.min' pos
  let hi := starts.max' pos
  have left : starts ⊆ Icc lo hi := by
    intro a ha
    exact mem_Icc.mpr ⟨min'_le _ _ ha, le_max' _ _ ha⟩
  have right : paths ⊆ Ico hi (lo + K) := by
    intro p hp
    exact mem_Ico.mpr ⟨(compatible hi (max'_mem starts pos) p hp).1,
      (compatible lo (min'_mem starts pos) p hp).2⟩
  have h := card_le_card left
  have g := card_le_card right
  rw [Nat.card_Icc] at h
  rw [Nat.card_Ico] at g
  have hp := Finset.card_pos.mpr pos
  dsimp [lo, hi] at h g
  omega

/-- Independently redrawing labels across a random cut gives
strict loss when two cheap projections can fall on opposite sides. -/
theorem cutBound (h p : ℝ) (hh : 0 < h) (hs : h < 1) (hp : 0 < p) :
    (1-p)*h + p*(h*h) < h := by
  have hdrop := mul_pos (mul_pos hp hh) (sub_pos.mpr hs)
  linarith

#print axioms arcBound
#print axioms cutBound
end ValueSwitch
