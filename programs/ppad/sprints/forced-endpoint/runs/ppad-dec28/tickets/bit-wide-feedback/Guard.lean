import Std

namespace WideGuard

/-- A predecessor may return a completely independent proposed payload.
    The extra three bits force agreement with the tail mask. -/
theorem payload (u target a b c a' b' c' : Bool) :
    (a' = (u ^^ target) ∧ b' = false ∧ c' = (b && !c) ∧
      a = false ∧ b = a' ∧ c = c') ↔
    (u = target ∧ a = false ∧ b = false ∧ c = false ∧
      a' = false ∧ b' = false ∧ c' = false) := by
  cases u <;> cases target <;> cases a <;> cases b <;> cases c <;>
    cases a' <;> cases b' <;> cases c' <;> decide

/-- Stop as soon as the tested clock bit at the head is high. -/
theorem stop (late b c b' c' : Bool) :
    (b' = false ∧ c' = (b && !c) ∧ b = late ∧ c = c') ↔
    (late = false ∧ b = false ∧ c = false ∧ b' = false ∧ c' = false) := by
  cases late <;> cases b <;> cases c <;> cases b' <;> cases c' <;> decide

#print axioms payload
#print axioms stop
end WideGuard
