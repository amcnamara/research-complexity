import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace DyadicPilot

def mass (p a : ℝ) : ℝ := min a (max 0 (p-a))

theorem split (p a : ℝ) (ha : 0 ≤ a) :
    mass p a = max 0 (p-a) - max 0 (p-2*a) := by
  unfold mass
  rcases le_total p a with h | h
  · rw [max_eq_left (by linarith : p-a ≤ 0),
        max_eq_left (by linarith : p-2*a ≤ 0), min_eq_right ha]
    linarith
  rw [max_eq_right (by linarith : 0 ≤ p-a)]
  rcases le_total p (2*a) with h' | h'
  · rw [min_eq_right (by linarith : p-a ≤ a),
        max_eq_left (by linarith : p-2*a ≤ 0)]
    linarith
  rw [min_eq_left (by linarith : a ≤ p-a),
      max_eq_right (by linarith : 0 ≤ p-2*a)]
  linarith

theorem localized (p q a e : ℝ) (ha : 0 ≤ a) (he : e ≤ 1/2)
    (h : |q-p| ≤ e*a) :
    |mass q a - mass p a| ≤ e*a ∧ (mass q a ≠ mass p a → a ≤ 2*p) := by
  rw [abs_le] at h
  constructor
  · unfold mass
    rw [abs_le]
    simp only [min_def, max_def]
    split_ifs <;> constructor <;> linarith
  intro ne
  apply le_of_not_gt
  intro hh
  have : q ≤ a := by nlinarith
  apply ne
  unfold mass
  rw [max_eq_left (by linarith : q-a ≤ 0),
      max_eq_left (by linarith : p-a ≤ 0)]

-- A geometric sum of trial scales, largest first.
theorem charge (p last total : ℝ) (h : last ≤ 2*p)
    (ht : total ≤ 2*last) : total ≤ 4*p := by
  linarith

theorem crossing (old next below above : ℝ)
    (h₁ : |old-below| < 1/20) (h₂ : |next-above| < 1/20)
    (h₃ : old < 1/2) (h₄ : 1/2 ≤ next) :
    below ≤ 55/100 ∧ 45/100 ≤ above := by
  rw [abs_lt] at h₁ h₂
  constructor <;> linarith

#print axioms split
#print axioms localized
#print axioms charge
#print axioms crossing
end DyadicPilot
