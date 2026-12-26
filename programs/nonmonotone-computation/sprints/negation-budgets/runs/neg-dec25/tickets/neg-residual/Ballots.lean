import Std.Tactic

/-! One shared coordinate. The two response functions take the output of
their single NOT as argument, at fixed data inputs. -/
namespace Ballots

def combined (u w first second : Bool) : Bool :=
  !((u && first) || (w && second))

/-- In the two cases where one of the simulations is needed, the
correct NOT response is delivered. This also drives induction over pairs. -/
theorem active (u w first second : Bool) :
    (u = true → w = false → combined u w first second = !first) ∧
    (u = false → w = true → combined u w first second = !second) := by
  cases u <;> cases w <;> simp [combined]

/-- Only the active arm needs to be correct. u is the upper slice of
the left ballot and v is the lower slice of the right ballot. -/
theorem joint (u v w first second : Bool) (L H : Bool → Bool)
    (left : L (!first) = true → u = true) (right : v = true → H (!second) = true) :
    let z := combined u w first second
    (v || (u && L z) || (w && H z) || (u && w)) =
      (if w then u || H (!second) else L (!first) || v) := by
  cases w <;> cases u <;> cases v <;> simp_all [combined, Bool.or_comm]

theorem aligned (first second : Bool) :
    let low := !(first || second)
    let high := !(first && second)
    (low || (second && high)) = (!first) ∧
    (low || (first && high)) = (!second) := by
  cases first <;> cases second <;> decide

#print axioms active
#print axioms joint
#print axioms aligned
end Ballots
