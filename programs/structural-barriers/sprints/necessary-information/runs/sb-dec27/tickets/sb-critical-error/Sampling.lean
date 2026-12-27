import Packing
import Mathlib.Logic.Equiv.Fintype
import Mathlib.Data.Fintype.Perm
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! Exact finite sampling without replacement. The permutation sends an
address position to its slot. The seed is uniform over all permutations. -/
namespace Critical
open Finset
variable {I : Type} [Fintype I] [DecidableEq I]

theorem transport (D S : Finset I) (eq : D.card = S.card) :
    ∃ σ : Equiv.Perm I, D.image σ = S := by
  have h : Fintype.card {x // x ∈ D} = Fintype.card {x // x ∈ S} := by simpa using eq
  let f := Fintype.equivOfCardEq h
  let g : {x // x ∉ D} ≃ {x // x ∉ S} := Fintype.equivOfCardEq (by
    rw [Fintype.card_subtype_compl,Fintype.card_subtype_compl,h])
  let σ := Equiv.subtypeCongr f g
  refine ⟨σ,eq_of_subset_of_card_le ?_ (by rw [card_image_of_injective _ σ.injective,eq])⟩
  intro y hy
  obtain ⟨x,hx,rfl⟩ := mem_image.mp hy
  have a : σ x = (f ⟨x,hx⟩).val := by simp [σ,Equiv.subtypeCongr,hx]
  rw [a]
  exact (f ⟨x,hx⟩).property

def fibre (D S : Finset I) := univ.filter fun σ : Equiv.Perm I => D.image σ = S

theorem same (D S T : Finset I) (eq : S.card = T.card) :
    (fibre D S).card ≤ (fibre D T).card := by
  obtain ⟨π,hπ⟩ := transport S T eq
  refine card_le_card_of_injOn (fun σ => Equiv.trans σ π) ?_ ?_
  · intro σ hσ
    refine mem_filter.mpr ⟨mem_univ _,?_⟩
    rw [← (mem_filter.mp hσ).2] at hπ
    rw [image_image] at hπ
    exact hπ
  intro σ _ τ _ eq
  exact Equiv.ext fun x => π.injective (Equiv.congr_fun eq x)

theorem ratio (g n k : ℕ) (le : g ≤ n) :
    g.choose k * n^k ≤ n.choose k * g^k := by
  apply Nat.le_of_mul_le_mul_left (c := k.factorial) _ (Nat.factorial_pos _)
  rw [← mul_assoc,← mul_assoc,← Nat.descFactorial_eq_factorial_mul_choose,
      ← Nat.descFactorial_eq_factorial_mul_choose]
  induction k with
  | zero => simp
  | succ k ih =>
    have one : (g-k)*n ≤ (n-k)*g := by
      rw [Nat.sub_mul,Nat.sub_mul,mul_comm n g]
      exact Nat.sub_le_sub_left (Nat.mul_le_mul_left k le) _
    rw [Nat.descFactorial_succ,Nat.descFactorial_succ,pow_succ,pow_succ]
    exact (by simpa only [mul_assoc,mul_left_comm,mul_comm] using Nat.mul_le_mul one ih)

def intoSlots (D G : Finset I) :=
  univ.filter fun σ : Equiv.Perm I => D.image σ ⊆ G

theorem sample (D G : Finset I) :
    (intoSlots D G).card * (Fintype.card I)^D.card ≤
      Fintype.card (Equiv.Perm I) * G.card^D.card := by
  let n := Fintype.card I
  let k := D.card
  let all := (univ : Finset I).powersetCard k
  have dim (σ : Equiv.Perm I) : (D.image σ).card = k :=
    card_image_of_injective _ σ.injective
  have maps : Set.MapsTo (fun σ : Equiv.Perm I => D.image σ)
      ↑(univ : Finset (Equiv.Perm I)) ↑all :=
    fun σ _ => mem_powersetCard.mpr ⟨subset_univ _,dim σ⟩
  have mass : ∑ T ∈ all, (fibre D T).card = Fintype.card (Equiv.Perm I) :=
    (card_eq_sum_card_fiberwise maps).symm.trans card_univ
  have per (S) (hs : S ∈ G.powersetCard k) :
      (fibre D S).card * n.choose k ≤ Fintype.card (Equiv.Perm I) := by
    rw [← mass,show n.choose k = all.card by simp [all,n],mul_comm]
    simpa only [sum_const,nsmul_eq_mul,Nat.cast_id] using sum_le_sum (s := all)
      (fun T ht => same D S T ((mem_powersetCard.mp hs).2.trans (mem_powersetCard.mp ht).2.symm))
  have restricted : Set.MapsTo (fun σ : Equiv.Perm I => D.image σ)
      ↑(intoSlots D G) ↑(G.powersetCard k) :=
    fun σ hσ => mem_powersetCard.mpr ⟨(mem_filter.mp hσ).2,dim σ⟩
  have bound : (intoSlots D G).card * n.choose k ≤ G.card.choose k *
      Fintype.card (Equiv.Perm I) := by
    rw [card_eq_sum_card_fiberwise restricted,sum_mul,← card_powersetCard]
    refine (sum_le_card_nsmul _ _ (Fintype.card (Equiv.Perm I)) ?_).trans_eq (by simp)
    intro S hs
    exact (Nat.mul_le_mul_right _ (card_le_card
      (filter_subset_filter _ (subset_univ (intoSlots D G))))).trans (per S hs)
  have pos : 0 < n.choose k := Nat.choose_pos (card_le_univ _)
  apply Nat.le_of_mul_le_mul_right (c := n.choose k) _ pos
  change _ * n^k * _ ≤ _ * G.card^k * _
  calc
    _ = (intoSlots D G).card * n.choose k * n^k := by ring
    _ ≤ G.card.choose k * Fintype.card (Equiv.Perm I) * n^k := Nat.mul_le_mul_right _ bound
    _ = Fintype.card (Equiv.Perm I) * (G.card.choose k * n^k) := by ring
    _ ≤ Fintype.card (Equiv.Perm I) * (n.choose k * G.card^k) :=
      Nat.mul_le_mul_left _ (ratio _ _ _ (card_le_univ _))
    _ = _ := by ring

#print axioms sample
end Critical
