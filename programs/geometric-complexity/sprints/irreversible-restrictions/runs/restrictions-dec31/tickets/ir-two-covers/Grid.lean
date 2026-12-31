import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith

namespace Grid

/-- This is required of each available reading, including all hidden raw
and hinge coordinates. The alternating sum vanishes on every square. -/
def addGrid {I : Type*} (f : I → I → ℝ) : Prop :=
  ∀ i j, f i i + f j j = f i j + f j i

/-- The diagonal contacts alone force distinct positive leaves of any
single maximum, with arbitrary real coefficients. -/
theorem count {I J : Type*} [Fintype I] [Fintype J]
    (h : I → I → ℝ) (f : J → I → I → ℝ)
    (gap : ∀ i j, i ≠ j → h i j + h j i < h i i + h j j)
    (read : ∀ a, addGrid (f a))
    (below : ∀ a i j, f a i j ≤ h i j)
    (touch : ∀ i, ∃ a, f a i i = h i i) :
    Fintype.card I ≤ Fintype.card J := by
  choose a ha using touch
  apply Fintype.card_le_of_injective a
  intro i j eq
  by_contra ne
  have e := ha j
  rw [← eq] at e
  linarith [gap i j ne, read (a i) i j, below (a i) i j,
    below (a i) j i, ha i]

/-- The integer gap bound needed for the local formula.
Loss is the sum of the mismatch penalty and the two register values. -/
theorem gap (N a b p q penalty : ℤ)
    (small : |a - b| < N) (p0 : 0 ≤ p) (q0 : 0 ≤ q)
    (ok : (penalty = 0 ∧ a - b = p - q) ∨ N ≤ penalty) :
    |a - b| ≤ penalty + p + q ∧
    (penalty + p + q = |a - b| → penalty = 0 ∧
      p = max (a - b) 0 ∧ q = max (b - a) 0) := by
  rcases ok with ⟨zero, dif⟩ | big
  · rw [zero]
    rcases le_total a b with l | r
    · rw [abs_of_nonpos (sub_nonpos.mpr l), max_eq_right (sub_nonpos.mpr l),
          max_eq_left (sub_nonneg.mpr l)]
      exact ⟨by linarith, fun eq => ⟨rfl, by linarith, by linarith⟩⟩
    · rw [abs_of_nonneg (sub_nonneg.mpr r), max_eq_left (sub_nonneg.mpr r),
          max_eq_right (sub_nonpos.mpr r)]
      exact ⟨by linarith, fun eq => ⟨rfl, by linarith, by linarith⟩⟩
  · exact ⟨by linarith, fun eq => by exfalso; linarith⟩

/-- Clamp a local formula to a valid band around the clipped-input result.
At zero radius the local formula is completely arbitrary. -/
theorem splice (target clipped radius localValue : ℝ)
    (nonneg : 0 ≤ radius) (band : |target - clipped| ≤ radius)
    (correct : 0 < radius → localValue = target) :
    max (clipped - radius) (min localValue (clipped + radius)) = target := by
  obtain ⟨left, right⟩ := abs_le.mp band
  rcases nonneg.eq_or_lt with h | h
  · have e : clipped = target := by linarith
    rw [← h, sub_zero, add_zero, max_eq_left (min_le_right _ _), e]
  · rw [correct h, min_eq_left (by linarith : target ≤ clipped + radius),
        max_eq_right (by linarith : clipped - radius ≤ target)]

#print axioms count
#print axioms gap
#print axioms splice
end Grid
