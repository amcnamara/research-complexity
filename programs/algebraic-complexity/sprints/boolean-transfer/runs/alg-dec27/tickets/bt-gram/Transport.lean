import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace GramTransport

def mismatch {X : Type} [DecidableEq X] (s t : X) : ℝ := if s = t then 0 else 1

/-- Projecting one symbol to a bit loses precisely this nonnegative slack. -/
theorem letter {X : Type} [DecidableEq X] (a b : X) (p : X → Bool) :
    mismatch a b - mismatch (p a) (p b) =
    if a ≠ b ∧ p a = p b then (1 : ℝ) else 0 := by
  by_cases h : a = b
  · simp [mismatch, h]
  · by_cases hp : p a = p b <;> simp [mismatch, h, hp]

/-- Prefix disagreement slack for a binary XOR. -/
theorem drop (a b c d : Bool) :
    mismatch a c + mismatch b d - mismatch (a ^^ b) (c ^^ d) =
    2 * mismatch a c * mismatch b d := by
  cases a <;> cases b <;> cases c <;> cases d <;> norm_num [mismatch]

/-- Every binary Boolean gate has a nonnegative column cost at fixed row state. -/
theorem gate (g : Bool → Bool → Bool) (a b c d : Bool) :
    0 ≤ mismatch a c + mismatch b d - mismatch (g a b) (g c d) := by
  by_cases ac : a = c
  · subst c
    by_cases bd : b = d
    · simp [mismatch, bd]
    · simp [mismatch, bd]
      split <;> norm_num
  · by_cases bd : b = d <;> simp [mismatch, ac, bd] <;> split <;> norm_num

/-- The decoded distance cancels before the original product is retained. -/
theorem append (h k j e a t : ℝ) (ha : a ≠ 0) :
    (h - e * k) + (e / a) * ((a * k - j) + (j - t)) = h - e * (t / a) := by
  field_simp
  ring

/-- At unit shift a read-once binary formula pays only for internal gates. -/
theorem telescope (left right u v out : ℝ) :
    (left - u) + (right - v) + (u + v - out) = left + right - out := by
  ring

#print axioms letter
#print axioms drop
#print axioms gate
#print axioms append
#print axioms telescope
end GramTransport
