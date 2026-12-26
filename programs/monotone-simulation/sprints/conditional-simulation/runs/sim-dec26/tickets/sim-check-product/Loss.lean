import Mathlib.Data.Fintype.Powerset
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Product mass charged through a fragment encoding. A is the finite set
of labelled samples, so distinct indices can have identical residuals.
-/
namespace ProductCheck
open Finset

variable {α ι : Type*} [Fintype α] [DecidableEq α]

noncomputable def prob (b : ℝ) (W : Finset α) : ℝ :=
  b^W.card * (1-b)^(Fintype.card α - W.card)

omit [DecidableEq α] in
lemma nonneg {b : ℝ} (hb : 0 ≤ b) (h1 : b ≤ 1) (W : Finset α) :
    0 ≤ prob b W :=
  mul_nonneg (pow_nonneg hb _) (pow_nonneg (sub_nonneg.mpr h1) _)

omit [DecidableEq α] in
theorem total (b : ℝ) : ∑ W : Finset α, prob b W = 1 := by
  classical
  simpa [prob, card_compl] using
    (Fintype.prod_add (fun _ : α => b) (fun _ => 1-b)).symm

/-- Compare each encoded exposure to the larger set in its code. -/
lemma enlarge {b k : ℝ} (hb : 0 ≤ b) (h1 : b ≤ 1) (hk : 0 ≤ k) (rate : b*k = 64)
    {W D : Finset α} (dis : Disjoint W D) {R : ℕ} (large : R < 2 * D.card) :
    8^R * prob b W ≤ prob b (W ∪ D) * k^D.card := by
  have p : b^D.card * prob b W ≤ prob b (W ∪ D) := by
    unfold prob
    rw [card_union_of_disjoint dis, add_comm W.card _, pow_add, ← mul_assoc]
    apply mul_le_mul_of_nonneg_left _ (mul_nonneg (pow_nonneg hb _) (pow_nonneg hb _))
    exact pow_le_pow_of_le_one (sub_nonneg.mpr h1) (by linarith) (by omega)
  calc
    _ ≤ ((8:ℝ)^(2*D.card)) * prob b W :=
      mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) large.le) (nonneg hb h1 W)
    _ = (b^D.card * prob b W) * k^D.card := by
      rw [pow_mul, show (8:ℝ)^2 = b*k by norm_num; linarith, mul_pow]
      ring
    _ ≤ _ := mul_le_mul_of_nonneg_right p (pow_nonneg hk _)

theorem loss (A : Finset ι) (x : ι → Finset α) (m : ι → ℝ)
    (D : Finset α → ι → Finset α) (box : Finset α → Finset α) (R : ℕ)
    {b k : ℝ} (hb : 0 ≤ b) (h1 : b ≤ 1) (hk : 0 ≤ k) (rate : b*k = 64)
    (hm : ∀ i ∈ A, 0 ≤ m i)
    (spread : ∀ J : Finset α, k^J.card * (∑ i ∈ A, if J ⊆ x i then m i else 0) ≤ 1)
    (small : ∀ Z, (box Z).card ≤ R)
    (code : ∀ W i, i ∈ A → D W i ⊆ x i ∧ Disjoint W (D W i) ∧
      D W i ⊆ box (W ∪ D W i)) :
    ∑ W, prob b W * (∑ i ∈ A, if R < 2*(D W i).card then m i else 0) ≤
      (1/4:ℝ)^R := by
  let charge := fun (i : ι) (Z J : Finset α) =>
    prob b Z * (k^J.card * (if J ⊆ x i then m i else 0))
  have pos (i) (hi : i ∈ A) (Z J : Finset α) : 0 ≤ charge i Z J :=
    mul_nonneg (nonneg hb h1 _) (mul_nonneg (pow_nonneg hk _) (by split; exact hm i hi; exact le_rfl))
  have per (i) (hi : i ∈ A) (W : Finset α) :
      8^R * (prob b W * (if R < 2*(D W i).card then m i else 0)) ≤
      ∑ Z, ∑ J ∈ (box Z).powerset, if Z \ J = W then charge i Z J else 0 := by
    have nn (Z J : Finset α) : 0 ≤ if Z \ J = W then charge i Z J else 0 := by
      split
      · exact pos i hi Z J
      · exact le_rfl
    split
    · rename_i big
      obtain ⟨sub, dis, fit⟩ := code W i hi
      have dec : (W ∪ D W i) \ D W i = W := by
        ext a
        simp only [mem_sdiff, mem_union]
        exact ⟨fun h => h.1.resolve_right h.2, fun h => ⟨Or.inl h, disjoint_left.mp dis h⟩⟩
      apply le_trans _ (single_le_sum (fun Z _ => sum_nonneg fun J _ => nn Z J)
        (mem_univ (W ∪ D W i)))
      apply le_trans _ (single_le_sum (fun J _ => nn (W ∪ D W i) J) (mem_powerset.mpr fit))
      rw [if_pos dec, ← mul_assoc]
      unfold charge
      rw [if_pos sub, ← mul_assoc]
      exact mul_le_mul_of_nonneg_right (enlarge hb h1 hk rate dis big) (hm _ hi)
    · rw [mul_zero, mul_zero]
      exact sum_nonneg fun Z _ => sum_nonneg fun J _ => nn Z J
  have atCode (Z J : Finset α) : ∑ i ∈ A, charge i Z J ≤ prob b Z := by
    unfold charge
    rw [← mul_sum, ← mul_sum]
    exact mul_le_of_le_one_right (nonneg hb h1 _) (spread J)
  have atZ (Z : Finset α) : ∑ J ∈ (box Z).powerset, ∑ i ∈ A, charge i Z J ≤
      2^R * prob b Z := by
    apply (sum_le_sum fun J _ => atCode Z J).trans
    rw [sum_const, card_powerset, nsmul_eq_mul, Nat.cast_pow, Nat.cast_ofNat]
    exact mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) (small Z)) (nonneg hb h1 _)
  apply le_of_mul_le_mul_left _ (show (0:ℝ) < 8^R by positivity)
  calc
    _ = ∑ i ∈ A, ∑ W, 8^R * (prob b W * (if R < 2*(D W i).card then m i else 0)) := by
      simp_rw [mul_sum]
      rw [sum_comm]
    _ ≤ ∑ i ∈ A, ∑ W, ∑ Z, ∑ J ∈ (box Z).powerset,
        if Z \ J = W then charge i Z J else 0 :=
      sum_le_sum fun i hi => sum_le_sum fun W _ => per i hi W
    _ = ∑ i ∈ A, ∑ Z, ∑ J ∈ (box Z).powerset, charge i Z J := by
      refine sum_congr rfl fun i _ => ?_
      rw [sum_comm]
      refine sum_congr rfl fun Z _ => ?_
      rw [sum_comm]
      simp
    _ = ∑ Z, ∑ J ∈ (box Z).powerset, ∑ i ∈ A, charge i Z J := by
      rw [sum_comm]
      exact sum_congr rfl fun _ _ => sum_comm
    _ ≤ ∑ Z, 2^R * prob b Z := sum_le_sum fun Z _ => atZ Z
    _ = _ := by
      rw [← mul_sum, total, mul_one, ← mul_pow]
      norm_num

#print axioms total
#print axioms enlarge
#print axioms loss

end ProductCheck
