import Plant

/-! Bad planted rows, first draw accounting and short witnesses.
All sampling is encoded by finite counts. -/
namespace Posterior
open Finset
variable {I M : Type} [Fintype I] [DecidableEq I] [DecidableEq M]
variable (A : Finset (Row I M)) (k : ℕ)

def bad (Q : Cells I M) : Finset (Row I M) :=
  A.filter fun x => demand x ⊆ Q ∧ ∀ y ∈ A, demand y ⊆ Q →
    k ≤ (univ.filter fun i => x i = y i).card

lemma mem_bad (Q : Cells I M) (x : Row I M) :
    x ∈ bad A k Q ↔ x ∈ A ∧ demand x ⊆ Q ∧ ∀ y ∈ A, demand y ⊆ Q →
      k ≤ (univ.filter fun i => x i = y i).card := mem_filter

lemma agree (Q : Cells I M) : Intersects (bad A k Q) k := by
  intro x hx y hy
  exact (mem_filter.mp hx).2.2 y (mem_filter.mp hy).1 (mem_filter.mp hy).2.1

lemma fragment (W : Cells I M) (x y : Row I M) (inQ : demand y ⊆ W ∪ demand x)
    (few : (univ.filter fun i => x i = y i).card < k) :
    demand y \ W ⊆ demand x ∧ (demand y \ W).card < k := by
  have sub : demand y \ W ⊆ demand x := by
    intro u hu
    obtain ⟨uy,uw⟩ := mem_sdiff.mp hu
    exact (mem_union.mp (inQ uy)).resolve_left uw
  refine ⟨sub,lt_of_le_of_lt ?_ few⟩
  apply card_le_card_of_injOn Prod.fst
  · rintro ⟨i,j⟩ h
    exact mem_filter.mpr ⟨mem_univ _,
      (mem_demand.mp (sub h)).trans (mem_demand.mp (mem_sdiff.mp h).1).symm⟩
  · rintro ⟨i,j⟩ hij ⟨a,b⟩ hab eq
    change i = a at eq
    subst a
    exact Prod.ext rfl (congrArg Prod.fst
      ((mem_demand.mp (sub hij)).symm.trans (mem_demand.mp (sub hab))))

variable [Fintype M]

def good (W : Cells I M) := A \ event (bad A k) W

theorem witness (W : Cells I M) (x : Row I M) (hx : x ∈ good A k W) :
    ∃ y ∈ A, demand y \ W ⊆ demand x ∧ (demand y \ W).card < k := by
  obtain ⟨xa,ne⟩ := mem_sdiff.mp hx
  by_contra hn
  apply ne
  refine mem_filter.mpr ⟨mem_univ _,(mem_bad A k _ _).mpr ⟨xa,subset_union_right,?_⟩⟩
  intro y ya yq
  apply le_of_not_gt
  intro few
  exact hn ⟨y,ya,fragment k W x y yq few⟩

theorem rarity (big : 16 ≤ Fintype.card M) :
    2^k * (∑ W, weight W * (event (bad A k) W).card) ≤
      4^Fintype.card (I × M) * Fintype.card (Row I M) := by
  have eq := posterior (fun _ : Cells I M => (univ : Finset (Row I M)))
  have clean (W : Cells I M) :
      event (fun _ : Cells I M => (univ : Finset (Row I M))) W = univ := by
    simp [event]
  simp_rw [clean,card_univ] at eq
  rw [← sum_mul,drawTotal] at eq
  rw [eq,posterior,mul_sum]
  apply sum_le_sum
  intro Q _
  rw [mul_left_comm]
  apply Nat.mul_le_mul_left
  rw [← Fintype.prod_sum (fun i b => likelihood Q i b)]
  exact weighted (agree A k Q) (likelihood Q) (bounded big Q)

def failed : Finset (Cells I M) := univ.filter fun W => 2 * (good A k W).card < A.card

/-- Divide by the full first-draw weight and by |A| to obtain the failure
probability at most 2^(1-k)/density(A), with no conditioning loss in n. -/
theorem short (big : 16 ≤ Fintype.card M) :
    2^k * ((∑ W ∈ failed A k, weight W) * A.card) ≤
      2 * (4^Fintype.card (I × M) * Fintype.card (Row I M)) := by
  have bound : (∑ W ∈ failed A k, weight W) * A.card ≤
      2 * ∑ W, weight W * (event (bad A k) W).card := by
    rw [sum_mul,mul_sum]
    apply le_trans _ (sum_le_sum_of_subset (subset_univ (failed A k)))
    apply sum_le_sum
    intro W hw
    have small := (mem_filter.mp hw).2
    unfold good at small
    have count := card_sdiff_add_card_inter A (event (bad A k) W)
    have le := card_le_card (show A ∩ event (bad A k) W ⊆ event (bad A k) W from inter_subset_right)
    rw [mul_left_comm 2]
    exact Nat.mul_le_mul_left _ (by omega)
  exact (Nat.mul_le_mul_left _ bound).trans
    (by rw [mul_left_comm]; exact Nat.mul_le_mul_left _ (rarity A k big))

#print axioms witness
#print axioms short
end Posterior
