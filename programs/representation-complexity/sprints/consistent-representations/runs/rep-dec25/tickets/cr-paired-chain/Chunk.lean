import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

namespace PairSign
abbrev Bit := ZMod 2

/-- The local diagonal value is one at each nonempty position. -/
theorem occupied (s t : Bit) (h : (s, t) ≠ (0, 0)) : s*s + t*t + s*t = 1 := by
  revert h
  revert s t
  decide

/-- One connected run contributes one, including a run of length one. -/
theorem run (n : ℕ) : (↑(n+1) : Bit) + ↑n = 1 := by
  have h : (2 : Bit) = 0 := by decide
  push_cast
  linear_combination (↑n : Bit) * h

/-- In the first differing chunk the two earlier totals agree.
Only terms involving the exchanged component change. -/
theorem swap {V : Type} [AddCommGroup V] (a : V → V → Bit)
    (l : ∀ x y z, a (x+y) z = a x z + a y z)
    (r : ∀ x y z, a z (x+y) = a z x + a z y)
    (p e x y u v : V) (later : u+v = x+y) (odd : a e (x+y) = 1) :
    a p (x+e) + a (x+e) u + a p (y+e) + a (y+e) v =
    a p x + a x u + a p y + a y v + 1 := by
  rw [← later, r] at odd
  rw [r, l, r, l, ← odd]
  have h : (2 : Bit) = 0 := by decide
  linear_combination (a p e) * h

/-- Expand the contributions on two real coordinates after sign reversal. -/
theorem cancellation (a b c d : ℝ) (eq : a*b = -(c*d)) :
    (a+b)^2 + (c+d)^2 = a^2 + b^2 + c^2 + d^2 := by
  nlinarith

#print axioms occupied
#print axioms run
#print axioms swap
#print axioms cancellation
end PairSign
