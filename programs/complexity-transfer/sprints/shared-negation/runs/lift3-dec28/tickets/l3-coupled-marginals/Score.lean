import Mathlib.Data.Nat.Basic

namespace Coupled

/-- Integers of the actual NOT-input words in scores.md. Base includes both
routing bits and step includes any trailing zero padding. -/
def label (base step w h : ℕ) := base + step * (h / w)

theorem rank_one {w : ℕ} (hw : 2 ≤ w) (r : ℕ) :
    (1 + w * r) / w = r := by
  rw [Nat.add_mul_div_left _ _ (by omega : 0 < w), Nat.div_eq_of_lt (by omega), Nat.zero_add]

/-- A single permission deletion ties the top, while a batch of size w is
the largest word below it among all allowed selector weights. -/
theorem probe_and_batch {base step w h r : ℕ} (hw : 2 ≤ w) (hs : 0 < step)
    (weight : h = 1 + w * (r + 1)) :
    label base step w (h - 1) = label base step w h ∧
    label base step w (h - w) + step = label base step w h ∧
    label base step w (h - w) < label base step w h ∧
    ∀ a, label base step w a < label base step w (h - 1) →
      label base step w a ≤ label base step w (h - w) := by
  have top : h / w = r + 1 := weight ▸ rank_one hw _
  have probe : (h - 1) / w = r + 1 := by
    rw [weight, Nat.add_sub_cancel_left, Nat.mul_div_cancel_left _ (by omega)]
  have batch : (h - w) / w = r := by
    rw [show h - w = 1 + w * r by rw [Nat.mul_add, Nat.mul_one] at weight; omega]
    exact rank_one hw r
  simp only [label, top, probe, batch, Nat.mul_add, Nat.mul_one, Nat.add_assoc,
    true_and, Nat.add_lt_add_iff_left, Nat.add_le_add_iff_left]
  constructor
  · omega
  intro a below
  by_cases ha : a / w ≤ r
  · exact Nat.mul_le_mul_left step ha
  · have hle := Nat.mul_le_mul_left step (show r + 1 ≤ a / w by omega)
    rw [Nat.mul_add, Nat.mul_one] at hle
    omega

/-- An interval of length L has at most 1 + L/d points spaced by d.
The support bound is stated after multiplication to avoid rounding. -/
theorem prefix_spacing {base step lo length a b : ℕ}
    (first : lo ≤ base + step * a) (last : base + step * b < lo + length)
    (ord : a ≤ b) : step * (b - a) < length := by
  have le := Nat.mul_le_mul_left step ord
  rw [Nat.mul_sub]
  omega

#print axioms rank_one
#print axioms probe_and_batch
#print axioms prefix_spacing
end Coupled
