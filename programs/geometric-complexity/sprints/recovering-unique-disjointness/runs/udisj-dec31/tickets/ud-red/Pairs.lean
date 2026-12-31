import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace UDisjPairs

/-- One diamond used in (3), after division by the two row scales. -/
theorem opposing (a b u v : ℝ) (ha : 1 ≤ a) (hb : 1 ≤ b)
    (h : |u| + |v| ≤ 1) :
    4 ≤ 4 * a * (1 - |u|) + 4 * b * (1 - |v|) := by
  have hu : 0 ≤ 1 - |u| := by linarith [abs_nonneg v]
  have hv : 0 ≤ 1 - |v| := by linarith [abs_nonneg u]
  linarith [mul_nonneg (sub_nonneg.mpr ha) hu, mul_nonneg (sub_nonneg.mpr hb) hv]

/-- Relaxing one comparator cannot lower its interactions with a third wire. -/
theorem cross (a b h l z : ℝ) (hs : a + b = h + l)
    (ha : a ≤ h) (hb : b ≤ h) :
    max a z + max b z ≤ max h z + max l z := by
  have hh := le_max_left h z
  have hl := le_max_left l z
  have hz := le_max_right h z
  have hw := le_max_right l z
  rcases le_total a z with az | za <;> rcases le_total b z with bz | zb
  · rw [max_eq_right az, max_eq_right bz]
    linarith
  · rw [max_eq_right az, max_eq_left zb]
    linarith
  · rw [max_eq_left za, max_eq_right bz]
    linarith
  · rw [max_eq_left za, max_eq_left zb]
    linarith

/-- For the two compared leaders, gain in the maximum pays loss in the minimum. -/
theorem gain (a b h l : ℝ) (hs : a + b = h + l)
    (ha : a ≤ h) (hb : b ≤ h) :
    max a b ≤ h ∧ h - max a b = min a b - l := by
  refine ⟨max_le ha hb, ?_⟩
  rcases le_total a b with ab | ba
  · rw [max_eq_right ab, min_eq_left ab]
    linarith
  · rw [max_eq_left ba, min_eq_right ba]
    linarith

/-- (8) and (9) imply the support bound (7), with neither a scale loss nor padding. -/
theorem bound (word peak budget before after trueSupport relaxed : ℝ)
    (charge : before - after ≤ relaxed - trueSupport)
    (balance : after ≤ budget)
    (star : word ≤ peak + before - budget) :
    word + trueSupport ≤ peak + relaxed := by linarith

/-- Truncating a common nonnegative ranking at a single threshold. -/
theorem split (x y t : ℝ) (h : y ≤ x) :
    min y t ≤ min x t ∧ y - min y t ≤ x - min x t ∧
    max x y = max (min x t) (min y t) + max (x - min x t) (y - min y t) := by
  have h1 := min_le_min_right t h
  have h2 : y - min y t ≤ x - min x t := by
    rcases le_total y t with a | a
    · rw [min_eq_left a]
      linarith [min_le_left x t]
    · rw [min_eq_right a, min_eq_right (a.trans h)]
      linarith
  refine ⟨h1, h2, ?_⟩
  rw [max_eq_left h, max_eq_left h1, max_eq_left h2]
  linarith

#print axioms opposing
#print axioms cross
#print axioms gain
#print axioms bound
#print axioms split

end UDisjPairs
