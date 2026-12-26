import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Finset.Attach
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Common projections of events under one insertion. -/
namespace NativeDeficit
open Finset

variable {X V : Type*}
def Uses (E : (X → V) → Prop) (S : Set X) : Prop :=
  ∀ y z, Set.EqOn y z S → E y → E z

def Projects (E : (X → V) → Prop) (S : Set X) (x : X → V) : Prop :=
  ∃ y, E y ∧ Set.EqOn y x S

/-- Only positions appearing in another event are needed for incompatibility. -/
theorem triple {E F G : (X → V) → Prop} {A B C : Set X}
    (u : Uses E A) (v : Uses F B) (w : Uses G C)
    (never : ∀ x, ¬ (E x ∧ F x ∧ G x)) (x : X → V) :
    ¬ (Projects E (A ∩ (B ∪ C)) x ∧ Projects F (B ∩ (A ∪ C)) x ∧
        Projects G (C ∩ (A ∪ B)) x) := by
  classical
  rintro ⟨⟨a,ea,ha⟩,⟨b,fb,hb⟩,⟨c,gc,hc⟩⟩
  let y : X → V := fun i => if i ∈ A then a i else if i ∈ B then b i else c i
  apply never y
  refine ⟨u a y ?_ ea,v b y ?_ fb,w c y ?_ gc⟩
  · intro i hi
    simp [y, hi]
  · intro i hi
    by_cases ai : i ∈ A
    · have ab := (hb (show i ∈ B ∩ (A ∪ C) from ⟨hi,Or.inl ai⟩)).trans
        (ha (show i ∈ A ∩ (B ∪ C) from ⟨ai,Or.inl hi⟩)).symm
      simpa [y, ai] using ab
    · simp [y, ai, hi]
  · intro i hi
    by_cases ai : i ∈ A
    · have ac := (hc (show i ∈ C ∩ (A ∪ B) from ⟨hi,Or.inl ai⟩)).trans
        (ha (show i ∈ A ∩ (B ∪ C) from ⟨ai,Or.inr hi⟩)).symm
      simpa [y, ai] using ac
    · by_cases bi : i ∈ B
      · have bc := (hc (show i ∈ C ∩ (A ∪ B) from ⟨hi,Or.inr bi⟩)).trans
          (hb (show i ∈ B ∩ (A ∪ C) from ⟨bi,Or.inr hi⟩)).symm
        simpa [y, ai, bi] using bc
      · simp [y, ai, bi]

/-- Projection test with counting measure on a finite nonempty space. -/
theorem small_projection {Ω : Type*} [DecidableEq Ω] [Fintype Ω]
    (S T U : Finset Ω) (miss : ∀ x, ¬ (x ∈ S ∧ x ∈ T ∧ x ∈ U)) :
    3*S.card ≤ 2*Fintype.card Ω ∨ 3*T.card ≤ 2*Fintype.card Ω ∨
    3*U.card ≤ 2*Fintype.card Ω := by
  have sub : S ∩ T ⊆ Uᶜ := by
    intro x hx
    exact mem_compl.mpr fun hu => miss x ⟨(mem_inter.mp hx).1, (mem_inter.mp hx).2, hu⟩
  have h := card_le_card sub
  rw [card_compl] at h
  have := card_union_add_card_inter S T
  have bound := card_le_univ (S ∪ T)
  have bu := card_le_univ U
  omega

#print axioms triple
#print axioms small_projection
end NativeDeficit
