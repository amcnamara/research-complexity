import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Prod

/- One star family. V includes roots and partners. tag gives a slot index.
   For roots use identity for sees. For partners use adjacency to a root.
   The root test J can depend on the entire graph. -/
namespace QuarterSlots
open scoped Classical
open Fintype
variable {A V I : Type} (tag : V → I) (sees : V → A → Prop) (J : A → Prop)

def reads (v : V) (a : A) := sees v a ∧ ∀ b, sees v b → b = a

def certified (a : A) := J a ∧ ∀ i : I, ∃ v : V,
    tag v = i ∧ reads sees v a ∧ ∀ w, tag w = i → sees w a → w = v

def votes (active : I → Prop) (v : V) := active (tag v) ∧
    ∃ a, reads sees v a ∧ certified tag sees J a

abbrev Good := {a // certified tag sees J a}

noncomputable def place (a : Good tag sees J) (i : I) : V :=
  Classical.choose (a.property.2 i)

theorem spec (a : Good tag sees J) (i : I) :
    tag (place tag sees J a i) = i ∧ reads sees (place tag sees J a i) a.val ∧
    ∀ w, tag w = i → sees w a.val → w = place tag sees J a i :=
  Classical.choose_spec (a.property.2 i)

theorem separate {a b : Good tag sees J} {i j : I}
    (eq : place tag sees J a i = place tag sees J b j) : a = b ∧ i = j := by
  have va := spec tag sees J a i
  have vb := spec tag sees J b j
  rw [eq] at va
  exact ⟨Subtype.ext (vb.2.1.2 _ va.2.1.1), va.1.symm.trans vb.1⟩

variable [Fintype A] [Fintype V] [Fintype I]

theorem voters (active : I → Prop) :
    card {v // votes tag sees J active v} =
      card (Good tag sees J) * card {i // active i} := by
  let f : Good tag sees J × {i // active i} → {v // votes tag sees J active v} :=
    fun p => ⟨place tag sees J p.1 p.2.val, by
      obtain ⟨index, read, _⟩ := spec tag sees J p.1 p.2.val
      exact ⟨index.symm ▸ p.2.property, p.1.val, read, p.1.property⟩⟩
  have hf : Function.Bijective f := by
    constructor
    · intro p q eq
      have h := separate tag sees J (a := p.1) (b := q.1) (i := p.2.val) (j := q.2.val)
        (congrArg Subtype.val eq)
      exact Prod.ext h.1 (Subtype.ext h.2)
    · rintro ⟨v, act, a, h, ok⟩
      let root : Good tag sees J := ⟨a, ok⟩
      refine ⟨(root, ⟨tag v, act⟩), Subtype.ext ?_⟩
      exact ((spec tag sees J root (tag v)).2.2 v rfl h.1).symm
  rw [← card_prod, card_congr (Equiv.ofBijective f hf)]

theorem capacity :
    card (Good tag sees J) * card I ≤ card V ∧
    (card (Good tag sees J) * card I = card V ↔
      ∀ v, ∃ a, reads sees v a ∧ certified tag sees J a) := by
  let f : Good tag sees J × I → V := fun p => place tag sees J p.1 p.2
  have hi : Function.Injective f := by
    intro p q eq
    have h := separate tag sees J (a := p.1) (b := q.1) (i := p.2) (j := q.2) eq
    exact Prod.ext h.1 h.2
  rw [← card_prod]
  refine ⟨card_le_of_injective _ hi, ?_⟩
  constructor
  · intro eq v
    obtain ⟨⟨a, i⟩, rfl⟩ := ((bijective_iff_injective_and_card f).mpr ⟨hi, eq⟩).2 v
    exact ⟨a.val, (spec tag sees J a i).2.1, a.property⟩
  · intro all
    have hs : Function.Surjective f := by
      intro v
      obtain ⟨a, h, ok⟩ := all v
      let root : Good tag sees J := ⟨a, ok⟩
      exact ⟨(root, tag v), ((spec tag sees J root (tag v)).2.2 v rfl h.1).symm⟩
    exact card_congr (Equiv.ofBijective f ⟨hi, hs⟩)

#print axioms separate
#print axioms voters
#print axioms capacity
end QuarterSlots
