import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace IntervalEntropy

/-- After projecting to missing thresholds, a basis of the regular
parts of interval sums can cover at most k times the exceptional rank.
A threshold block can have any vector dimension. -/
theorem sparseCover {I R V : Type*} [Fintype I] [Fintype R]
    [AddCommGroup V] [Module ℝ V] (f : I → R → V)
    (support : I → Finset R) (k d : ℕ)
    (small : ∀ i, (support i).card ≤ k)
    (sparse : ∀ i r, r ∉ support i → f i r = 0)
    (live : ∀ r, ∃ i, f i r ≠ 0)
    (limited : Module.finrank ℝ (Submodule.span ℝ (Set.range f)) ≤ d) :
    Fintype.card R ≤ d * k := by
  classical
  obtain ⟨B, a, inj, eqn, ind⟩ := exists_linearIndependent' ℝ f
  letI : Fintype B := Fintype.ofInjective a inj
  rw [← eqn, finrank_span_eq_card ind] at limited
  have cover : (Finset.univ : Finset R) ⊆ Finset.univ.biUnion (support ∘ a) := by
    intro r _
    by_contra miss
    obtain ⟨i, hi⟩ := live r
    apply hi
    have hz : ∀ j, f (a j) r = 0 := by
      intro j
      apply sparse
      exact fun h => miss (Finset.mem_biUnion.mpr ⟨j, Finset.mem_univ _, h⟩)
    have member : f i ∈ Submodule.span ℝ (Set.range (f ∘ a)) := by
      rw [eqn]
      exact Submodule.subset_span (Set.mem_range_self _)
    exact Submodule.span_induction (p := fun v _ => v r = 0)
      (by rintro _ ⟨j, rfl⟩; exact hz j)
      rfl
      (by intro x y _ _ hx hy; simp [hx, hy])
      (by intro c x _ hx; simp [hx])
      member
  calc
    _ = (Finset.univ : Finset R).card := rfl
    _ ≤ _ := Finset.card_le_card cover
    _ ≤ ∑ j : B, (support (a j)).card := Finset.card_biUnion_le
    _ ≤ ∑ _ : B, k := Finset.sum_le_sum fun j _ => small (a j)
    _ = Fintype.card B * k := by simp
    _ ≤ _ := Nat.mul_le_mul_right k limited

/-- Left and right ends list the paired labels in opposite order.
A nondecreasing block number on both lists can agree at two paired
labels only when those pairs are in the same block. -/
theorem sameBlock (left right : ℕ → ℕ) (hl : Monotone left)
    (hr : Antitone right) (i j : ℕ) (hi : left i = right i)
    (hj : left j = right j) : left i = left j := by
  rcases le_total i j with h | h
  · exact le_antisymm (hl h) (hj.symm ▸ hi.symm ▸ hr h)
  · exact le_antisymm (hi.symm ▸ hj.symm ▸ hr h) (hl h)

#print axioms sparseCover
#print axioms sameBlock
end IntervalEntropy
