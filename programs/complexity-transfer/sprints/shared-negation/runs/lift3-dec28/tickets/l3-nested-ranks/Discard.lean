import Mathlib.Tactic

/-! Subset tails for two passes of deletion. First expose the endpoints, then
expose ordered-pair randomness, whose distribution may depend on all endpoints. -/
namespace NestedDiscard

open Finset
variable {ι E F : Type*} [DecidableEq ι]

noncomputable def hit (K D : Finset ι) : ℝ := if K ⊆ D then 1 else 0

theorem hit_nonneg (K D : Finset ι) : 0 ≤ hit K D := by
  unfold hit
  split <;> norm_num

theorem split_union (K A B : Finset ι) :
    hit K (A ∪ B) ≤ ∑ L ∈ K.powerset, hit L A * hit (K \ L) B := by
  have h₀ : ∀ L ∈ K.powerset, 0 ≤ hit L A * hit (K \ L) B :=
    fun _ _ => mul_nonneg (hit_nonneg _ _) (hit_nonneg _ _)
  by_cases h : K ⊆ A ∪ B
  · have left : K ∩ A ⊆ A := inter_subset_right
    have right : K \ (K ∩ A) ⊆ B := by
      intro i hi
      obtain ⟨hk, h'⟩ := mem_sdiff.mp hi
      exact (mem_union.mp (h hk)).resolve_left (fun ha => h' (mem_inter.mpr ⟨hk, ha⟩))
    have hl : K ∩ A ∈ K.powerset := mem_powerset.mpr inter_subset_left
    simpa only [hit, if_pos left, if_pos right, if_pos h, one_mul] using single_le_sum h₀ hl
  · simpa [hit, h] using sum_nonneg h₀

theorem conditional (A K : Finset ι) (Y : Finset F) (q : F → ℝ)
    (hq : ∀ j ∈ Y, 0 ≤ q j) (B : F → Finset ι) (c : ℝ)
    (late : ∀ J, ∑ j ∈ Y, q j * hit J (B j) ≤ c ^ J.card) :
    ∑ j ∈ Y, q j * hit K (A ∪ B j) ≤ ∑ L ∈ K.powerset, hit L A * c ^ (K \ L).card := by
  calc
    _ ≤ ∑ j ∈ Y, ∑ L ∈ K.powerset, hit L A * (q j * hit (K \ L) (B j)) := by
      apply sum_le_sum
      intro j hj
      apply (mul_le_mul_of_nonneg_left (split_union K A (B j)) (hq j hj)).trans
      rw [mul_sum]
      apply le_of_eq
      exact sum_congr rfl (fun _ _ => mul_left_comm _ _ _)
    _ ≤ _ := by
      rw [sum_comm]
      apply sum_le_sum
      intro L _
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left (late _) (hit_nonneg _ _)

/-- Arbitrary correlation inside a deleted center is allowed. -/
theorem combine (K : Finset ι) (X : Finset E) (Y : Finset F)
    (p : E → ℝ) (q : E → F → ℝ)
    (hp : ∀ i ∈ X, 0 ≤ p i) (hq : ∀ i ∈ X, ∀ j ∈ Y, 0 ≤ q i j)
    (A : E → Finset ι) (B : E → F → Finset ι) (b c : ℝ) (hc : 0 ≤ c)
    (early : ∀ L, ∑ i ∈ X, p i * hit L (A i) ≤ b ^ L.card)
    (late : ∀ i ∈ X, ∀ J, ∑ j ∈ Y, q i j * hit J (B i j) ≤ c ^ J.card) :
    ∑ i ∈ X, p i * (∑ j ∈ Y, q i j * hit K (A i ∪ B i j)) ≤ (b+c)^K.card := by
  calc
    _ ≤ ∑ i ∈ X, ∑ L ∈ K.powerset, (p i * hit L (A i)) * c ^ (K \ L).card := by
      apply sum_le_sum
      intro i hi
      apply (mul_le_mul_of_nonneg_left
        (conditional _ _ Y _ (hq i hi) (B i) c (late i hi)) (hp i hi)).trans
      rw [mul_sum]
      apply le_of_eq
      exact sum_congr rfl (fun _ _ => (mul_assoc _ _ _).symm)
    _ ≤ ∑ L ∈ K.powerset, b ^ L.card * c ^ (K \ L).card := by
      rw [sum_comm]
      apply sum_le_sum
      intro L _
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right (early _) (pow_nonneg hc _)
    _ = _ := by
      simpa using (prod_add (fun _ : ι => b) (fun _ => c) K).symm

theorem discard (I : Finset ι) (k : ℕ) (X : Finset E) (p : E → ℝ)
    (hp : ∀ i ∈ X, 0 ≤ p i) (A : E → Finset ι) (hA : ∀ i ∈ X, A i ⊆ I)
    (b : ℝ) (tails : ∀ L, ∑ i ∈ X, p i * hit L (A i) ≤ b ^ L.card) :
    ∑ i ∈ X, p i * (if k ≤ (A i).card then 1 else 0) ≤ I.card.choose k * b^k := by
  calc
    _ ≤ ∑ i ∈ X, ∑ L ∈ powersetCard k I, p i * hit L (A i) := by
      apply sum_le_sum
      intro i hi
      rw [← mul_sum]
      apply mul_le_mul_of_nonneg_left _ (hp i hi)
      have h₀ : ∀ L ∈ powersetCard k I, 0 ≤ hit L (A i) := fun _ _ => hit_nonneg _ _
      split
      · rename_i h
        obtain ⟨L, hL, hl⟩ := exists_subset_card_eq h
        have hli := mem_powersetCard.mpr ⟨hL.trans (hA i hi), hl⟩
        simpa [hit, hL] using single_le_sum h₀ hli
      · exact sum_nonneg h₀
    _ ≤ ∑ _L ∈ powersetCard k I, b^k := by
      rw [sum_comm]
      apply sum_le_sum
      intro L hL
      simpa [(mem_powersetCard.mp hL).2] using tails L
    _ = _ := by simp [card_powersetCard]

theorem half_threshold {k x y : ℕ} (hx : x < (k+1)/2) (hy : y < (k+1)/2) :
    x+y < k := by omega

#print axioms combine
#print axioms discard
#print axioms half_threshold
end NestedDiscard
