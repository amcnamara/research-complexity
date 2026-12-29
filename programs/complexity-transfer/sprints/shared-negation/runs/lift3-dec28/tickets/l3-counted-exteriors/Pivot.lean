import Mathlib.Tactic

namespace LiftThree.Guard.Pivot

/-- The negative sign of a pivot at equality from a count of the other bits.
    The unused branch may answer arbitrarily. -/
theorem route (z i : ℕ) (x : Bool) (f h : Prop) :
    (i+1 ≤ z+x.toNat ∨ (i ≤ z+x.toNat ∧ ((i ≤ z ∧ f) ∨ (x = true ∧ h)))) ↔
    (i < z+x.toNat ∨ (i = z+x.toNat ∧ (if x then h else f))) := by
  cases x <;> by_cases hf : f <;> by_cases hh : h <;> simp [hf, hh] <;> omega

/-- An error on the clipped test is confined to an error on a tie. -/
theorem localError (x i : ℕ) (trial goal : Prop)
    (lost : (i < x ∨ (i = x ∧ goal)) ∧ ¬ (i < x ∨ (i = x ∧ trial))) :
    i = x ∧ goal ∧ ¬ trial := by
  tauto

/-- Exponent budget for the number of masks, sets of wrong parts
    and independent majorities. -/
theorem unionBudget (M q g k R : ℕ) (small : q < 2*M)
    (reps : 16*M ≤ g*(k+1)*R) :
    4*(2*M+q) < g*R*(k+1) := by
  rw [show g*R*(k+1) = g*(k+1)*R by ring]
  omega

/-- With one trial per part, reserve a factor for the two grids. -/
theorem jointBudget (g : ℕ) (hg : 16 ≤ g) :
    2*g+g ≤ g*(g/2+1) := by
  have h : 3 ≤ g/2+1 := by omega
  simpa only [show 2*g+g = g*3 by omega] using (Nat.mul_le_mul_left g h :
    g*3 ≤ g*(g/2+1))

#print axioms route
#print axioms localError
#print axioms unionBudget
#print axioms jointBudget

end LiftThree.Guard.Pivot
