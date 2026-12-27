import Mixtures

/-! Unnormalized counting for a quarter-density first draw.
Compute the product likelihood under the ambient law BEFORE conditioning on A. -/
namespace Posterior
open Finset

section FirstDraw
variable {U : Type} [Fintype U]

def raw (a : ℕ) (W : Finset U) : ℕ := a^(Fintype.card U - W.card)

variable [DecidableEq U]

lemma totalRaw (a : ℕ) : (∑ W : Finset U, raw a W) = (a+1)^Fintype.card U := by
  have h := prod_add (fun _ : U => (1:ℕ)) (fun _ => a) univ
  simpa [raw,prod_const,card_sdiff (subset_univ _),Nat.add_comm 1 a] using h.symm

lemma rawPlanted (a : ℕ) (P Q : Finset U) :
    (∑ W : Finset U, if W ∪ P = Q then raw a W else 0) =
    raw a Q * (if P ⊆ Q then (a+1)^P.card else 0) := by
  by_cases hp : P ⊆ Q
  · have expand : (a+1)^P.card = ∑ T ∈ P.powerset, a^T.card := by
      simpa using (prod_add_one (f := fun _ : U => a) P)
    rw [← sum_filter,if_pos hp,expand,mul_sum]
    symm
    apply sum_bij' (fun T _ => Q \ T) (fun W _ => Q \ W)
    · intro T ht
      have sub := mem_powerset.mp ht
      refine mem_filter.mpr ⟨mem_univ _,Subset.antisymm ?_ ?_⟩
      · exact union_subset sdiff_subset hp
      · intro a ha
        by_cases e : a ∈ T
        · exact mem_union_right _ (sub e)
        · exact mem_union_left _ (mem_sdiff.mpr ⟨ha,e⟩)
    · intro W hw
      have eq := (mem_filter.mp hw).2
      apply mem_powerset.mpr
      intro a ha
      obtain ⟨aq,aw⟩ := mem_sdiff.mp ha
      rw [← eq] at aq
      exact (mem_union.mp aq).resolve_left aw
    · intro T ht
      exact Finset.sdiff_sdiff_eq_self ((mem_powerset.mp ht).trans hp)
    · intro W hw
      apply Finset.sdiff_sdiff_eq_self
      rw [← (mem_filter.mp hw).2]
      exact subset_union_left
    · intro T ht
      have sub := (mem_powerset.mp ht).trans hp
      have := card_le_card sub
      have := card_le_univ Q
      unfold raw
      rw [← pow_add,card_sdiff sub]
      congr 1
      omega
  · rw [if_neg hp,mul_zero]
    apply sum_eq_zero
    intro W _
    apply if_neg
    intro e
    apply hp
    rw [← e]
    exact subset_union_right

abbrev weight (W : Finset U) := raw 3 W

lemma drawTotal : (∑ W : Finset U, weight W) = 4^Fintype.card U := totalRaw 3

lemma planted (P Q : Finset U) :
    (∑ W : Finset U, if W ∪ P = Q then weight W else 0) =
    weight Q * (if P ⊆ Q then 4^P.card else 0) := rawPlanted 3 P Q

end FirstDraw

variable {I M : Type} [Fintype I] [DecidableEq I] [DecidableEq M]
abbrev Row (I M : Type) := I → M × Bool
abbrev Cells (I M : Type) := Finset (I × M)

def active (x : Row I M) := univ.filter fun i => (x i).2 = true

def demand (x : Row I M) : Cells I M := (active x).image fun i => (i,(x i).1)

lemma mem_demand {x : Row I M} {i : I} {j : M} :
    (i,j) ∈ demand x ↔ x i = (j,true) := by
  rcases hx : x i with ⟨a,b⟩
  simp [demand,active,hx,and_comm]

def likelihood (Q : Cells I M) (i : I) (a : M × Bool) : ℕ :=
  if a.2 = true then (if (i,a.1) ∈ Q then 4 else 0) else 1

lemma joint (x : Row I M) (Q : Cells I M) :
    (∏ i, likelihood Q i (x i)) = if demand x ⊆ Q then 4^(demand x).card else 0 := by
  by_cases h : demand x ⊆ Q
  · have eq (i : I) : likelihood Q i (x i) = if (x i).2 = true then 4 else 1 := by
      unfold likelihood
      split
      · rename_i e
        have hit : (i,(x i).1) ∈ demand x :=
          mem_image_of_mem (fun j => (j,(x j).1)) (mem_filter.mpr ⟨mem_univ i,e⟩)
        exact if_pos (h hit)
      · rfl
    have size : (demand x).card = (active x).card :=
      card_image_of_injective _ (fun _ _ e => congrArg Prod.fst e)
    rw [if_pos h,size]
    simp_rw [eq]
    rw [prod_ite]
    simp [active]
  · rw [if_neg h]
    obtain ⟨⟨i,j⟩,he,miss⟩ := not_subset.mp h
    exact prod_eq_zero (mem_univ i) (by simp [likelihood,mem_demand.mp he,miss])

variable [Fintype M]

omit [Fintype I] in
lemma bounded (big : 16 ≤ Fintype.card M) (Q : Cells I M) (i : I) (a : M × Bool) :
    4 * likelihood Q i a ≤ ∑ b, likelihood Q i b := by
  have low : Fintype.card M ≤ ∑ b, likelihood Q i b := by
    rw [Fintype.sum_prod_type]
    have one (j : M) : 1 ≤ ∑ b, likelihood Q i (j,b) := by
      rw [Fintype.sum_bool]
      simp [likelihood]
    simpa using sum_le_sum (s := univ) (fun j _ => one j)
  apply le_trans _ (big.trans low)
  unfold likelihood
  split_ifs <;> decide

def event (F : Cells I M → Finset (Row I M)) (W : Cells I M) :=
  univ.filter fun x => x ∈ F (W ∪ demand x)

theorem posterior (F : Cells I M → Finset (Row I M)) :
    (∑ W, weight W * (event F W).card) =
      ∑ Q, weight Q * ∑ x ∈ F Q, ∏ i, likelihood Q i (x i) := by
  classical
  have ind (W) : weight W * (event F W).card =
      ∑ x : Row I M, if x ∈ F (W ∪ demand x) then weight W else 0 := by
    rw [← sum_filter,sum_const_nat (fun _ _ => rfl),mul_comm]
    rfl
  have ind' (Q) : weight Q * (∑ x ∈ F Q, ∏ i, likelihood Q i (x i)) =
      ∑ x : Row I M, if x ∈ F Q then (∑ W, if W ∪ demand x = Q then weight W else 0) else 0 := by
    simp_rw [planted, ← joint]
    rw [← sum_filter,mul_sum]
    simp
  simp_rw [ind,ind']
  rw [sum_comm, sum_comm (s := (univ : Finset (Cells I M))) (t := univ)]
  apply sum_congr rfl
  intro x _
  have inner (Q : Cells I M) :
      (if x ∈ F Q then (∑ W, if W ∪ demand x = Q then weight W else 0) else 0) =
      ∑ W, if W ∪ demand x = Q then (if x ∈ F Q then weight W else 0) else 0 := by
    by_cases h : x ∈ F Q <;> simp [h]
  simp_rw [inner]
  rw [sum_comm (s := (univ : Finset (Cells I M))) (t := univ)]
  simp

#print axioms posterior
end Posterior
