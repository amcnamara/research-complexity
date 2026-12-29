import Mathlib.Data.Nat.Basic

namespace Fork

/-- In two independent quotient coordinates, alpha is the switch
value, and l and r are the alternative directions. -/
def rel (alpha l r : Bool) : Bool × Bool :=
  (alpha ^^ r, l ^^ r)

theorem separate {alpha l r : Bool} (one : l = false ∨ r = false)
    (zero : rel alpha l r = (false,false)) : alpha = false := by
  revert one zero
  cases alpha <;> cases l <;> cases r <;> decide

theorem together : rel true true true = (false,false) := rfl

theorem edge {alpha beta l r s t : Bool}
    (one : l = false ∧ s = false ∨ r = false ∧ t = false)
    (same : rel alpha l r = rel beta s t) : alpha = beta := by
  revert one same
  cases alpha <;> cases beta <;> cases l <;> cases r <;>
    cases s <;> cases t <;> decide

/-- A cover which cannot mix two different strings has injective
routing even when each string chooses its own covering member. -/
theorem inj {I C : Type} (choice : (I → Bool) → C)
    (faithful : ∀ x y, choice x = choice y → ∀ i, x i = y i) :
    Function.Injective choice := by
  intro x y h
  exact funext (faithful x y h)

/-- The greedy selection only needs to rule out a small rank sum
over all sockets outside the closed neighborhoods of used ends. -/
theorem capacity {r k b : ℕ} (enough : k * (b+2) < 4*r)
    (large : 5*r ≤ 2*k + k*b + r) : False := by
  rw [Nat.mul_add, Nat.mul_comm k 2] at enough
  omega

#print axioms separate
#print axioms together
#print axioms edge
#print axioms inj
#print axioms capacity
end Fork
