import Mathlib.Order.Fin.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- Pointwise and distributional parts of the projection comparison. -/
namespace ProjectionBank
open Finset

/-- A trace accepted at its output and a trace rejected there have a
    first drop. No earlier positive bit can exceed its negative counterpart. -/
theorem firstDrop {m : ℕ} (T D : Fin m → Prop) (j : Fin m)
    (ht : T j) (hd : ¬ D j) :
    ∃ i, T i ∧ ¬ D i ∧ ∀ k, k < i → T k → D k := by
  classical
  let F := univ.filter (fun i => T i ∧ ¬ D i)
  have hn : F.Nonempty := ⟨j, mem_filter.mpr ⟨mem_univ j, ht, hd⟩⟩
  obtain ⟨_, a, b⟩ := mem_filter.mp (min'_mem F hn)
  refine ⟨_, a, b, ?_⟩
  intro k hk y
  by_contra n
  exact (not_le.mpr hk) (min'_le F k (mem_filter.mpr ⟨mem_univ k, y, n⟩))

variable {A B I : Type} [DecidableEq A] [DecidableEq B] [Fintype I]

/-- X i records accepted positive points and Y i rejected negative columns.
    No independence between tests, or disjointness of their cost, is needed. -/
theorem bank (X : I → Finset A) (Y : I → Finset B) (cost : I → ℕ)
    (g : (I → Prop) → Prop) (inc : ∀ a b, (∀ i, a i → b i) → g a → g b)
    (h : ∀ i, (X i).card * (Y i).card ≤ cost i)
    (drops : Finset (A × B))
    (hs : ∀ p ∈ drops, g (fun i => p.1 ∈ X i) ∧ ¬ g (fun i => p.2 ∉ Y i)) :
    drops.card ≤ ∑ i, cost i := by
  classical
  have hs' : drops ⊆ univ.biUnion (fun i => X i ×ˢ Y i) := by
    intro p hp
    obtain ⟨a, b⟩ := hs p hp
    by_contra missed
    apply b
    refine inc _ _ ?_ a
    intro i hx hy
    exact missed (mem_biUnion.mpr ⟨i, mem_univ i, mem_product.mpr ⟨hx, hy⟩⟩)
  apply (card_le_card hs').trans
  apply (card_biUnion_le).trans
  apply sum_le_sum
  intro i _
  rw [card_product]
  exact h i

#print axioms firstDrop
#print axioms bank
end ProjectionBank
