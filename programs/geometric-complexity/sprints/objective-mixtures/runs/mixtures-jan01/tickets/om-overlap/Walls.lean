import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Order.Filter.Finite
import Mathlib.Topology.Neighborhoods
import Mathlib.Tactic.Linarith

/- Support stability, wall motion and disjoint triangular witnesses.
   The finite cone and polytope applications are in walls.md. -/
namespace MixtureWalls
open Finset Filter Topology

/-- Apply to the closed sets of prices admitting coefficients on each
    specified subset of the dictionary. -/
theorem stable {X ι : Type*} [TopologicalSpace X] [Finite ι]
    (U : ι → Set X) (closed : ∀ i, IsClosed (U i)) (w : X) :
    ∀ᶠ v in 𝓝 w, ∀ i, v ∈ U i → w ∈ U i := by
  apply Filter.eventually_all.mpr
  intro i
  by_cases h : w ∈ U i
  · exact Eventually.of_forall (fun _ _ => h)
  · filter_upwards [(closed i).isOpen_compl.mem_nhds (show w ∈ (U i)ᶜ from h)] with v hv hvi
    exact False.elim (hv hvi)

/-- Compare two tied scores just after the crossing in the direction of
    the stage price. -/
theorem wall (a b c d t : ℝ) (h : a = b) (ht : 0 < t) :
    (1-t)*a+t*c < (1-t)*b+t*d ↔ c < d := by
  rw [h, add_lt_add_iff_left, mul_lt_mul_left ht]

/-- An improving step must lower the chosen profile somewhere along
    a finite improving walk ending with a lower profile. -/
theorem step (f : ℕ → ℝ) (n : ℕ) (h : f n < f 0) :
    ∃ i < n, f (i+1) < f i := by
  by_contra! bad
  have aux : ∀ i ≤ n, f 0 ≤ f i := by
    intro i
    induction i with
    | zero => intro; exact le_rfl
    | succ i ih =>
      intro hi
      exact (ih (by omega)).trans (bad i (by omega))
  exact not_lt_of_ge (aux n le_rfl) h

theorem opposing {ι : Type*} (s : Finset ι) (p : ι → ℝ) (i : ι)
    (hi : i ∈ s) (hp : 0 < p i) (hz : ∑ k ∈ s, p k = 0) :
    ∃ j ∈ s, j ≠ i ∧ p j < 0 := by
  by_contra! hg
  have hn : ∀ k ∈ s, 0 ≤ p k := by
    intro k hk
    by_cases h : k = i
    · exact h.symm ▸ hp.le
    · exact hg k hk h
  exact hp.ne' ((sum_eq_zero_iff_of_nonneg hn).mp hz i hi)

/-- On later columns the earlier selected row is zero. Test a
    putative dependence on the last nonzero row's diagonal column. -/
theorem triangular (n : ℕ) (A : Fin n → Fin n → ℝ)
    (hz : ∀ i j, i < j → A i j = 0) (hd : ∀ i, A i i ≠ 0)
    (c : Fin n → ℝ) (h : ∀ j, ∑ i, c i * A i j = 0) :
    ∀ i, c i = 0 := by
  classical
  intro i
  by_contra hi
  let s := univ.filter (fun k => c k ≠ 0)
  have hn : s.Nonempty := ⟨i, mem_filter.mpr ⟨mem_univ _, hi⟩⟩
  let j := s.max' hn
  have hj : j ∈ s := max'_mem _ _
  have he : ∑ k, c k * A k j = c j * A j j := by
    apply sum_eq_single_of_mem j (mem_univ _)
    intro k _ hne
    by_cases hh : c k = 0
    · rw [hh, zero_mul]
    · have hkj : k ≤ j := le_max' s _ (mem_filter.mpr ⟨mem_univ _, hh⟩)
      rw [hz k j (lt_of_le_of_ne hkj hne), mul_zero]
  exact mul_ne_zero (mem_filter.mp hj).2 (hd j) (he.symm.trans (h j))

#print axioms stable
#print axioms wall
#print axioms step
#print axioms opposing
#print axioms triangular
end MixtureWalls
