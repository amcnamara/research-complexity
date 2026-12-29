import Mathlib.Data.Bool.Basic

namespace Relabel

/-- Swapping a physical address at both ends preserves local differences. -/
theorem difference (x y g : Bool) : xor (xor x g) (xor y g) = xor x y := by
  cases x <;> cases y <;> cases g <;> decide

theorem table (f : Bool → Bool) (x g : Bool) : f (xor (xor x g) g) = f x := by
  cases x <;> cases g <;> rfl

theorem hidden (c : Bool) : ¬(xor c true = true ∧ c = true) := by
  cases c <;> decide

/-- Two copies of a permission have the same feasible aggregate coefficient. -/
theorem duplicate (permission aggregate : Bool) :
    (aggregate = true → permission = true) ↔
      ∃ a b : Bool, (a = true → permission = true) ∧
        (b = true → permission = true) ∧ xor a b = aggregate := by
  cases permission <;> cases aggregate <;> decide

/-- Both copies of a row option can occur in a coherent lift. -/
theorem both : xor true false = true ∧ xor false true = true := by decide

#print axioms difference
#print axioms table
#print axioms hidden
#print axioms duplicate
#print axioms both
end Relabel
