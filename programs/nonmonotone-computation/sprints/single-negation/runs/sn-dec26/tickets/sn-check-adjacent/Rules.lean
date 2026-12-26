import Std

namespace AdjacentCheck

-- Arguments are a conflict, occupancy of every pair, and the residual output.
abbrev Rule := Bool → Bool → Bool → Bool

def repair (p : Bool) : Rule := fun c o y =>
  if p then c || (o && y) else o && (c || y)

-- On comparable words the conflict and occupancy predicates can only rise.
-- Two honest endpoints force the residual answers to be ordered.
def Works (r : Rule) : Prop :=
  (∀ y, r false true y = y) ∧
  ∀ c o y d u z : Bool, c ≤ d → o ≤ u →
    (c = false → o = true → d = false → u = true → y ≤ z) →
    r c o y ≤ r d u z

theorem sufficient : ∀ p, Works (repair p) := by
  unfold Works repair
  decide

theorem necessary (r : Rule) (ok : Works r) : r = repair (r true false true) := by
  obtain ⟨honest, step⟩ := ok
  have low (y : Bool) : r false false y = false := by
    apply Bool.le_antisymm _ (Bool.false_le _)
    simpa [honest] using step false false y false true false
      (by decide) (by decide) (by simp)
  have high (y : Bool) : r true true y = true := by
    apply Bool.le_antisymm (Bool.le_true _) _
    simpa [honest] using step false true true true true y
      (by decide) (by decide) (by simp)
  have mixed (y : Bool) : r true false y = r true false true := by
    apply Bool.le_antisymm
    · exact step true false y true false true (by decide) (by decide) (by simp)
    · exact step true false true true false y (by decide) (by decide) (by simp)
  funext c o y
  cases c <;> cases o
  · rw [low]; unfold repair; split <;> simp
  · rw [honest]; unfold repair; split <;> simp
  · rw [mixed]; unfold repair; cases r true false true <;> rfl
  · rw [high]; unfold repair; split <;> simp

theorem characterize (r : Rule) : Works r ↔ ∃ p, r = repair p := by
  constructor
  · exact fun h => ⟨_, necessary r h⟩
  · rintro ⟨p, rfl⟩
    exact sufficient p

#print axioms sufficient
#print axioms necessary
#print axioms characterize

end AdjacentCheck
