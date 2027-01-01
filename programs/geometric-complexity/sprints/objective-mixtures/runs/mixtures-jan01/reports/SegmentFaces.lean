import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace SegmentFaces

theorem exclusive (a a' b : ℝ) (h : 1-a-b=0) (h' : 1-a'-b=0) :
    a=a' ∧ b=1-a := by constructor <;> linarith

theorem commonPair (p a : ℝ) (h : 1-1-a+p=0) : p=a := by linarith

theorem internalPair (p a b : ℝ) (h : 1-a-a-b+p=0)
    (h' : 1-a-b=0) : p=a := by linarith

theorem clique {X : Type} (A B C : Set X)
    (h : ∀ x ∈ C, ∀ y ∈ C, x ≠ y → (x ∈ A ∧ y ∈ A) ∨ (x ∈ B ∧ y ∈ B))
    (hu : ∀ x ∈ C, x ∈ A ∨ x ∈ B) : C ⊆ A ∨ C ⊆ B := by
  by_cases ha : C ⊆ A
  · exact Or.inl ha
  right
  by_contra hb
  obtain ⟨x,hx,nx⟩ := Set.not_subset.mp ha
  obtain ⟨y,hy,ny⟩ := Set.not_subset.mp hb
  have hxy : x ≠ y := by
    intro he
    subst y
    exact (hu x hx).elim nx ny
  exact (h x hx y hy hxy).elim (fun z => nx z.1) (fun z => ny z.2)

#print axioms exclusive
#print axioms commonPair
#print axioms internalPair
#print axioms clique
end SegmentFaces
