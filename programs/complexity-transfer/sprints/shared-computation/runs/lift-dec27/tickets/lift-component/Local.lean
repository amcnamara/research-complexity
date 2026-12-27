import Std

namespace Component

/-- The side with no assigned zero must miss the two tested ones. -/
theorem forced (u u' t : Bool) (h : (u && u') = true)
    (miss : ¬(u = true ∧ t = true)) : t = false := by
  have hu : u = true := (Bool.and_eq_true _ _).mp h |>.1
  exact Bool.eq_false_iff.mpr fun ht => miss ⟨hu, ht⟩

/-- The two oriented zero exits together cover every product zero. -/
theorem exits (x y : Bool) (h : (x && y) = false) :
    x = false ∨ (x = true ∧ y = false) := by
  cases x <;> cases y <;> simp_all

/-- A shortest mismatch route reads at most three arcs of a four-cycle.
    A shorter route can be padded by repeating the endpoint. -/
theorem descent (x y z w : Bool) (first : x = true) (last : w = false) :
    (x = true ∧ y = false) ∨ (y = true ∧ z = false) ∨
    (z = true ∧ w = false) := by
  cases y <;> cases z <;> simp_all

/-- The link at w has an unassigned party with w-bit a and t-bit t.
    Starting from an arbitrary one reaches a descent or that party's zero. -/
theorem deleted (x y z a b t : Bool) (one : x = true)
    (miss : ¬(a = true ∧ t = true)) :
    (x = true ∧ y = false) ∨ (y = true ∧ z = false) ∨
    (z = true ∧ (a && b) = false) ∨ t = false := by
  cases h : (a && b) with
  | false =>
    rcases descent x y z (a && b) one h with xy | yz | za
    · exact Or.inl xy
    · exact Or.inr (Or.inl yz)
    · exact Or.inr (Or.inr (Or.inl ⟨za.1,rfl⟩))
  | true => exact Or.inr (Or.inr (Or.inr (forced a b t h miss)))

/-- Product values after reading the two private inputs at each variable.
    Predicate means the six enforcer clauses all pass. -/
def pass (t a b c d : Bool) : Prop :=
  (t || a || !b) = true ∧ (a || b || !c) = true ∧
  (b || c || !d) = true ∧ (b || c || d) = true ∧
  (t || !a || !d) = true ∧ (t || !a || d) = true

theorem enforcer (t a b c d : Bool) (h : pass t a b c d) : t = true := by
  cases t <;> cases a <;> cases b <;> cases c <;> cases d <;> simp_all [pass]

theorem price (s n : Nat) (ns : 2 ≤ n) (leaves : 2*n ≤ s + 1) :
    335*s + 400*(2*n+1) ≤ 1024*s := by
  omega

#print axioms forced
#print axioms exits
#print axioms descent
#print axioms deleted
#print axioms enforcer
#print axioms price

end Component
