import Mathlib.Tactic

namespace LabelErasure

/-- The two varying physical bits at a fixed feasible old name.
    Rows with an erased label direction identify their two values of t. -/
def coord (side x t which : Bool) : Bool :=
  if which then xor t (side && x) else t

def seen {L : Type} (sketch : Bool → Bool → L)
    (side x : Bool) (label : L) (which sign : Bool) : Prop :=
  ∃ t, sketch x t = label ∧ coord side x t which = sign

theorem marginal {L : Type} (sketch : Bool → Bool → L)
    (collapse : ∀ x t, sketch x t = sketch x false)
    (side x : Bool) (label : L) (which sign : Bool) :
    seen sketch side x label which sign ↔ sketch x false = label := by
  constructor
  · rintro ⟨t, eq, _⟩
    exact (collapse x t).symm.trans eq
  · intro eq
    refine ⟨coord side x sign which, (collapse x _).trans eq, ?_⟩
    cases side <;> cases x <;> cases sign <;> cases which <;> decide

def chart {L : Type} (sketch : Bool → Bool → L) (side : Bool) :=
  fun x l w s => seen sketch side x l w s

theorem collision {L : Type} (sketch : Bool → Bool → L)
    (collapse : ∀ x t, sketch x t = sketch x false) :
    chart sketch false = chart sketch true := by
  funext x l w s
  exact propext ((marginal sketch collapse false x l w s).trans
    (marginal sketch collapse true x l w s).symm)

/-- At name X, the second block column toggles the first coordinate
    and its coefficient is the new physical R bit. -/
def exitOne (side : Bool) : Prop :=
  ∃ t r, xor (coord side true t false) r = coord side true t true ∧ r = true

theorem forcedExit (side : Bool) : exitOne side ↔ side = true := by
  cases side <;> unfold exitOne <;> decide

theorem impossible {L : Type} (sketch : Bool → Bool → L)
    (collapse : ∀ x t, sketch x t = sketch x false) :
    ¬ ∃ C : (Bool → L → Bool → Bool → Prop) → Prop,
      ∀ side, C (chart sketch side) ↔ exitOne side := by
  rintro ⟨C,h⟩
  have yes := (h true).mpr ((forcedExit true).mpr rfl)
  rw [← collision sketch collapse] at yes
  exact Bool.false_ne_true ((forcedExit false).mp ((h false).mp yes))

/-- A length-g window cannot contain two real slots spaced by g. -/
theorem onePivot (a b l g : ℕ) (low : l ≤ a*g)
    (high : b*g < l+g) (ord : a ≤ b) : a = b := by
  by_contra h
  have gap : (a+1)*g ≤ b*g := Nat.mul_le_mul_right _ (by omega)
  rw [Nat.add_mul, one_mul] at gap
  omega

#print axioms marginal
#print axioms collision
#print axioms forcedExit
#print axioms impossible
#print axioms onePivot
end LabelErasure
