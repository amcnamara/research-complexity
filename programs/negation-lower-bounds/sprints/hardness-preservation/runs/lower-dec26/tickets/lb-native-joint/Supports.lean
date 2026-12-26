import Std

/-! A term is the set of still-live labels of a viable certificate.
Terms with a fixed-zero occurrence have been discarded. -/
namespace Supports

variable {L I J B : Type}

def accepts (terms : I → L → Prop) (X : L → Prop) : Prop :=
  ∃ i, ∀ u, terms i u → X u

def covers (small : I → L → Prop) (large : J → L → Prop) : Prop :=
  ∀ j, ∃ i, ∀ u, small i u → large j u

theorem implies (A : I → L → Prop) (C : J → L → Prop) :
    (∀ X, accepts C X → accepts A X) ↔ covers A C := by
  constructor
  · intro h j
    exact h (C j) ⟨j, fun _ p => p⟩
  · rintro h X ⟨j,hj⟩
    obtain ⟨i,sub⟩ := h j
    exact ⟨i, fun u hu => hj u (sub u hu)⟩

theorem exactTest (A : I → L → Prop) (C : J → L → Prop) :
    (∀ X, accepts C X ↔ accepts A X) ↔ covers A C ∧ covers C A :=
  ⟨fun h => ⟨(implies A C).mp fun X => (h X).mp,
      (implies C A).mp fun X => (h X).mpr⟩,
    fun h X => ⟨(implies A C).mpr h.1 X, (implies C A).mpr h.2 X⟩⟩

/-- Each pinned label has one value regardless of its physical multiplicity. -/
def restrict (pin on X : L → Prop) (u : L) : Prop :=
  (pin u ∧ on u) ∨ (¬pin u ∧ X u)

/-- The pattern count bound can be supplied for minimal terms only. -/
theorem recover (M : I → L → Prop) (pin : L → Prop) (small : (L → Prop) → Prop)
    (few : ∀ i, small (fun u => pin u ∧ M i u)) (X : L → Prop) :
    accepts M X ↔
    ∃ on, small on ∧ (∀ u, on u → X u) ∧ accepts M (restrict pin on X) := by
  constructor
  · rintro ⟨i,h⟩
    refine ⟨fun u => pin u ∧ M i u, few i, fun u p => h u p.2, i, ?_⟩
    intro u p
    by_cases hu : pin u
    · exact Or.inl ⟨hu,hu,p⟩
    · exact Or.inr ⟨hu,h u p⟩
  · rintro ⟨on,_,guard,i,h⟩
    exact ⟨i, fun u p => (h u p).elim (fun a => guard u a.2) (fun a => a.2)⟩

/-- A product of independently chosen restrictions is one input to the
same original identity, including all its mixed witnesses. -/
theorem compose (F : (B → L → Prop) → Prop) (f : B → (L → Prop) → Prop)
    (exactOr : ∀ X, F X ↔ ∃ b, f b (X b))
    (pin on X : B → L → Prop) :
    F (fun b => restrict (pin b) (on b) (X b)) ↔
      ∃ b, f b (restrict (pin b) (on b) (X b)) :=
  exactOr _

#print axioms implies
#print axioms exactTest
#print axioms recover
#print axioms compose
end Supports
