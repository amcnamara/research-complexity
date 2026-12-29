import Mathlib.LinearAlgebra.LinearIndependent.Basic
import Mathlib.Data.Set.Lattice
import Mathlib.Data.Nat.Basic

namespace Common
variable {P I : Type}

/-- A subword map preserving positives has to fix every minimal
positive, hence fixes every union of such rows by monotonicity. -/
theorem unionRows (q : Set P → Set P) (inc : Monotone q)
    (below : ∀ x, q x ⊆ x) (rows : I → Set P)
    (fixed : ∀ i, rows i ⊆ q (rows i)) :
    q (⋃ i, rows i) = ⋃ i, rows i := by
  apply Set.Subset.antisymm (below _)
  apply Set.iUnion_subset
  intro i
  exact Set.Subset.trans (fixed i) (inc (Set.subset_iUnion rows i))

/-- All constituent observations must miss their upper endpoints
on a single selected positive. The guard includes a certificate
that the negative has survived the same filters. -/
theorem chooseTogether {X : Type} (U V : X → Prop)
    (guard bank cross : X → Prop)
    (hard : ¬ ((∀ x, U x → guard x ∧ (bank x ∨ cross x)) ∧
               (∀ y, V y → ¬(guard y ∧ (bank y ∨ cross y)))))
    (accept : ∀ x, U x → guard x)
    (reject : ∀ y, V y → guard y → ¬ bank y ∧ ¬ cross y) :
    ∃ x, U x ∧ ¬ bank x ∧ ¬ cross x := by
  by_contra fail
  apply hard
  constructor
  · intro x hx
    refine ⟨accept x hx, ?_⟩
    by_cases eq : bank x
    · exact Or.inl eq
    · right
      by_contra h
      exact fail ⟨x,hx,eq,h⟩
  · rintro y hy ⟨g, hit⟩
    exact hit.elim (reject y hy g).1 (reject y hy g).2

/-- A cumulative order bound for the same selected scalar. -/
theorem drops (a : ℕ → ℕ) (n : ℕ)
    (decr : ∀ i, i < n → a (i+1) < a i) :
    a n + n ≤ a 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have prev := ih fun i hi => decr i (by omega)
    have last := decr n (by omega)
    omega

/-- The crossing direction is independent if there is a dual
coordinate returning one on it and zero on the other selected edges. -/
theorem privateBit {K G : Type} [Field K] [AddCommGroup G] [Module K G]
    [Fintype I] [DecidableEq I] (v : I → G) (f : I → G →ₗ[K] K)
    (delta : ∀ i j, f i (v j) = if i = j then 1 else 0) :
    LinearIndependent K v := by
  rw [Fintype.linearIndependent_iff]
  intro a h i
  have eq := congrArg (f i) h
  simpa [map_sum, map_smul, delta] using eq

#print axioms unionRows
#print axioms chooseTogether
#print axioms drops
#print axioms privateBit
end Common
