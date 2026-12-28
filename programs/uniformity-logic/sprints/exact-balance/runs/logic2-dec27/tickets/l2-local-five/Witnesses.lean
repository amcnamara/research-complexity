import Std

/-! Two local steps of the rank-five replacement criterion. -/
namespace Five

/-- c ranges over C, b over the forward part of B and a over active A.
    The predicates are incidences, directed towards the mark. -/
structure Layers (A B C : Type) where
  lower : B → A → Prop
  upper : C → B → Prop
  lowerExists : ∀ b, ∃ a, lower b a
  upperExists : ∀ c, ∃ b, upper c b

namespace Layers
variable {A B C : Type} (L : Layers A B C)

def covers (b : B) : Prop := ∀ a, L.lower b a

def separated (x y : C) : Prop :=
  ∀ b d a, L.upper x b → L.upper y d → L.lower b a → ¬ L.lower d a

/-- With spare edges given by the application, these tests force the same C row
    for all endpoints on different sides of a separation. -/
theorem commonRow (x y : C) (h : L.separated x y) :
    (∀ b, L.upper x b → ¬ L.covers b) ∧
    (∃ b, L.upper x b ∧ ¬ L.covers b) ∧
    (∃ d, ¬ L.upper x d ∧ ¬ L.covers d) := by
  obtain ⟨b, hb⟩ := L.upperExists x
  obtain ⟨d, hd⟩ := L.upperExists y
  obtain ⟨a, ha⟩ := L.lowerExists d
  obtain ⟨a', ha'⟩ := L.lowerExists b
  have part : ∀ v, L.upper x v → ¬ L.covers v :=
    fun v hv full => h v d a hv hd (full a) ha
  exact ⟨part, ⟨b, hb, part b hb⟩,
    ⟨d, fun he => h d d a he hd ha ha,
     fun full => h b d a' hb hd ha' (full a')⟩⟩

end Layers

/-- I indexes old D contacts. A proper split contributes only its indicated
    generic row. New D points over earlier layers contribute extra rows. -/
structure Update (I R : Type) where
  row : I → R
  part : I → R
  split : I → Prop
  extra : R → Prop
  generic : R → Prop
  newGeneric : ∀ r, extra r → generic r
  partGeneric : ∀ i, split i → generic (part i)
  stable : ∀ i, split i → generic (row i) → part i = row i

namespace Update
variable {I R : Type} (U : Update I R)

def old (r : R) := ∃ i, U.row i = r

def kept (r : R) := ∃ i, U.row i = r ∧ ¬ U.split i

def result (r : R) :=
  U.kept r ∨ U.extra r ∨ ∃ i, U.split i ∧ U.part i = r

/-- Exact support comparison for simultaneous splits, allowing repeated witnesses. -/
theorem support :
    (∀ r, U.result r ↔ U.old r) ↔
    (∀ r, U.extra r → U.old r) ∧
    (∀ i, U.split i → U.old (U.part i)) ∧
    (∀ r, U.old r → ¬ U.generic r → U.kept r) := by
  constructor
  · intro h
    refine ⟨fun r hr => (h r).mp (.inr (.inl hr)),
            fun i hi => (h _).mp (.inr (.inr ⟨i, hi, rfl⟩)), ?_⟩
    intro r hr ng
    rcases (h r).mpr hr with keep | more | ⟨i, hs, rfl⟩
    · exact keep
    · exact (ng (U.newGeneric _ more)).elim
    · exact (ng (U.partGeneric i hs)).elim
  · rintro ⟨more, parts, keep⟩ r
    constructor
    · rintro (⟨i, hi, _⟩ | he | ⟨i, hs, rfl⟩)
      · exact ⟨i, hi⟩
      · exact more r he
      · exact parts i hs
    · intro hr
      by_cases gen : U.generic r
      · obtain ⟨i, rfl⟩ := hr
        by_cases hs : U.split i
        · exact .inr (.inr ⟨i, hs, U.stable i hs gen⟩)
        · exact .inl ⟨i, rfl, hs⟩
      · exact .inl (keep r hr gen)

end Update

#print axioms Layers.commonRow
#print axioms Update.support
end Five
