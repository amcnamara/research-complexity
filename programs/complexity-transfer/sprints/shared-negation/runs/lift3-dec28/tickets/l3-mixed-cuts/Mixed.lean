import Mathlib.Order.WellFounded
import Mathlib.Data.Fin.Basic

namespace Mixed

/-- With all NOT outputs cut, a decrease at a mixed gate must trace
back to a mixed gate with a decreasing pure input. -/
theorem first {n : ℕ} (falls entry : Fin n → Prop)
    (step : ∀ i, falls i → entry i ∨ ∃ j, j < i ∧ falls j)
    (i : Fin n) (bad : falls i) : ∃ j, entry j := by
  have wf : WellFounded ((· < ·) : Fin n → Fin n → Prop) :=
    InvImage.wf Fin.val Nat.lt_wfRel.wf
  induction i using wf.induction with
  | h i ih =>
    rcases step i bad with stop | ⟨j, lt, hj⟩
    · exact ⟨i, stop⟩
    · exact ih j lt hj

/-- A and O are the qualified AND and OR gates at a fixed label and
missed plane. S records which ORs have mixed siblings. For the two
matches, the pure center inputs are one at p and zero at q. -/
structure Reading (A O : Type) where
  andOut : A → Prop
  orOut : O → Prop
  sibling : O → Prop

def summary {A O : Type} (S : O → Prop) (p : Reading A O) :=
  ((∃ i, p.andOut i), (∀ i, p.orOut i), (∀ i, S i → p.sibling i))

/-- One and the same pure sibling excludes *every* point in the plane
with the common reading. No OR sibling is charged as a fresh producer. -/
theorem helper {A O Q : Type} (S : O → Prop) (p : Reading A O) (q : Q → Reading A O)
    (hit : (∃ i, p.andOut i) ∨ (∃ i, ¬p.sibling i))
    (high : ∀ i, p.orOut i)
    (low : ∀ a, (∀ i, ¬(q a).andOut i) ∧ (∀ i, (q a).orOut i → (q a).sibling i))
    (equal : ∀ a, summary S p = summary S (q a))
    (existsMatch : Nonempty Q) :
    ∃ i, ¬S i ∧ ¬p.sibling i ∧ ∀ a, (q a).sibling i := by
  obtain ⟨a⟩ := existsMatch
  have highs : ∀ b i, (q b).orOut i := by
    intro b
    exact (congrArg (fun x => x.2.1) (equal b)).mp high
  have siblings : ∀ b i, (q b).sibling i := fun b i => (low b).2 i (highs b i)
  rcases hit with h | ⟨i, hi⟩
  · obtain ⟨j, hj⟩ := (congrArg Prod.fst (equal a)).mp h
    exact False.elim ((low a).1 j hj)
  · have allMixed : ∀ j, S j → p.sibling j :=
      (congrArg (fun x => x.2.2) (equal a)).mpr (fun j _ => siblings a j)
    exact ⟨i, fun h => hi (allMixed i h), hi, fun b => siblings b i⟩

/-- A gate crossing from the left whose output can be high only
at one symbol is sound on the whole class. If it fails to witness a
particular match, the exception pattern alone can force that symbol. -/
theorem correctException {X Y J : Type} [Preorder Y]
    (label : X → Prop) (exception : X → Y) (good : J → X → Prop)
    (sound : ∀ j x, good j x → label x)
    (separate : ∀ x y, label x → ¬label y →
      (∃ j, good j x) ∨ ¬exception x ≤ exception y)
    (x : X) :
    label x ↔ (∃ j, good j x) ∨
      (∃ z, label z ∧ ¬(∃ j, good j z) ∧ exception z ≤ exception x) := by
  constructor
  · intro hx
    by_cases existsBit : ∃ j, good j x
    · exact Or.inl existsBit
    · exact Or.inr ⟨x, hx, existsBit, le_rfl⟩
  · rintro (⟨j, hj⟩ | ⟨z, hz, miss, le⟩)
    · exact sound j x hj
    · by_contra h
      exact ((separate z x hz h).resolve_left miss) le

#print axioms first
#print axioms helper
#print axioms correctException
end Mixed
