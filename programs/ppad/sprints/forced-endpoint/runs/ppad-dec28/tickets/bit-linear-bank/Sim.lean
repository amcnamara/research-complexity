import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic

namespace Bank

abbrev K := ZMod 3

/-- Three evaluations are enough to represent a signed square. -/
def triple (x m : K) := m^2 + (m+x)^2 + (m-x)^2

theorem triple_eq (x m : K) : triple x m = -x^2 := by
  unfold triple
  have h : (3 : K) = 0 := by decide
  linear_combination (m^2 + x^2) * h

/-- A pair of triples allows every coefficient, including zero, using
    only nonzero scalars. The signs need no information on the offsets. -/
theorem fullSupport (c : K) :
    ∃ a b : K, a ≠ 0 ∧ b ≠ 0 ∧
      ∀ x m n : K, a * triple x m + b * triple x n = c * x^2 := by
  have possible : ∀ w : K, ∃ a b : K, a ≠ 0 ∧ b ≠ 0 ∧ -(a+b) = w := by decide
  obtain ⟨a,b,ha,hb,he⟩ := possible c
  refine ⟨a,b,ha,hb,fun x m n => ?_⟩
  rw [triple_eq, triple_eq, ← he]
  ring

theorem polarize (x y : K) : (x+y)^2 - (x-y)^2 = x*y := by
  have h : (3 : K) = 0 := by decide
  linear_combination (x*y) * h

#print axioms fullSupport
#print axioms polarize

end Bank
