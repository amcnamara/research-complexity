import Mathlib.Data.Nat.Basic

namespace Contacts

/-- An equation on a free component used only once can always be met. -/
theorem backfill (partialSum target offset : Bool) :
    ∃ root : Bool, (partialSum ^^ (root ^^ offset)) = target := by
  refine ⟨(partialSum ^^ target) ^^ offset, ?_⟩
  cases partialSum <;> cases target <;> cases offset <;> rfl

/-- One chosen signed edge to a representative suffices for a whole class. -/
theorem classEdge (root a b : Bool) :
    ((root ^^ a) ^^ (root ^^ b)) = (a ^^ b) := by
  cases root <;> cases a <;> cases b <;> rfl

/-- A false weight bin can overstate all the late flags. -/
theorem binStride (q i k a t j h : ℕ) (hi : i ≤ k) (ha : a ≤ t)
    (one : i < k ∨ a < t) (hj : j ≤ q) :
    (q+1)*(i+a)+j < (q+1)*(k+t)+h := by
  have step : i+a+1 ≤ k+t := by omega
  have jump := Nat.mul_le_mul_left (q+1) step
  rw [Nat.mul_add, Nat.mul_one] at jump
  omega

/-- Clamp every proposed tail before taking the maximum. -/
theorem tailStride (d x y lo hi : ℕ) (xy : x < y) (bound : lo < 2*d) :
    2*d*x + lo < 2*d*y + hi := by
  have jump := Nat.mul_le_mul_left (2*d) (show x+1 ≤ y by omega)
  rw [Nat.mul_add, Nat.mul_one] at jump
  omega

/-- After removing private contacts, each ungrounded class of
multiplicity at least two has count at most twice its rank. -/
theorem budget (n : ℕ) (h : 2 ≤ n) : n ≤ 2*(n-1) := by omega

#print axioms backfill
#print axioms classEdge
#print axioms binStride
#print axioms tailStride
#print axioms budget
end Contacts
