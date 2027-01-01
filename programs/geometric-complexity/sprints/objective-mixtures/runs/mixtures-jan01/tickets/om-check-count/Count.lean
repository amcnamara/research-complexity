import Mathlib.Algebra.Module.Pi
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace CountReview
open Finset

/-- On the reference prefix of length q, the comparison with reference j
has one of two possible levels. Its threshold is a. -/
def fits (m a q : ℕ) (x : ℤ) : Prop :=
  ∀ j : ℕ, 1 ≤ j → j ≤ m →
    let d : ℤ := (if j ≤ a then 1 else 0) + x - (if j ≤ q then 1 else 0)
    d = 0 ∨ d = 1

theorem zero_fits {m a q : ℕ} (hq : q ≤ m) :
    fits m a q 0 ↔ q ≤ a := by
  constructor
  · intro h
    by_contra bad
    have t := h q (by omega) hq
    simp [bad] at t
  · intro h j _ _
    dsimp
    split_ifs <;> omega

theorem one_fits {m a q : ℕ} (ha : a ≤ m) :
    fits m a q 1 ↔ a ≤ q := by
  constructor
  · intro h
    by_contra bad
    have t := h a (by omega) ha
    simp [bad] at t
  · intro h j _ _
    dsimp
    split_ifs <;> omega

theorem threshold {m a q : ℕ} (ha : a ≤ m) (hq : q ≤ m) :
    fits m a q 0 ∧ fits m a q 1 ↔ q = a := by
  rw [zero_fits hq, one_fits ha]
  omega

section Separated
variable {ι V : Type*} [LinearOrder ι] [AddCommGroup V] [Module ℝ V]

private theorem earlier_sum (S : Finset ι) (z : ι → ℝ) (i : ι)
    (old : ∀ j < i, z j = 0 ∨ z j = 1) (h : ∀ j ∈ S, j < i) :
    ∃ k : ℤ, (∑ j ∈ S, z j) = (k : ℝ) := by
  induction S using Finset.induction_on with
  | empty => exact ⟨0, by simp⟩
  | @insert j S hj ih =>
    obtain ⟨k, hk⟩ := ih fun u hu => h u (mem_insert_of_mem hu)
    rw [sum_insert hj, hk]
    rcases old j (h j (mem_insert_self j S)) with h0|h1
    · exact ⟨k, by simp [h0]⟩
    · exact ⟨1+k, by simp [h1]⟩

private theorem no_cancel (S T : Finset ι) (i : ι) (z : ι → ℝ)
    (old : ∀ j < i, z j = 0 ∨ z j = 1) (fresh : 0 < z i ∧ z i < 1)
    (hi : i ∈ S) (hm : ∀ j ∈ S, j ≤ i) (ht : ∀ j ∈ T, j < i) :
    ∑ j ∈ S, z j ≠ ∑ j ∈ T, z j := by
  obtain ⟨u, hu⟩ := earlier_sum (S.erase i) z i old (fun j hj =>
    lt_of_le_of_ne (hm j (mem_erase.mp hj).2) (mem_erase.mp hj).1)
  obtain ⟨v, hv⟩ := earlier_sum T z i old ht
  intro h
  rw [← sum_erase_add S z hi, hu, hv] at h
  have he : z i = ((v-u : ℤ) : ℝ) := by push_cast; linarith
  rw [he] at fresh
  have hh : 0 < v-u ∧ v-u < 1 := by exact_mod_cast fresh
  omega

/-- A fractional witness for each new vector separates any two subset
sums at the last index where membership differs. -/
theorem separate (b : ι → V) (test : ι → V →ₗ[ℝ] ℝ)
    (old : ∀ i j, j < i → test i (b j) = 0 ∨ test i (b j) = 1)
    (fresh : ∀ i, 0 < test i (b i) ∧ test i (b i) < 1) :
    Function.Injective (fun S : Finset ι => ∑ j ∈ S, b j) := by
  intro S T h
  dsimp only at h
  by_contra ne
  let U := (S \ T) ∪ (T \ S)
  have hu : U.Nonempty := by
    by_contra hn
    have eq := not_nonempty_iff_eq_empty.mp hn
    rw [show U = _ from rfl, union_eq_empty] at eq
    exact ne (Subset.antisymm (sdiff_eq_empty_iff_subset.mp eq.1)
      (sdiff_eq_empty_iff_subset.mp eq.2))
  let i := U.max' hu
  have hS (j : ι) (hj : j ∈ S \ T) : j ≤ i := le_max' U j (mem_union_left _ hj)
  have hT (j : ι) (hj : j ∈ T \ S) : j ≤ i := le_max' U j (mem_union_right _ hj)
  have e : ∑ j ∈ S \ T, b j = ∑ j ∈ T \ S, b j := by
    rw [← sdiff_inter_self_left, ← sdiff_inter_self_right T S,
        sum_sdiff_eq_sub inter_subset_left, sum_sdiff_eq_sub inter_subset_right, h]
  have ee := congrArg (test i) e
  simp only [map_sum] at ee
  rcases mem_union.mp (show i ∈ U from max'_mem U hu) with hi|hi
  · refine no_cancel _ _ i (fun j => test i (b j)) (old i) (fresh i) hi hS ?_ ee
    exact fun j hj => lt_of_le_of_ne (hT j hj) (fun eq =>
      (mem_sdiff.mp hi).2 (eq ▸ (mem_sdiff.mp hj).1))
  · refine no_cancel _ _ i (fun j => test i (b j)) (old i) (fresh i) hi hT ?_ ee.symm
    exact fun j hj => lt_of_le_of_ne (hS j hj) (fun eq =>
      (mem_sdiff.mp hi).2 (eq ▸ (mem_sdiff.mp hj).1))
end Separated

/-- All subset sums of n binary vectors in h coordinates fit in the
box with n+1 possible entries in each coordinate. -/
theorem guard_count {n h : ℕ} (b : Fin n → Fin h → ℕ) (hb : ∀ i j, b i j ≤ 1)
    (test : Fin n → (Fin h → ℝ) →ₗ[ℝ] ℝ)
    (old : ∀ i j, j < i → test i (fun d => b j d) = 0 ∨ test i (fun d => b j d) = 1)
    (fresh : ∀ i, 0 < test i (fun d => b i d) ∧ test i (fun d => b i d) < 1) :
    2^n ≤ (n+1)^h := by
  have size (S : Finset (Fin n)) (j : Fin h) : (∑ i ∈ S, b i j) < n+1 := by
    have hx := sum_le_card_nsmul S (fun i => b i j) 1 (fun i _ => hb i j)
    have hy := card_le_univ S
    simp at hx hy
    omega
  let code : Finset (Fin n) → Fin h → Fin (n+1) :=
    fun S j => ⟨_, size S j⟩
  have coord (S : Finset (Fin n)) (j : Fin h) :
      (∑ i ∈ S, fun d => (b i d : ℝ)) j = ∑ i ∈ S, (b i j : ℝ) := by
    induction S using Finset.induction_on with
    | empty => simp
    | @insert i S hi ih => rw [sum_insert hi, sum_insert hi, Pi.add_apply, ih]
  have inj : Function.Injective code := by
    intro S T he
    apply separate (fun i d => (b i d : ℝ)) test old fresh
    funext j
    simp only [coord]
    have eq : (∑ i ∈ S, b i j) = ∑ i ∈ T, b i j := congrArg Fin.val (congrFun he j)
    exact_mod_cast eq
  simpa only [Fintype.card_finset, Fintype.card_fun, Fintype.card_fin] using
    Fintype.card_le_of_injective code inj


section Span
variable {V ι : Type*} [AddCommGroup V] [Module ℝ V]

/-- Evaluate the stored sum with a linear functional on the lifted space.
Only values on the selected indices must avoid the open interval. -/
theorem guarded_span (S : Finset ι) (f : ι → V) (u : ι → ℝ) (L : V →ₗ[ℝ] ℝ)
    (lift : ∀ i, L (f i) = u i * (u i - 1))
    (guard : ∀ i ∈ S, ¬ (0 < u i ∧ u i < 1))
    (sum_zero : L (∑ i ∈ S, f i) = 0)
    (j : ι) (span : f j ∈ Submodule.span ℝ (f '' (↑S : Set ι))) :
    u j = 0 ∨ u j = 1 := by
  have h (i : ι) (hi : i ∈ S) : 0 ≤ L (f i) := by
    rw [lift]
    rcases le_or_gt (u i) 0 with h0|h0
    · exact mul_nonneg_of_nonpos_of_nonpos h0 (by linarith)
    · have one : 1 ≤ u i := le_of_not_gt (fun hf => guard i hi ⟨h0, hf⟩)
      exact mul_nonneg h0.le (sub_nonneg.mpr one)
  rw [map_sum] at sum_zero
  have vanish := (sum_eq_zero_iff_of_nonneg h).mp sum_zero
  have sub : Submodule.span ℝ (f '' (↑S : Set ι)) ≤ LinearMap.ker L := by
    apply Submodule.span_le.mpr
    rintro _ ⟨i, hi, rfl⟩
    exact LinearMap.mem_ker.mpr (vanish i hi)
  have pen := LinearMap.mem_ker.mp (sub span)
  rw [lift] at pen
  exact (mul_eq_zero.mp pen).imp_right sub_eq_zero.mp

/-- Even a simultaneous extension cannot give two distinct linear rows
whose restrictions to the old spanning columns agree. -/
theorem old_columns (b : ι → V) (span : Submodule.span ℝ (Set.range b) = ⊤) :
    Function.Injective (fun a : V →ₗ[ℝ] ℝ => fun i => a (b i)) := by
  intro x y h
  apply LinearMap.ext_on span
  rintro _ ⟨i, rfl⟩
  exact congrFun h i

end Span

#print axioms zero_fits
#print axioms one_fits
#print axioms threshold
#print axioms separate
#print axioms guard_count
#print axioms guarded_span
#print axioms old_columns
end CountReview
