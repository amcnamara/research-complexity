import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod

namespace RimFingerprint

def val (u : Bool) : Nat := if u then 1 else 0

/-- A balanced two-argument truth table has affine fourth entry.
    The four entries are in order 00, 01, 10, 11. -/
theorem balanced : ∀ a b c d : Bool,
    val a + val b + val c + val d = 2 → d = (a ^^ b ^^ c) := by decide +kernel

variable {A : Type} [Fintype A]

/-- One differing coordinate pairs equalities with inequalities. -/
theorem half (test : A → Bool) (flip : A ≃ A) (change : ∀ a, test (flip a) = !(test a)) :
    (∑ a, val (test a)) + (∑ a, val (test a)) = Fintype.card A := by
  have h := Equiv.sum_comp flip (fun a => val (test a))
  calc
    _ = (∑ a, val (test (flip a))) + (∑ a, val (test a)) := by rw [h]
    _ = ∑ _a : A, 1 := by
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro a _
      rw [change]
      cases test a <;> decide
    _ = _ := by simp

theorem two (test : A → Bool) (flip : A ≃ A) (change : ∀ a, test (flip a) = !(test a)) :
    4 * (∑ r : A × A, val (test r.1 && test r.2)) = Fintype.card (A × A) := by
  have h := half test flip change
  have both : ∀ x y, val (x && y) = val x * val y := by decide +kernel
  rw [Fintype.card_prod, ← h]
  simp only [Fintype.sum_prod_type, both, ← Finset.mul_sum, ← Finset.sum_mul,
    ← two_mul, mul_mul_mul_comm 2 (∑ i, val (test i)) 2 (∑ i, val (test i))]
  rfl

theorem loss : 2 * 17^512 * 4^144 < 16^512 * 5^144 := by decide +kernel

#print axioms balanced
#print axioms half
#print axioms two
#print axioms loss
end RimFingerprint
