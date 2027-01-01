import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixturePeel

theorem incompatible (costA costB mass : ℝ)
    (joint : 2 * mass ≤ costA + costB) (a : costA < mass) :
    mass ≤ costB := by linarith

theorem withdraw (weight error : ℝ) (hw : 0 ≤ weight) (he : 0 ≤ error) :
    max 0 (weight - error) ≤ weight :=
  max_le hw (by linarith)

theorem survives (weight error : ℝ) (hw : 0 < weight) (he : 0 < error) :
    0 < weight - max 0 (weight - error) := by
  exact sub_pos.mpr (max_lt hw (by linarith))

theorem complete (weight : ℝ) (hw : 0 ≤ weight) :
    max 0 (weight - 0) = weight := by rw [sub_zero, max_eq_right hw]

theorem exchanged (a x y : ℝ) (ord : y ≤ x) :
    max 0 (max 0 a - x + y) = max 0 (a - x + y) := by
  rcases le_total 0 a with h|h
  · rw [max_eq_right h]
  · rw [max_eq_left h, max_eq_left (show 0-x+y ≤ 0 by linarith),
        max_eq_left (show a-x+y ≤ 0 by linarith)]

theorem exchangeBound (c x y : ℝ) (hy : y ≤ x) :
    max 0 (c+x) - max 0 (c+y) ≤ x-y := by
  rcases le_total 0 (c+x) with h|h
  · rw [max_eq_right h]
    linarith [le_max_right (0 : ℝ) (c+y)]
  · rw [max_eq_left h]
    linarith [le_max_left (0 : ℝ) (c+y)]

theorem restore (a b x y L : ℝ)
    (h : 0 ≤ x-y) (bound : x-y ≤ L*|a-b|) :
    min (x-y) (L*max 0 (a-b)) = if b ≤ a then x-y else 0 := by
  split
  · rename_i ha
    have hp : 0 ≤ a-b := sub_nonneg.mpr ha
    rw [max_eq_right hp, min_eq_left]
    rwa [abs_of_nonneg hp] at bound
  · rename_i ha
    have hn : a-b ≤ 0 := by linarith
    rw [max_eq_left hn, mul_zero, min_eq_right h]

theorem lowerPair (u v z t : ℝ) (hz : 0 ≤ z) (h : u+v-t ≤ z)
    (eq : z = 0 ∨ z = u+v-t) : max 0 (u+v-t) = z := by
  rcases eq with e|e
  · exact le_antisymm (max_le hz h) (by rw [e]; exact le_max_left _ _)
  · exact le_antisymm (max_le hz h) (e ▸ le_max_right _ _)

end MixturePeel
