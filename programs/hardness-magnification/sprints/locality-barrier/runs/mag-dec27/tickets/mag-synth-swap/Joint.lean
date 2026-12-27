import Std

namespace JointControl

def one (c d e : Bool) : Bool :=
  (c && !d && !e) || (!c && d && !e) || (!c && !d && e)

/- high and mark are disjoint predicates on the remaining coordinates.
   high already includes the truth value of the background on w = 1. -/
def base (a b c d e high mark : Bool) : Bool :=
  (a != b) && (high || (mark && one c d e))

def arm (a b c d e high mark : Bool) : Bool :=
  (high || (mark && one c d e)) && !(a && b) && (a || (b && (high || d)))

theorem identities (a b c d e high mark : Bool) (disjoint : (high && mark) = false) :
    ((arm a b c d e high mark != arm a b d c e high mark) =
      (!a && b && mark && one c d e && !e)) ∧
    ((arm a b c d e high mark != base a b c d e high mark) =
      (!a && b && mark && one c d e && !d)) := by
  revert a b c d e high mark
  decide

theorem hit (m : Nat → Nat) (s last : Nat)
    (start : m 0 ≤ s) (stop : s ≤ m last)
    (step : ∀ j, j < last → m (j+1) ≤ m j + 1) :
    ∃ j, j ≤ last ∧ m j = s := by
  induction last with
  | zero => exact ⟨0, Nat.le_refl _, Nat.le_antisymm start stop⟩
  | succ i ih =>
    by_cases h : s ≤ m i
    · obtain ⟨j,hj,he⟩ := ih h (fun j hji => step j (by omega))
      exact ⟨j, by omega, he⟩
    · have := step i (by omega)
      exact ⟨i+1, Nat.le_refl _, by omega⟩

theorem simultaneous (x y : Nat → Nat) (s last : Nat)
    (sx : x 0 ≤ s) (sy : y 0 ≤ s) (stop : s ≤ x last)
    (stepx : ∀ j, j < last → x (j+1) ≤ x j + 1)
    (stepy : ∀ j, j < last → y (j+1) ≤ y j + 1) :
    ∃ j, j ≤ last ∧ x j ≤ s ∧ y j ≤ s ∧ (x j = s ∨ y j = s) := by
  have step : ∀ j, j < last → max (x (j+1)) (y (j+1)) ≤ max (x j) (y j) + 1 := by
    intro j hj
    have hx := stepx j hj
    have hy := stepy j hj
    omega
  obtain ⟨j,hj,he⟩ := hit (fun i => max (x i) (y i)) s last (by dsimp; omega) (by dsimp; omega) step
  exact ⟨j,hj, by omega⟩

#print axioms identities
#print axioms simultaneous
end JointControl
