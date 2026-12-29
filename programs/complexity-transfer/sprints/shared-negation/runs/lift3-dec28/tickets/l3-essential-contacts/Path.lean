import Mathlib.Data.Set.Basic

namespace Contacts
variable {X : Type}

/-- Any smaller word admits all old table covers. -/
theorem covers {I : Type} (T : I → Set X) {x y : Set X} (hy : y ⊆ x) :
    {i | x ⊆ T i} ⊆ {i | y ⊆ T i} := fun _ h => hy.trans h

/-- A new probe path makes the inclusion strict if it needs
a position previously free in the old comparison. -/
theorem strict {I : Type} (T : I → Set X) {x y z : Set X}
    (hy : y ⊆ x) (hz : y ⊆ z)
    (t : I) (newCover : z ⊆ T t) (forbidden : ¬ x ⊆ T t) :
    {i | x ⊆ T i} ⊂ {i | y ⊆ T i} := by
  refine ⟨covers T hy, ?_⟩
  exact fun h => forbidden (h (show t ∈ {i | y ⊆ T i} from hz.trans newCover))

theorem needed (b : Bool) (relax : b = false → False) : b = true := by
  cases b <;> simp_all

/-- An old homogeneous witness through a contact spoils the
assertion of necessity under every later subword. -/
theorem obstruct (s t : Bool) (a : s = true) (b : (s ^^ t) = true) :
    t = false := by cases s <;> cases t <;> simp_all

/-- All joins of a prefix are used by its newest probe. -/
theorem joined (g : ℕ → Bool) (k : ℕ)
    (link : ∀ i, i < k → g i = g (i+1)) : g 0 = g k := by
  induction k with
  | zero => rfl
  | succ k ih =>
    exact (ih fun i h => link i (by omega)).trans (link k (by omega))

/-- Common synchronization on inner coordinates. -/
theorem common {I : Type} (shrink : I → Set X → Set X)
    (le : ∀ i s, shrink i s ⊆ s) (s : Set X)
    (fixed : s ⊆ {x | ∀ i, x ∈ shrink i s}) (i : I) :
    shrink i s = s := Set.Subset.antisymm (le i s) (fun _ h => fixed h i)

#print axioms covers
#print axioms strict
#print axioms needed
#print axioms obstruct
#print axioms joined
#print axioms common
end Contacts
