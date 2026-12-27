import Std

namespace MinorityClone

variable {V T : Type} [DecidableEq V]

def old (a : V) (x : Option V) := x.getD a

/-- The new vertex is none. Its pair with a must use a *distinct*
    old pair of this type, even if the diagonal would have no edge. -/
def edge (E : V → V → Prop) (a b : V) : Option V → Option V → Prop
  | none, none => E a a
  | some x, some y => E x y
  | none, some y => if y = a then E b a else E a y
  | some x, none => if x = a then E a b else E x a

theorem simple (E : V → V → Prop) (a b : V)
    (loop : ∀ x, ¬E x x) (sym : ∀ x y, E x y → E y x) :
    (∀ x, ¬edge E a b x x) ∧ (∀ x y, edge E a b x y → edge E a b y x) := by
  constructor
  · intro x
    cases x <;> exact loop _
  · intro x y
    cases x <;> cases y <;> simp only [edge]
    · exact sym a a
    · split <;> exact sym _ _
    · split <;> exact sym _ _
    · exact sym _ _

/-- One occurrence, with nested values already recorded in the types.
    The final arguments of test are equality and adjacency, in that order. -/
def realizes {X : Type} (t : X → T) (E : X → X → Prop)
    (need : T → Prop) (test : T → T → Prop → Prop → Prop) :=
  ∀ x, need (t x) ↔ ∃ y, test (t x) (t y) (x = y) (E x y)

theorem extend (t : V → T) (E : V → V → Prop) (a b : V)
    (diff : a ≠ b) (same : t a = t b)
    (need : T → Prop) (test : T → T → Prop → Prop → Prop)
    (orig : realizes t E need test) :
    realizes (fun x => t (old a x)) (edge E a b) need test := by
  intro x
  constructor
  · intro pos
    obtain ⟨y, good⟩ := (orig _).mp pos
    cases x with
    | some v => exact ⟨some y, by simpa only [old, Option.getD, edge, Option.some.injEq] using good⟩
    | none =>
      by_cases h : y = a
      · subst y
        exact ⟨none, by simpa [old, edge] using good⟩
      · exact ⟨some y, by simpa [old, edge, h, Ne.symm h] using good⟩
  · rintro ⟨y, good⟩
    cases x with
    | some v =>
      apply (orig v).mpr
      cases y with
      | some w => exact ⟨w, by simpa [old, edge] using good⟩
      | none =>
        by_cases h : v = a
        · subst v
          exact ⟨b, by simpa [old, edge, same, diff] using good⟩
        · exact ⟨a, by simpa [old, edge, h] using good⟩
    | none =>
      cases y with
      | none => exact (orig a).mpr ⟨a, by simpa [old, edge] using good⟩
      | some w =>
        by_cases h : w = a
        · subst w
          change need (t a)
          rw [same]
          exact (orig b).mpr ⟨a, by simpa [old, edge, same, Ne.symm diff] using good⟩
        · exact (orig a).mpr ⟨w, by simpa [old, edge, h, Ne.symm h] using good⟩

omit [DecidableEq V] in
theorem singleton (t : V → T) (a b v : V) (diff : a ≠ b) (same : t a = t b)
    (flag : T → Prop) (unique : ∀ w, flag (t w) ↔ w = v) :
    ∀ x, flag (t (old a x)) ↔ x = some v := by
  intro x
  cases x with
  | some w => simpa [old] using unique w
  | none =>
    have off : ¬flag (t a) := by
      intro ha
      have hb : flag (t b) := same ▸ ha
      exact diff (((unique a).mp ha).trans ((unique b).mp hb).symm)
    simp [old, off]

/-- Conflict check for pool routing. Zero denotes a retained nonking
    and the nonzero values denote the three new pools. -/
def target : Fin 4 → Fin 4
  | 0 => 1
  | 1 => 2
  | 2 => 3
  | 3 => 1

theorem routing : ∀ i, target i ≠ 0 ∧ target i ≠ i ∧ target (target i) ≠ i := by
  decide

#print axioms simple
#print axioms extend
#print axioms singleton
#print axioms routing
end MinorityClone
