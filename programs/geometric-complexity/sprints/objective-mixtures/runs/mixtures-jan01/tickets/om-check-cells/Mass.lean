import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Direct mean error via affine slacks, followed by a rectangle estimate
using every factor. The set of mixed entries is Z. -/
namespace CellReview
open Finset
open scoped Classical

/-- Two legs through the reserved corners or a single mixed row.
L is the total unnormalized slack on that row's list. -/
lemma per_row (z ref bridge a b L : ℝ) (hit : Prop) (pos : 0 < ref)
    (nonneg : 0 ≤ z) (yes : hit → |z-bridge| ≤ a ∧ |bridge-ref| ≤ b ∧ a+b ≤ L)
    (no : ¬hit → z ≤ L) :
    |z/ref - (if hit then 1 else 0)| * ref ≤ L := by
  by_cases h : hit
  · obtain ⟨hu,hv,hab⟩ := yes h
    rw [if_pos h,div_sub_one pos.ne', abs_div,abs_of_pos pos,div_mul_cancel₀ _ pos.ne']
    rw [abs_le] at hu hv ⊢
    constructor <;> linarith
  · rw [if_neg h,sub_zero,abs_of_nonneg (div_nonneg nonneg pos.le),div_mul_cancel₀ _ pos.ne']
    exact no h

theorem column {I : Type*} [Fintype I] (err L : I → ℝ) (M ref : ℝ)
    (paid : ∀ i, err i*ref ≤ L i) (pos : 0 < M) (drop : 49151*M ≤ ref)
    (avg : ∑ i, L i ≤ Fintype.card I * (12*(2*M))) :
    ∑ i, err i ≤ (Fintype.card I : ℝ)/1024 := by
  apply le_of_mul_le_mul_right _ (show 0 < ref by linarith)
  rw [sum_mul]
  apply (sum_le_sum (s := univ) fun i _ => paid i).trans
  apply avg.trans
  have h : 12*(2*M) ≤ ref/1024 := by linarith
  linarith [mul_le_mul_of_nonneg_left h (Nat.cast_nonneg (α := ℝ) (Fintype.card I))]

/-- The good rows have a useful rectangle even for a product with
substantial mixed mass. a and c need not be probability vectors. -/
theorem retained {A X : Type*} [Fintype A] [Fintype X]
    (a : A → ℝ) (c : X → ℝ) (G : Finset A) (T : Finset X)
    (ha : ∀ i, 0 ≤ a i)
    (bad : A → ℝ) (hb : ∀ i, 0 ≤ bad i)
    (outside : ∀ i, i ∉ G → (∑ x, c x) ≤ 16*bad i)
    (half : (∑ x, c x) ≤ 2*∑ x ∈ T, c x) :
    (∑ i, a i)*(∑ x, c x)/2 ≤
      (∑ i ∈ G, a i)*(∑ x ∈ T, c x) + 8*∑ i, a i*bad i := by
  have pt (i : A) :
      a i*(∑ x, c x)/2 ≤ (if i ∈ G then a i*(∑ x ∈ T, c x) else 0) + 8*(a i*bad i) := by
    by_cases h : i ∈ G
    · rw [if_pos h]
      linarith [mul_nonneg (ha i) (hb i), mul_le_mul_of_nonneg_left half (ha i)]
    · rw [if_neg h]
      linarith [mul_le_mul_of_nonneg_left (outside i h) (ha i)]
  have sumall := sum_le_sum (s := univ) (fun i _ => pt i)
  rw [sum_add_distrib, ← sum_filter, ← mul_sum, filter_mem_eq_inter, univ_inter,
      ← sum_mul] at sumall
  simp only [div_eq_mul_inv, ← sum_mul] at sumall
  exact sumall

/-- Only one global error budget is spent on the union. The entries of
the approximant have no pointwise upper bound. -/
theorem union_estimate {I K : Type*} [Fintype I] [Fintype K]
    (Z : Finset I) (rect : K → Finset I) (A : ℝ)
    (f : K → I → ℝ) (u S : I → ℝ)
    (hf : ∀ k i, 0 ≤ f k i) (dec : ∀ i, S i = ∑ k, f k i)
    (hu : ∀ i, u i ≤ 1) (zero : ∀ i ∈ Z, u i = 0)
    (area : ∀ k, ((rect k).card : ℝ) ≤ A)
    (mass : ∀ k, (∑ i, f k i)/2 ≤ (∑ i ∈ rect k, f k i) + 8*∑ i ∈ Z, f k i)
    (target : ∑ i, u i = (Fintype.card I : ℝ)/4)
    (error : ∑ i, |S i-u i| ≤ (Fintype.card I : ℝ)/1024) :
    (Fintype.card I : ℝ)/9 ≤ Fintype.card K * A := by
  let U := univ.biUnion rect
  have total (Y : Finset I) : ∑ i ∈ Y, S i = ∑ k, ∑ i ∈ Y, f k i := by
    simp_rw [dec]
    exact sum_comm
  have lower : (∑ i, S i)/2 ≤ (∑ i ∈ U, S i) + 8*∑ i ∈ Z, S i := by
    rw [total, total, total, div_eq_mul_inv, sum_mul, mul_sum, ← sum_add_distrib]
    refine sum_le_sum fun k _ => ?_
    rw [← div_eq_mul_inv]
    refine (mass k).trans (add_le_add ?_ le_rfl)
    exact sum_le_sum_of_subset_of_nonneg
      (fun i hi => mem_biUnion.mpr ⟨k,mem_univ _,hi⟩) (fun i _ _ => hf k i)
  have small (Y : Finset I) : ∑ i ∈ Y, |S i-u i| ≤ (Fintype.card I : ℝ)/1024 :=
    le_trans (sum_le_sum_of_subset_of_nonneg (subset_univ Y) (fun i _ _ => abs_nonneg _)) error
  have leak : ∑ i ∈ Z, S i ≤ (Fintype.card I : ℝ)/1024 := by
    refine le_trans (sum_le_sum fun i hi => ?_) (small Z)
    rw [zero i hi, sub_zero]
    exact le_abs_self _
  have count : (U.card : ℝ) ≤ Fintype.card K * A := by
    have h : U.card ≤ ∑ k, (rect k).card := card_biUnion_le
    have h' : (U.card : ℝ) ≤ ∑ k, ((rect k).card : ℝ) := by exact_mod_cast h
    simpa using h'.trans (sum_le_sum (s := univ) fun k _ => area k)
  have cap' := sum_le_sum (s := U) (fun i _ =>
    show S i ≤ 1 + |S i-u i| by linarith [hu i,le_abs_self (S i-u i)])
  rw [sum_add_distrib,sum_const,nsmul_eq_mul,mul_one] at cap'
  have cost := sum_le_sum (s := univ) (fun i _ =>
    show u i ≤ S i + |S i-u i| by linarith [neg_le_abs (S i-u i)])
  rw [sum_add_distrib] at cost
  linarith [small U, Nat.cast_nonneg (α := ℝ) (Fintype.card I)]

#print axioms per_row
#print axioms column
#print axioms retained
#print axioms union_estimate

end CellReview
