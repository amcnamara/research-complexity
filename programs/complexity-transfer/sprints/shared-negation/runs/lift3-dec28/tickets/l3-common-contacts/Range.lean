import Mathlib.Data.Nat.Basic

namespace RangeTest

/-- A perturbation changes a measured jump by at most twice its radius. -/
theorem jump (x y p q E G : ℕ) (near : x ≤ p+E)
    (near' : q ≤ y+E) (raw : y ≤ x+G) :
    q ≤ p+2*E+G := by omega

/-- All displayed words and reference ranks in one block are close. -/
theorem radius (base u v W : ℕ) (a : u < W) (b : v < W) :
    base+u ≤ base+v+(W-1) ∧ base+v ≤ base+u+(W-1) := by omega

/-- Dropping three local binary digits gives the global quotient. -/
theorem decode (n r a : ℕ) (eq : r = 8*n+a) :
    r/8=n+a/8 := by omega

/-- Conditional thresholds need no negative test of prefix equality. -/
theorem threshold (head test a b : ℕ) (prop : Prop) :
    (test < head ∨ (test ≤ head ∧ prop ∧ b ≤ a)) ↔
      (test < head ∨ (test = head ∧ prop ∧ b ≤ a)) := by
  constructor
  · rintro (h|⟨h,g,c⟩)
    · exact .inl h
    · by_cases z : test=head
      · exact .inr ⟨z,g,c⟩
      · exact .inl (by omega)
  · rintro (h|⟨h,g,c⟩)
    · exact .inl h
    · exact .inr ⟨le_of_eq h,g,c⟩

theorem enter (x y i j W a b : ℕ) (step : i < j)
    (l : x=i*W+a) (r : y=j*W+b) (small : a < W) :
    x < y := by
  have z := Nat.mul_le_mul_right W step
  rw [Nat.succ_mul] at z
  omega

#print axioms jump
#print axioms radius
#print axioms decode
#print axioms threshold
#print axioms enter
end RangeTest
