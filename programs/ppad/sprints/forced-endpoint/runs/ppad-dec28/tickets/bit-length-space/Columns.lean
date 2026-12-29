import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Option
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Sum

namespace Columns

/- The two graph proposals. On the special sector with D false, both flip b. -/
section Graph
variable {X : Type}

structure Name (X : Type) where
  x : X
  r : Bool
  a : Bool
  b : Bool

def src (o : X) : Name X := ⟨o, false, false, false⟩
def S (w : Name X) : Name X := { w with b := !w.b }

def P (D : X → Bool) (E : Bool → X → X) (w : Name X) : Name X :=
  let m := !w.b && w.r && !(D w.x)
  ⟨if !w.b && !m then E w.a w.x else w.x, w.r, w.a, m⟩

variable (o : X) (D : X → Bool) (E : Bool → X → X)

theorem source (e : E false o = o) :
    P D E (src o) = src o ∧ S (src o) ≠ src o := by
  simp [P, S, src, e]

def valid (w : Name X) : Prop :=
  P D E (S w) ≠ w ∨ (w ≠ src o ∧ S (P D E w) ≠ w)

theorem graph (w : Name X) :
    valid o D E w ↔ w ≠ src o ∧ (w.r = false ∨ D w.x = true) := by
  rcases w with ⟨x, r, a, b⟩
  cases r <;> cases b <;> cases h : D x <;> simp [valid, src, P, S, h]

end Graph

section Block

variable {J Z : Type}

inductive Block (J Z : Type) where
  | inactive
  | guard (j : J)
  | probe (y : J → Bool) (z : Z)
  | other

/-- A block that does not set the selected column bit. -/
def quiet (A : (J → Bool) → Z → Bool) (j : J) (v : Bool) : Block J Z → Prop
  | .inactive => True
  | .guard i => i ≠ j
  | .probe row z => A row z = false ∧ row j = v
  | .other => False

theorem row_iff [Nonempty J] (A : (J → Bool) → Z → Bool) (y : J → Bool) :
    (∀ z, A y z = true) ↔
      ∀ d : Block J Z, (∀ j, quiet A j (y j) d) → d = .inactive := by
  have ⟨i⟩ := ‹Nonempty J›
  constructor
  · intro row d h
    cases d with
    | inactive => rfl
    | guard j => exact False.elim (h j rfl)
    | other => exact False.elim (h i)
    | probe v z =>
      have e : v = y := funext fun j => (h j).2
      have bad := (h i).1
      rw [e, row] at bad
      contradiction
  · intro h z
    cases az : A y z with
    | true => rfl
    | false =>
      have eq := h (.probe y z) (fun _ => ⟨az, rfl⟩)
      contradiction

end Block

section Taps
open Fintype

/-- In a trimmed cone every used gate or external wire is either the output
    or is named by at least one of the two ports of some used gate. -/
theorem tap_count {G T : Type} [Fintype G] [Fintype T]
    (port : Option (G × Bool) → G ⊕ T) (onto : Function.Surjective port) :
    card T ≤ card G + 1 := by
  have h := card_le_of_surjective port onto
  rw [card_sum, card_option, card_prod, card_bool] at h
  omega

variable {T B J Z : Type}

inductive Point (B J Z : Type) where
  | center
  | low
  | side
  | guard (block : B) (index : J)
  | probe (block : B) (row : J → Bool) (z : Z)

def changes (read : T → Point B J Z → Bool) (t : T) (x : Point B J Z) :=
  read t x ≠ read t .center

/-- Conditions on the printed prefix. For taps with no assigned block, any
    dummy owner is allowed. A single block unused even by dummy owners suffices. -/
structure Layout (A : (J → Bool) → Z → Bool) (read : T → Point B J Z → Bool) where
  owner : T → B
  col : T → Option J
  value : T → Bool
  onGuard : ∀ t h j, h ≠ owner t → changes read t (.guard h j) → col t = some j
  onLow : ∀ t, changes read t .low → col t = none
  onSide : ∀ t, changes read t .side → col t = none
  column : ∀ t h y z j, col t = some j → value t = y j → A y z = false →
    ¬ changes read t (.probe h y z)
  control : ∀ t h y z, changes read t .low → changes read t .side →
    ¬ changes read t (.probe h y z)

/-- Every separating Boolean output on these taps induces this test. -/
def separates (A : (J → Bool) → Z → Bool) (read : T → Point B J Z → Bool) : Prop :=
  (∃ t, changes read t .low) ∧ (∃ t, changes read t .side) ∧
  (∀ h j, ∃ t, changes read t (.guard h j)) ∧
  (∀ h y z, A y z = false → ∃ t, changes read t (.probe h y z))

theorem sensitivity (read : T → Point B J Z → Bool) (f : (T → Bool) → Bool)
    (x : Point B J Z)
    (diff : f (fun t => read t x) ≠ f (fun t => read t .center)) :
    ∃ t, changes read t x := by
  apply Classical.byContradiction
  intro h
  apply diff
  exact congrArg f (funext fun t => Classical.byContradiction fun hn => h ⟨t, hn⟩)

variable [Fintype J] [Fintype T] [Fintype B]
variable {A : (J → Bool) → Z → Bool} {read : T → Point B J Z → Bool}

/-- A single tap must handle both extra comparisons. The guard taps then
    encode a row passing the universal test, independently of the suffix logic. -/
theorem extract (L : Layout A read) (sep : separates A read)
    (budget : card T ≤ card J + 1) (room : card J + 1 < card B) :
    card T = card J + 1 ∧ ∃ y, ∀ z, A y z = true := by
  have notOnto : ¬ Function.Surjective L.owner := by
    intro allB
    have h := card_le_of_surjective _ allB
    omega
  obtain ⟨b, fresh⟩ := not_forall.mp notOnto
  have absent : ∀ t, b ≠ L.owner t := fun t eq => fresh ⟨t, eq.symm⟩
  obtain ⟨⟨l, low⟩, ⟨s, side⟩, guard, probe⟩ := sep
  have onto : Function.Surjective L.col := by
    intro c
    cases c with
    | none => exact ⟨l, L.onLow l low⟩
    | some j =>
      obtain ⟨t, h⟩ := guard b j
      exact ⟨t, L.onGuard t b j (absent t) h⟩
  have same : card T = card (Option J) := by
    refine le_antisymm ?_ (card_le_of_surjective _ onto)
    rwa [card_option]
  have inj := ((bijective_iff_surjective_and_card L.col).mpr ⟨onto, same⟩).1
  have ls : l = s := inj ((L.onLow l low).trans (L.onSide s side).symm)
  subst s
  let wire (j : J) := Classical.choose (onto (some j))
  have column (j : J) : L.col (wire j) = some j := Classical.choose_spec (onto (some j))
  let y (j : J) := L.value (wire j)
  refine ⟨same.trans card_option, y, fun z => ?_⟩
  cases az : A y z with
  | true => rfl
  | false =>
    obtain ⟨t, delta⟩ := probe b y z az
    cases ct : L.col t with
    | none =>
      have tl : t = l := inj (ct.trans (L.onLow l low).symm)
      subst t
      exact False.elim (L.control l b y z low side delta)
    | some j =>
      have tw : t = wire j := inj (ct.trans (column j).symm)
      subst t
      exact False.elim (L.column _ b y z j (column j) rfl az delta)

end Taps

#print axioms source
#print axioms graph
#print axioms row_iff
#print axioms tap_count
#print axioms sensitivity
#print axioms extract

end Columns
