import Std

namespace SlotConflicts

/-- Once all other relevant inputs are pinned the positive output is
    constant or reads its sole remaining input unchanged. -/
theorem unary (f : Bool → Bool) (mono : f false = true → f true = true) :
    f = (fun _ => false) ∨ f = (fun _ => true) ∨ f = id := by
  cases hlo : f false <;> cases hhi : f true
  · left; funext b; cases b <;> assumption
  · right; right; funext b; cases b <;> assumption
  · have h := mono hlo
    simp [hhi] at h
  · right; left; funext b; cases b <;> assumption

/-- The selected site and the off-color pins determine the slot. -/
theorem restrict {S : Type} (f : (S → Bool) → Bool)
    (rel active : S → Prop) (i : S) (x y : S → Bool)
    (support : ∀ a b, (∀ j, rel j → a j = b j) → f a = f b)
    (sole : ∀ j, rel j → active j → j = i)
    (pins : ∀ j, ¬ active j → x j = y j)
    (bit : x i = y i) : f x = f y := by
  apply support
  intro j hj
  by_cases hj' : active j
  · rw [sole j hj hj', bit]
  · exact pins j hj'

/-- Bound on collision-free success on a common denominator.
    A quarter of the expected eligible count suffices after exclusions. -/
theorem walk (a L good total bad : Nat)
    (visits : 2 * a * total ≤ 4 * L * good + a * total)
    (loss : 8 * L * bad ≤ a * total) :
    a * total + 8 * L * bad ≤ 8 * L * good := by
  have h : 2 * a * total = 2 * (a * total) := Nat.mul_assoc 2 a total
  have g : 8 * L * good = 2 * (4 * L * good) := by
    rw [← Nat.mul_assoc, ← Nat.mul_assoc]
  omega

end SlotConflicts
#print axioms SlotConflicts.unary
#print axioms SlotConflicts.restrict
#print axioms SlotConflicts.walk
