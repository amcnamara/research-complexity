import Widths

/-! Leaf labels store one bit per group via a partition. The invalid
prefix may be redirected to any admitted representative. -/
namespace Critical
open RareTransition Finset
variable {I : Type} [Fintype I] [DecidableEq I]

structure Routing (I : Type) [Fintype I] [DecidableEq I] where
  groups : Finset (Finset I)
  first : Equiv.Perm I → Word I → Finset I → ℕ
  representative : Equiv.Perm I → Word I → Word I → Word I
  valid : ∀ σ x i, (∀ G ∈ groups, (first σ x G, check G σ x) =
    (first σ i G, check G σ i)) → representative σ x i = i

namespace Routing
variable (R : Routing I)
open scoped Classical
noncomputable section

def sameLeaf (σ : Equiv.Perm I) (x i : Word I) : Prop :=
  ∀ G ∈ R.groups, (R.first σ x G, check G σ x) = (R.first σ i G, check G σ i)

def answer (σ : Equiv.Perm I) (x i : Word I) (V : Word I → Bool) : Bool :=
  if R.sameLeaf σ x i ∧ (diff x i).image σ ⊆ R.groups.biUnion id then
    V (R.representative σ x i)
  else false

theorem diagonal (σ : Equiv.Perm I) (i : Word I) (V : Word I → Bool) :
    R.answer σ i i V = V i := by
  have h : R.sameLeaf σ i i := fun _ _ => rfl
  rw [answer,if_pos ⟨h,by simp [diff]⟩,R.valid σ i i h]

theorem accuracy {t r q p g : ℕ} (P : Params t r q p g)
    (n : Fintype.card I = 2^(4*t)) (size : R.groups.card ≤ p)
    (sz : ∀ G ∈ R.groups, G.card ≤ g)
    (x i : Word I) (V : Word I → Bool) :
    (univ.filter fun σ : Equiv.Perm I =>
      R.answer σ x i V ≠ (if x = i then V i else false)).card * (Fintype.card I)^2 ≤
      Fintype.card (Equiv.Perm I) * (t*2^r) := by
  by_cases ne : x = i
  · subst x
    simp [diagonal]
  have hit (σ) (bad : R.answer σ x i V ≠ (if x = i then V i else false)) :
      R.sameLeaf σ x i ∧ (diff x i).image σ ⊆ R.groups.biUnion id := by
    by_contra h
    exact bad (by rw [answer,if_neg h,if_neg ne])
  apply P.errors n x i ne _ _ size sz
  · exact fun σ h => (hit σ (mem_filter.mp h).2).2
  intro σ h G mem
  exact congrArg Prod.snd ((hit σ (mem_filter.mp h).2).1 G mem)

#print axioms diagonal
#print axioms accuracy
end
end Routing
end Critical
