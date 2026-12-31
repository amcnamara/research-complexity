import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.Tactic.Linarith

/- Bounds on redecoding a sum of independent tiles. The finite avoidance
   and the split into independent input variables are proved in grid.md. -/
namespace OutputSavings

open Module Finset

variable {F E : Type*} [Field F] [AddCommGroup E] [Module F E]
variable {T X : Type*}

/-- A fixed input invisible to a local list gives a witness for
    every output kernel that makes the list sufficient. -/
theorem witness {W Y : Type*} [AddCommGroup W] [Module F W]
    [AddCommGroup Y] [Module F Y] (D : W →ₗ[F] Y) (A : W →ₗ[F] E)
    (fails : ¬ LinearMap.ker D ≤ LinearMap.ker A) :
    ∃ w, D w = 0 ∧ A w ≠ 0 ∧
      ∀ K : Submodule F E, LinearMap.ker D ≤ K.comap A → A w ∈ K := by
  obtain ⟨w, hw, hn⟩ := Set.not_subset.mp
    (show ¬ (LinearMap.ker D : Set W) ⊆ LinearMap.ker A from fails)
  exact ⟨w, hw, hn, fun _ h => h hw⟩

variable [FiniteDimensional F E]

/-- The exceptional tiles can be chosen once even if each tile
    saves on a different request. Costs are arbitrary local minima. -/
theorem commonExceptions (tiles : Finset T) (K : Submodule F E)
    (proper : finrank F K < finrank F E)
    (obstruction : T → Set E)
    (indep : ∀ (s : Finset T), s ⊆ tiles → s.card ≤ finrank F E →
      ∀ v : s → E, (∀ i, v i ∈ obstruction i.val) → LinearIndependent F v)
    (full projected : T → X → ℕ)
    (saving : ∀ i ∈ tiles, ∀ x, projected i x < full i x →
      ∃ v, v ∈ obstruction i ∧ v ∈ K)
    (B : ℕ) (cap : ∀ i ∈ tiles, ∀ x, full i x ≤ B) :
    ∃ bad : Finset T, bad ⊆ tiles ∧ bad.card ≤ finrank F K ∧
      (∀ i ∈ tiles, ∀ x, projected i x < full i x → i ∈ bad) ∧
      ∀ x, (∑ i ∈ tiles, full i x) ≤ (∑ i ∈ tiles, projected i x) + finrank F K * B := by
  classical
  let bad := tiles.filter (fun i => ∃ x, projected i x < full i x)
  have hb : bad ⊆ tiles := filter_subset _ _
  have small : bad.card ≤ finrank F K := by
    by_contra! h
    obtain ⟨s, hs, count⟩ := exists_subset_card_eq
      (show finrank F K + 1 ≤ bad.card from h)
    have ex : ∀ i : s, ∃ v : K, v.val ∈ obstruction i.val := by
      intro i
      obtain ⟨hi, x, less⟩ := mem_filter.mp (hs i.property)
      obtain ⟨v, hv, hvK⟩ := saving i.val hi x less
      exact ⟨⟨v, hvK⟩, hv⟩
    choose v hv using ex
    have li : LinearIndependent F v :=
      LinearIndependent.of_comp K.subtype
        (indep s (hs.trans hb) (by omega) (K.subtype ∘ v) hv)
    have hcard := li.fintype_card_le_finrank
    rw [Fintype.card_coe] at hcard
    omega
  have record : ∀ i ∈ tiles, ∀ x, projected i x < full i x → i ∈ bad :=
    fun _ hi x h => mem_filter.mpr ⟨hi, x, h⟩
  refine ⟨bad, hb, small, record, ?_⟩
  intro x
  have le : ∀ i ∈ tiles, full i x ≤ projected i x + (if i ∈ bad then B else 0) := by
    intro i hi
    split
    · exact le_add_left (cap i hi x)
    · rename_i h
      simpa using le_of_not_gt (mt (record i hi x) h)
  calc
    _ ≤ ∑ i ∈ tiles, (projected i x + if i ∈ bad then B else 0) := sum_le_sum le
    _ = (∑ i ∈ tiles, projected i x) + bad.card * B := by
        rw [sum_add_distrib, ← sum_filter, show tiles.filter (· ∈ bad) = bad by
          ext i
          simp only [mem_filter]
          exact ⟨And.right, fun hi => ⟨hb hi, hi⟩⟩, sum_const, smul_eq_mul]
    _ ≤ _ := Nat.add_le_add_left (Nat.mul_le_mul_right B small) _

#print axioms witness
#print axioms commonExceptions

end OutputSavings
