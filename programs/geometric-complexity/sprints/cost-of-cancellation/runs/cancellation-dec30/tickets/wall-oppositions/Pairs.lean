import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace WallOppositions

/-- A clipped runner-up suffices, even for a negative raw runner-up. -/
def corrected (a b x : ℝ) := x + max a 0 - 2 * max (x - max b 0) 0

/-- In a list sorted a ≥ b ≥ ..., the maximum of zero and all corrected
    entries is the positive part of a+b. These are the two leading entries. -/
theorem leaders (a b : ℝ) (hab : b ≤ a) :
    max 0 (max (corrected a b a) (corrected a b b)) = max 0 (a + b) := by
  unfold corrected
  rcases le_total 0 b with hb | hb
  · have ha := le_trans hb hab
    rw [max_eq_left ha, max_eq_left hb, max_eq_left (sub_nonneg.mpr hab),
        sub_self, max_self]
    rw [max_eq_right (by linarith : a + a - 2 * (a - b) ≤ b + a - 2 * 0)]
    congr 1
    linarith
  · rw [max_eq_right hb, sub_zero, sub_zero, max_eq_right hb]
    rcases le_total 0 a with ha | ha
    · rw [max_eq_left ha, show a + a - 2 * a = 0 by linarith,
          show b + a - 2 * 0 = a + b by linarith, max_eq_right (le_max_left 0 (a + b))]
    · rw [max_eq_right ha, max_eq_left (by linarith : b + 0 - 2 * 0 ≤ a + 0 - 2 * 0),
          max_eq_left (by linarith : a + 0 - 2 * 0 ≤ 0), max_eq_left (by linarith : a + b ≤ 0)]

theorem remaining (a b x : ℝ) (hx : x ≤ b) :
    corrected a b x ≤ corrected a b b := by
  unfold corrected
  have h := le_max_left b 0
  rw [max_eq_right (sub_nonpos.mpr (le_trans hx h)), max_eq_right (sub_nonpos.mpr h)]
  linarith

/-- At step i the tournament compares the new clipped value to a prefix
    maximum. A strict new winner excludes every other positive at that price. -/
def clash (x y u v : ℝ) := (u < x ∧ y < v) ∨ (x < u ∧ v < y)

/-- If there is a clash at step i then one of the two prices has a
    positive item at i. At step j > i this price strictly prefers the
    prefix. The other price already had a positive earlier, so does too. -/
theorem noLaterClash (x y u v x' y' u' v' : ℝ)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (hc : clash x y u v)
    (hxx : x ≤ u') (hyy : y ≤ v') (huu : u ≤ u') (hvv : v ≤ v')
    (hs : 0 < u' → x' = 0) (ht : 0 < v' → y' = 0) :
    ¬ clash x' y' u' v' := by
  have pos : 0 < u' ∧ 0 < v' := by
    rcases hc with ⟨p, q⟩ | ⟨p, q⟩ <;> constructor <;> linarith
  unfold clash
  rw [hs pos.1, ht pos.2]
  rcases pos with ⟨p,q⟩
  rintro (⟨r,_⟩ | ⟨_,r⟩) <;> linarith

#print axioms leaders
#print axioms remaining
#print axioms noLaterClash

end WallOppositions
