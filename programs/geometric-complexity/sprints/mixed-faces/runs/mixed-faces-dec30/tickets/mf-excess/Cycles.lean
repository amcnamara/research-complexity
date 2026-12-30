import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedCycles

def sign (a : Bool) : Int := if a then 1 else -1

def score (a b c d : Bool) : Int :=
  2+sign a * (sign c + sign d) + sign b * (sign c - sign d)

theorem values (a b c d : Bool) :
    score a b c d = 0 ∨ score a b c d = 4 := by
  cases a <;> cases b <;> cases c <;> cases d <;> decide

theorem target : score false true true false = 4 := by decide

theorem conditioned (a b : Bool) :
    score a b false false + score a b false true +
    score a b true false + score a b true true = 8 := by
  cases a <;> cases b <;> decide

/-- A nonzero mixed difference forbids an all-positive completion. -/
theorem freePair (a b c d : ℤ)
    (va : a=0 ∨ a=4) (vb : b=0 ∨ b=4)
    (vc : c=0 ∨ c=4) (vd : d=0 ∨ d=4)
    (diff : a+d ≠ b+c) :
    a = 0 ∨ b = 0 ∨ c = 0 ∨ d = 0 := by
  omega

theorem squareBound (s : ℕ) : s*s ≤ 2^(s+1) := by
  induction s with
  | zero => decide
  | succ s ih =>
    rw [pow_succ]
    by_cases h : 3 ≤ s
    · nlinarith
    have hm : s=0 ∨ s=1 ∨ s=2 := by omega
    rcases hm with h0|h1|h2
    · subst s; decide
    · subst s; decide
    · subst s; decide

theorem gap (demand n b omitted otherInside hit marks : ℝ)
    (joint : otherInside ≤ n-demand)
    (capacity : omitted = b-n-demand+otherInside)
    (charged : hit/8 ≤ n-demand+omitted)
    (cover : marks/32 ≤ 2*hit) :
    marks/512 ≤ n-demand+(b-2*demand) := by
  linarith

#print axioms values
#print axioms target
#print axioms conditioned
#print axioms freePair
#print axioms squareBound
#print axioms gap
end MixedCycles
