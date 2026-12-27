import Fragments

/-! Two independent samples, with inclusion rates 1/4 and 1/3.
Their union is uniform. Small is the sole external spread input. -/
namespace Posterior
open Finset

section Combine
variable {U : Type} [Fintype U] [DecidableEq U]

def cost (B : Finset (Finset U)) (W : Finset U) : ℕ :=
  ∑ V ∈ univ.filter (fun V => V ∪ W ∈ B), raw 2 V

lemma trivialCost (B : Finset (Finset U)) (W : Finset U) :
    cost B W ≤ 3 ^ Fintype.card U :=
  (sum_le_sum_of_subset (filter_subset _ _)).trans_eq (totalRaw 2)

lemma convolution (Q : Finset U) :
    (∑ W : Finset U, weight W * (∑ V, if V ∪ W = Q then raw 2 V else 0)) =
    6^Fintype.card U := by
  simp_rw [rawPlanted]
  have point (W : Finset U) :
      weight W * (raw 2 Q * (if W ⊆ Q then (2+1)^W.card else 0)) =
      if W ∈ Q.powerset then raw 2 Q * 3^Fintype.card U else 0 := by
    by_cases h : W ⊆ Q
    · rw [if_pos h,if_pos (mem_powerset.mpr h),mul_left_comm]
      rw [show (2:ℕ)+1=3 from rfl]
      unfold weight raw
      rw [← pow_add,Nat.sub_add_cancel (card_le_univ W)]
    · simp [mem_powerset,h]
  simp_rw [point]
  rw [← sum_filter,filter_mem_eq_inter,univ_inter,sum_const_nat (fun _ _ => rfl), card_powerset]
  unfold raw
  rw [← mul_assoc,← pow_add,Nat.add_sub_of_le (card_le_univ Q),← mul_pow]
  rfl

lemma fair (B : Finset (Finset U)) :
    (∑ W, weight W * cost B W) = 6^Fintype.card U * B.card := by
  have expand (W : Finset U) :
      cost B W = ∑ Q ∈ B, ∑ V, if V ∪ W = Q then raw 2 V else 0 := by
    rw [sum_comm]
    simp [cost,sum_filter]
  simp_rw [expand,mul_sum]
  rw [sum_comm]
  have eq (Q : Finset U) :
      (∑ W : Finset U, ∑ V : Finset U, weight W *
        (if V ∪ W = Q then raw 2 V else 0)) = 6^Fintype.card U := by
    simp_rw [← mul_sum]
    exact convolution Q
  simp_rw [eq]
  rw [sum_const_nat (fun _ _ => rfl),mul_comm]
end Combine

variable {I M : Type} [Fintype I] [DecidableEq I] [DecidableEq M]

def Spread (A : Finset (Row I M)) (F : Row I M → Cells I M) (R : ℕ) :=
  ∀ D : Cells I M, (A.filter fun x => D ⊆ F x).card * R^D.card ≤ A.card

def selected (x : Row I M) : Cells I M :=
  univ.image fun i => (i,(x i).1)

lemma forgetSign (x : Row I M) : demand x ⊆ selected x :=
  image_mono _ (subset_univ _)

variable {A G : Finset (Row I M)} {k R E : ℕ}

lemma inheritSpread (sp : Spread A selected (2*R))
    (sub : G ⊆ A) (large : A.card ≤ 2*G.card)
    (F : Row I M → Cells I M) (inc : ∀ x ∈ G, F x ⊆ demand x) :
    Spread G F R := by
  intro D
  by_cases e : D = ∅
  · simp [e]
  have le : (G.filter fun x => D ⊆ F x) ⊆ A.filter fun x => D ⊆ selected x := by
    intro x hx
    obtain ⟨xg,df⟩ := mem_filter.mp hx
    exact mem_filter.mpr ⟨sub xg,df.trans ((inc x xg).trans (forgetSign x))⟩
  have pow : 2 ≤ 2^D.card := by
    exact le_self_pow₀ (by decide) (card_pos.mpr (nonempty_iff_ne_empty.mpr e)).ne'
  apply Nat.le_of_mul_le_mul_left _ (by decide : 0 < 2)
  rw [← mul_assoc 2]
  apply le_trans _ ((sp D).trans large)
  rw [mul_pow,← mul_assoc,mul_comm _ (2^D.card)]
  exact Nat.mul_le_mul_right _ (Nat.mul_le_mul pow (card_le_card le))

variable [Fintype M]

/-- The list formulation of CCC 2025 Lemma 13 used on the second draw,
after adding private tags. The tolerance is 1/(4E). -/
def Small (I M : Type) [Fintype I] [Fintype M] [DecidableEq I] [DecidableEq M]
    (k R E : ℕ) :=
  ∀ (G : Finset (Row I M)) (T : Row I M → Cells I M), G.Nonempty →
    (∀ x ∈ G, (T x).card < k) → Spread G T R →
    4*E * (∑ V ∈ (univ : Finset (Cells I M)).filter
      (fun V => ∀ x ∈ G, ¬ T x ⊆ V), raw 2 V) ≤ 3^Fintype.card (I × M)

lemma second {B : Finset (Cells I M)} (miss : ∀ Q ∈ B, ∀ x ∈ A, ¬ demand x ⊆ Q)
    (small : Small I M k R E) (sp : Spread A selected (2*R)) (an : A.Nonempty)
    {W : Cells I M} (ok : W ∉ failed A k) :
    4*E * cost B W ≤ 3^Fintype.card (I × M) := by
  classical
  let G := good A k W
  have large : A.card ≤ 2*G.card :=
    le_of_not_gt (fun h => ok (mem_filter.mpr ⟨mem_univ _,h⟩))
  have gn : G.Nonempty := card_pos.mp (by have := card_pos.mpr an; omega)
  have pick (x) : ∃ y, x ∈ G →
      y ∈ A ∧ demand y \ W ⊆ demand x ∧ (demand y \ W).card < k := by
    by_cases hx : x ∈ G
    · obtain ⟨y,hy⟩ := witness A k W x hx
      exact ⟨y,fun _ => hy⟩
    · exact ⟨x,fun h => False.elim (hx h)⟩
  choose u hu using pick
  let T := fun x => demand (u x) \ W
  have inc (x) (hx : x ∈ G) : T x ⊆ demand x := (hu x hx).2.1
  have bound := small G T gn (fun x hx => (hu x hx).2.2)
    (inheritSpread sp sdiff_subset large T inc)
  apply le_trans _ bound
  apply Nat.mul_le_mul_left
  apply sum_le_sum_of_subset
  intro V hv
  refine mem_filter.mpr ⟨mem_univ _,?_⟩
  intro x hx cover
  apply miss _ (mem_filter.mp hv).2 _ (hu x hx).1
  intro d hd
  by_cases h : d ∈ W
  · exact mem_union_right _ h
  · exact mem_union_left _ (cover (mem_sdiff.mpr ⟨hd,h⟩))

/-- Restrict the ambient experiment to the row family only after
bounding the bad set, paying the reciprocal of its density once. -/
lemma exceptional (big : 16 ≤ Fintype.card M) (an : A.Nonempty)
    (budget : 4*E * Fintype.card (Row I M) ≤ 2^k * A.card) :
    2*E * (∑ W ∈ failed A k, weight W) ≤ 4^Fintype.card (I × M) := by
  let X := Fintype.card (Row I M)
  let F := ∑ W ∈ failed A k, weight W
  have pos : 0 < X := (card_pos.mpr an).trans_le (card_le_univ A)
  apply Nat.le_of_mul_le_mul_right _ (show 0 < 2*X by positivity)
  calc
    _ = 4*E * X * F := by unfold F; ring
    _ ≤ 2^k * A.card * F := Nat.mul_le_mul_right _ budget
    _ = 2^k * (F * A.card) := by ring
    _ ≤ 2 * (4^Fintype.card (I × M) * X) := short A k big
    _ = _ := by ring

theorem positive {B : Finset (Cells I M)} (miss : ∀ Q ∈ B, ∀ x ∈ A, ¬ demand x ⊆ Q)
    (small : Small I M k R E) (sp : Spread A selected (2*R)) (an : A.Nonempty)
    (big : 16 ≤ Fintype.card M) (budget : 4*E * Fintype.card (Row I M) ≤ 2^k * A.card) :
    4*E * B.card ≤ 3 * 2^Fintype.card (I × M) := by
  let N := Fintype.card (I × M)
  let F := failed A k
  have point (W : Cells I M) :
      4*E * (weight W * cost B W) ≤
      (weight W + 4*E * (if W ∈ F then weight W else 0)) * 3^N := by
    by_cases h : W ∈ F
    · rw [if_pos h,add_mul,← mul_assoc]
      exact le_add_left (Nat.mul_le_mul_left _ (trivialCost B W))
    · rw [if_neg h,mul_zero,add_zero,mul_left_comm]
      exact Nat.mul_le_mul_left _ (second miss small sp an h)
  have all := sum_le_sum (s := univ) (fun W _ => point W)
  rw [← mul_sum,fair,← sum_mul,sum_add_distrib,drawTotal,← mul_sum,← sum_filter,
    filter_mem_eq_inter,univ_inter] at all
  have err : 2*E * (∑ W ∈ F, weight W) ≤ 4^N := exceptional big an budget
  have lim : 4^N + 4*E * (∑ W ∈ F, weight W) ≤ 3 * 4^N := by linarith only [err]
  apply Nat.le_of_mul_le_mul_left _ (show 0 < 6^N by positivity)
  calc
    _ = 4*E * (6^N * B.card) := by ring
    _ ≤ _ := all
    _ ≤ 3 * 4^N * 3^N := Nat.mul_le_mul_right _ lim
    _ = _ := by
      rw [mul_assoc,← mul_pow, mul_left_comm (6^N),← mul_pow]
      rfl

#print axioms fair
#print axioms second
#print axioms positive
end Posterior
