import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WallRank

-- A recorded height slope obeys the selected strict side or a tie mixture.
def valid (x y dx dy t : ℝ) : Prop :=
  (y < x ∧ t = dx) ∨ (x < y ∧ t = dy) ∨
  (x = y ∧ ∃ c : ℝ, 0 ≤ c ∧ c ≤ 1 ∧ t = c * dx + (1-c)*dy)

theorem uniqueSlope {x y dx dy t u : ℝ}
    (ht : valid x y dx dy t) (hu : valid x y dx dy u)
    (eq : x = y → dx = dy) : t = u := by
  have pick : ∀ a : ℝ, valid x y dx dy a → a = if y < x then dx else dy := by
    intro a ha
    rcases ha with ⟨h, rfl⟩ | ⟨h, rfl⟩ | ⟨h, c, _, _, rfl⟩
    · exact (if_pos h).symm
    · exact (if_neg (not_lt_of_ge h.le)).symm
    · have he := eq h
      rw [if_neg (not_lt_of_ge (le_of_eq h)), he]
      ring
  exact (pick _ ht).trans (pick _ hu).symm

-- Scaling positive and negative slots, including negative coefficients.
theorem scaledSum (p n q r a b : ℝ) :
    (a*p+b*r)-(a*n+b*q) = a*(p-n)-b*(q-r) := by ring

theorem cross (p n q r : ℝ) :
    max (p+r) (q+n) - (n+r) = max (p-n) (q-r) := by
  rcases le_total (p+r) (q+n) with h | h
  · rw [max_eq_right h, max_eq_right (by linarith : p-n ≤ q-r)]
    ring
  · rw [max_eq_left h, max_eq_left (by linarith : q-r ≤ p-n)]
    ring

theorem tiedCross {p n q r dp dn dq dr : ℝ}
    (flat : p+r = q+n → dp+dr = dq+dn)
    (tied : p-n = q-r) : dp-dn = dq-dr := by
  have h := flat (by linarith)
  linarith

-- Equality at the binary wall basis plus equality of height slopes
-- determines the complete projected slope, coordinate by coordinate.
theorem recover {a b x y c : ℝ}
    (height : a=b) (onWall : a*c+x=b*c+y) : x=y := by
  rw [height] at onWall
  linarith

-- Removing the constant slope over all rows is exactly quotienting
-- by the coordinate columns in the slope presentation.
theorem quotient {I : Type} (p q : I → ℝ) (i : I) :
    (∀ j, p j-p i = q j-q i) ↔ ∃ c : ℝ, ∀ j, p j = q j + c := by
  constructor
  · intro h
    exact ⟨p i-q i, fun j => by linarith [h j]⟩
  · rintro ⟨c,h⟩ j
    rw [h j,h i]
    ring

-- Binary endpoints: if the target bit differs from the terminal's bit,
-- even arbitrary remaining terms of that cardinality cannot pay the gap.
theorem terminalBit {m t x y : ℝ} (lo : 0 ≤ t) (hi : t ≤ m)
    (hx : x = 0 ∨ x = 1) (hy : y = 0 ∨ y = 1)
    (hit : x+t=(m+1)*y) : x=y := by
  rcases hx with rfl|rfl <;> rcases hy with rfl|rfl <;> linarith

theorem requiredArm {m t x y : ℝ} (lo : 0 ≤ t) (hi : t ≤ m)
    (hx : x = 0 ∨ x = 1) (hy : y = 0 ∨ y = 1)
    (hit : y+x+t=(m+2)*y) : x=y := by
  apply terminalBit lo hi hx hy
  linarith

#print axioms uniqueSlope
#print axioms scaledSum
#print axioms cross
#print axioms tiedCross
#print axioms recover
#print axioms quotient
#print axioms terminalBit
#print axioms requiredArm

end WallRank
