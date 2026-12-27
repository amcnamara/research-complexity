import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-!
Digit columns name the rows of an unknown permutation. Entry observations
come from physical probes. The common metadata is an index of a partial
observation, with the visible domain determined by that index.
-/

namespace LayoutCount
open scoped Classical
noncomputable section

abbrev Table (D A : Type) := (D → Bool) → A → Bool
abbrev Slot (I D A : Type) := I × (D ⊕ A)
abbrev Record (I D A : Type) := Slot I D A → Bool → Prop

variable {I D A : Type}

/-- I is in public physical order. The bijection is private to the encoder. -/
def value (t : Table D A) (order : I ≃ (D → Bool)) (s : Slot I D A) : Bool :=
  Sum.elim (order s.1) (t (order s.1)) s.2

theorem recover_names {t u : Table D A} {p q : I ≃ (D → Bool)}
    (same : value t p = value u q) : p = q ∧ t = u := by
  have eq : p = q := by
    apply Equiv.ext
    intro i
    funext d
    exact congrFun same (i, Sum.inl d)
  subst q
  refine ⟨rfl, ?_⟩
  funext x a
  obtain ⟨i, rfl⟩ := p.surjective x
  exact congrFun same (i, Sum.inr a)

def Fits (r : Record I D A) (t : Table D A) : Prop :=
  ∃ p : I ≃ (D → Bool), ∀ s b, r s b → value t p s = b

abbrev Hole (r : Record I D A) := {s // ¬ ∃ b, r s b}
abbrev Compatible (r : Record I D A) := {t // Fits r t}

section Probes
variable {J : Type}

/-- The bit parameter is the candidate pivot after removing the public
sign and payload offset. Try every mirror position, without its name. -/
def readout (seen : Slot I D A → J → Bool → Prop) : Record I D A :=
  fun s b => ∃ j, seen s j b

/-- Exact rejection gives soundness. A true positive is seen at its
mirror exactly when the run never leaves the interval. -/
theorem probe_test (t : Table D A) (p : I ≃ (D → Bool)) (mate : I → J)
    (seen : Slot I D A → J → Bool → Prop) (escapes : Slot I D A → Prop)
    (sound : ∀ s j b, seen s j b → j = mate s.1 ∧ b = value t p s)
    (locality : ∀ s, seen s (mate s.1) (value t p s) ↔ ¬ escapes s) :
    Fits (readout seen) t ∧ (∀ s, (¬ ∃ b, readout seen s b) ↔ escapes s) := by
  constructor
  · refine ⟨p, ?_⟩
    rintro s b ⟨j, h⟩
    exact (sound s j b h).2.symm
  · intro s
    constructor
    · intro empty
      by_contra inside
      exact empty ⟨value t p s, mate s.1, (locality s).mpr inside⟩
    · rintro outside ⟨b, j, h⟩
      obtain ⟨rfl, rfl⟩ := sound s j b h
      exact (locality s).mp h outside

end Probes

variable (r : Record I D A)

/-- A table may have several possible orders. Pick any witnessing one.
Only its bits at holes are charged. -/
def complete (t : Compatible r) (s : Hole r) : Bool :=
  value t.val (Classical.choose t.property) s.val

theorem completion_injective : Function.Injective (complete r) := by
  intro t u h
  apply Subtype.ext
  have eq : value t.val (Classical.choose t.property) =
      value u.val (Classical.choose u.property) := by
    funext s
    by_cases known : ∃ b, r s b
    · obtain ⟨b, hb⟩ := known
      exact (Classical.choose_spec t.property s b hb).trans
        (Classical.choose_spec u.property s b hb).symm
    · exact congrFun h ⟨s, known⟩
  exact (recover_names eq).2

variable [Fintype I] [Fintype D] [Fintype A]

theorem count_tables :
    Fintype.card (Compatible r) ≤ 2 ^ Fintype.card (Hole r) := by
  have h := Fintype.card_le_of_injective (complete r) (completion_injective r)
  simpa only [Fintype.card_fun, Fintype.card_bool] using h

/-- B can be the bad subfamily. C indexes descriptions, including the
interval contents. No injectivity of descriptions or layouts is assumed. -/
theorem count_union {C B : Type} [Fintype C] [Fintype B]
    (records : C → Record I D A) (tables : B → Table D A)
    (distinct : Function.Injective tables)
    (cover : ∀ b, ∃ c, Fits (records c) (tables b)) :
    Fintype.card B ≤ ∑ c, 2 ^ Fintype.card (Hole (records c)) := by
  let enc : B → Σ c, Compatible (records c) :=
    fun b => ⟨Classical.choose (cover b), tables b, Classical.choose_spec (cover b)⟩
  let dec : (Σ c, Compatible (records c)) → Table D A := fun z => z.2.val
  have inj : Function.Injective enc := by
    intro b b' e
    exact distinct (congrArg dec e)
  have h := Fintype.card_le_of_injective enc inj
  rw [Fintype.card_sigma] at h
  exact h.trans (Finset.sum_le_sum fun c _ => count_tables (records c))

#print axioms recover_names
#print axioms probe_test
#print axioms completion_injective
#print axioms count_tables
#print axioms count_union
end
end LayoutCount
