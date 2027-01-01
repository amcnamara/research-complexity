import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Real.Basic
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PairedPayments
open Finset
variable {ι Γ : Type*} [Fintype ι] [DecidableEq ι] [Fintype Γ]

omit [DecidableEq ι] in
/-- The truncated inclusion-exclusion table with both orientations.
    Its product with its transpose entry by entry is the identity
    if at least one of each pair of crossings is small and positive. -/
theorem square (A B : Γ → ι → ℤ)
    (diag : ∀ x, ∑ i, A x i * B x i = 1)
    (cross : ∀ x y, x ≠ y →
      (∑ i, A x i * B y i) * (∑ j, A y j * B x j) = 0) :
    Fintype.card Γ ≤ (Fintype.card ι)^2 := by
  classical
  let U : Matrix Γ (ι × ι) ℤ := fun x k => A x k.1 * B x k.2
  let V : Matrix (ι × ι) Γ ℤ := fun k y => B y k.1 * A y k.2
  have id : U * V = 1 := by
    ext x y
    rw [Matrix.mul_apply, Fintype.sum_prod_type]
    trans (∑ i, A x i * B y i) * (∑ j, A y j * B x j)
    · rw [sum_mul]
      refine sum_congr rfl fun i _ => ?_
      rw [mul_sum]
      refine sum_congr rfl fun j _ => ?_
      change A x i * B x j * (B y i * A y j) = _
      ring
    by_cases h : x = y
    · subst y
      simp [diag]
    · rw [cross x y h, Matrix.one_apply, if_neg h]
  have le := (Matrix.rank_mul_le_left U V).trans (Matrix.rank_le_card_width U)
  rw [id, Matrix.rank_one, Fintype.card_prod, ← pow_two] at le
  exact le

def small (ι : Type*) [Fintype ι] [DecidableEq ι] (s : ℕ) : Finset (Finset ι) :=
  (range (s+1)).biUnion (fun a => powersetCard a univ)

theorem small_card (s : ℕ) :
    (small ι s).card ≤ ∑ a ∈ range (s+1), (Fintype.card ι).choose a := by
  unfold small
  apply card_biUnion_le.trans
  simp

theorem truncate (s : ℕ) (X Y : Finset ι) (h : (X ∩ Y).card ≤ s) :
    (∑ t : ↥(small ι s), (if t.val ⊆ X then (-1 : ℤ)^t.val.card else 0) *
       (if t.val ⊆ Y then 1 else 0)) = if X ∩ Y = ∅ then 1 else 0 := by
  let f := fun t : Finset ι => (if t ⊆ X then (-1 : ℤ)^t.card else 0) *
       (if t ⊆ Y then 1 else 0)
  rw [← sum_subtype (small ι s) (fun _ => Iff.rfl) f]
  have inc : (X ∩ Y).powerset ⊆ small ι s := by
    intro t ht
    have hs := (card_le_card (mem_powerset.mp ht)).trans h
    exact mem_biUnion.mpr ⟨t.card, mem_range.mpr (Nat.lt_succ_of_le hs),
      mem_powersetCard.mpr ⟨subset_univ t, rfl⟩⟩
  rw [← sum_subset inc]
  · rw [← sum_powerset_neg_one_pow_card]
    refine sum_congr rfl fun t ht => ?_
    obtain ⟨hx, hy⟩ := subset_inter_iff.mp (mem_powerset.mp ht)
    simp [f, hx, hy]
  intro t _ ht
  by_cases hx : t ⊆ X
  · have hy : ¬ t ⊆ Y := fun hy => ht (mem_powerset.mpr (subset_inter_iff.mpr ⟨hx, hy⟩))
    simp [f, hy]
  simp [f, hx]

/-- The combinatorial step of the paired payment theorem, for arbitrary
    overlapping sets including repetitions, with no randomness. -/
theorem pair (s : ℕ) (A B : Γ → Finset ι)
    (diag : ∀ x, A x ∩ B x = ∅)
    (nonempty : ∀ x y, x ≠ y → (A x ∩ B y).Nonempty)
    (many : (∑ a ∈ range (s+1), (Fintype.card ι).choose a)^2 < Fintype.card Γ) :
    ∃ x y, x ≠ y ∧ s < (A x ∩ B y).card ∧ s < (A y ∩ B x).card := by
  classical
  by_contra bad
  let U := fun x (t : ↥(small ι s)) => if t.val ⊆ A x then (-1 : ℤ)^t.val.card else 0
  let V := fun y (t : ↥(small ι s)) => if t.val ⊆ B y then (1 : ℤ) else 0
  have eq (x y : Γ) (le : (A x ∩ B y).card ≤ s) :
      ∑ t, U x t * V y t = if A x ∩ B y = ∅ then 1 else 0 :=
    truncate s (A x) (B y) le
  have identity (x : Γ) : ∑ t, U x t * V x t = 1 := by
    rw [eq x x (by simp [diag]), if_pos (diag x)]
  have z (x y : Γ) (ne : x ≠ y) :
      (∑ t, U x t * V y t) * (∑ t, U y t * V x t) = 0 := by
    by_cases h : (A x ∩ B y).card ≤ s
    · rw [eq x y h, if_neg (nonempty x y ne).ne_empty, zero_mul]
    have h' : (A y ∩ B x).card ≤ s := le_of_not_gt
      (fun gt => bad ⟨x, y, ne, lt_of_not_ge h, gt⟩)
    rw [eq y x h', if_neg (nonempty y x ne.symm).ne_empty, mul_zero]
  have le := square U V identity z
  rw [Fintype.card_coe] at le
  exact (not_le_of_gt many) (le.trans (Nat.pow_le_pow_left (small_card s) 2))

/- Price extension and absence of supported motions. -/
omit [DecidableEq ι] in
theorem supported_zero (a w : ι → ℝ) (I : Set ι)
    (mask : ∀ i, i ∉ I → w i = 0)
    (kill : ∀ i ∈ I, a i = 0) : ∑ i, a i * w i = 0 := by
  refine sum_eq_zero fun i _ => ?_
  by_cases h : i ∈ I
  · rw [kill i h, zero_mul]
  · rw [mask i h, mul_zero]

omit [DecidableEq ι] in
/-- If the normalizing column is replaced on its original support,
    the pure average still reads the support gap at any winning point. -/
theorem normalize (avg c v w : ι → ℝ) (loss : ℝ)
    (repr : ∀ i, avg i = c i + loss * v i)
    (tight : ∑ i, c i * w i = 0) (unit : ∑ i, v i * w i = 1) :
    ∑ i, avg i * w i = loss := by
  simp_rw [repr, add_mul, mul_assoc]
  rw [sum_add_distrib, tight, ← mul_sum, unit, mul_one, zero_add]

/-- Extension from the open cell: use a short step toward each
    other mixture. No affinity assumption on the corrections. -/
theorem extend (base slope atBase atOther step : ℝ)
    (pos : 0 < step)
    (here : base = atBase)
    (near : (1-step)*base + step*slope = (1-step)*atBase + step*atOther) : slope = atOther := by
  rw [here] at near
  exact (mul_left_cancel₀ pos.ne' (add_left_cancel near))

/-- An onto projection of the opposing space on J precludes any nonzero
    motion of the first space supported in J. -/
theorem no_local (J : Set ι) (z : ι → ℝ) (L : Set (ι → ℝ))
    (orth : ∀ y ∈ L, ∑ i, z i * y i = 0)
    (onto : ∀ u : ι → ℝ, ∃ y ∈ L, ∀ i ∈ J, y i = u i)
    (supp : ∀ i, i ∉ J → z i = 0) : z = 0 := by
  funext j
  obtain ⟨y, hy, h⟩ := onto (fun i => if i = j then 1 else 0)
  have eq : (∑ i, z i * y i) = ∑ i, z i * (if i = j then 1 else 0) := by
    apply sum_congr rfl
    intro i _
    by_cases hi : i ∈ J
    · rw [h i hi]
    · rw [supp i hi, zero_mul, zero_mul]
  simpa using eq.symm.trans (orth y hy)

#print axioms supported_zero
#print axioms normalize
#print axioms extend
#print axioms no_local
#print axioms square
#print axioms small_card
#print axioms truncate
#print axioms pair
end PairedPayments
