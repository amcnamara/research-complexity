import Mathlib.Logic.Equiv.Defs
import Mathlib.Data.Finset.Card

namespace TraceCover

variable {J E Y I : Type} {U V : J → Type}

/-- A component witness is an allowed bijection with every required slot high. -/
def passes (family : ∀ j, Set (U j ≃ V j))
    (slots : Sigma U → Sigma V → Prop) :=
  ∀ j, ∃ e ∈ family j, ∀ a, slots ⟨j, a⟩ ⟨j, e a⟩

/-- At a word covered by the chosen local families the simulated slots also pass. -/
theorem positive (family : ∀ j, Set (U j ≃ V j))
    (sim actual : Sigma U → Sigma V → Prop)
    (eq : ∀ a b, sim a b ↔ actual a b) (covered : passes family actual) :
    passes family sim := by
  intro j
  obtain ⟨e, he, good⟩ := covered j
  exact ⟨e, he, fun a => (eq _ _).mpr (good a)⟩

/-- Combining witnesses picked independently on both shores is sound
on arbitrary words if the simulated slots are below the actual ones. -/
theorem assemble (family : ∀ j, Set (U j ≃ V j))
    (sim actual : Sigma U → Sigma V → Prop)
    (below : ∀ a b, sim a b → actual a b) (h : passes family sim) :
    ∃ e : Sigma U ≃ Sigma V, ∀ a, actual a (e a) := by
  unfold passes at h
  choose e he using h
  refine ⟨Equiv.sigmaCongrRight e, ?_⟩
  rintro ⟨j, a⟩
  exact below _ _ ((he j).2 a)

/-- Flattening any list of simulated edge requirements takes one meet.
This includes requirements on slots whose trace equals the entire list. -/
theorem flatten (edges : Set E) (tr : E → Set Y) (S : I → Set Y) (z : I → Prop) :
    (∀ e ∈ edges, ∀ i, tr e ⊆ S i → z i) ↔
      (∀ i, (∃ e ∈ edges, tr e ⊆ S i) → z i) := by
  constructor
  · rintro h i ⟨e, he, hs⟩
    exact h e he i hs
  · exact fun h e he i hs => h i ⟨e, he, hs⟩

/-- The components requiring multiple witnesses are among the components
of the varying slots. -/
theorem active [DecidableEq J] (part : E → J) (varying : Finset E) (many : Finset J)
    (uses : ∀ j ∈ many, ∃ e ∈ varying, part e = j) :
    many.card ≤ varying.card := by
  apply le_trans _ (Finset.card_image_le (s := varying) (f := part))
  exact Finset.card_le_card fun j hj => Finset.mem_image.mpr (uses j hj)

#print axioms positive
#print axioms assemble
#print axioms flatten
#print axioms active

end TraceCover
