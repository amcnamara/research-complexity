import Layout
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Finset.Max

/-! First successful chunk, membership in the table scan and omissions.
Use an arbitrary bijective encoding by the chunks and the free suffix. -/

namespace Rare
open Finset
open scoped Classical
noncomputable section

variable {I X Y : Type} {T : ℕ}
def zeros (z : X) (a : Fin T → X) := univ.filter fun j => a j = z
def first (z : X) (a : Fin T → X) : ℕ :=
  if h : (zeros z a).Nonempty then ((zeros z a).min' h).val else T

lemma entry (z : X) (a : Fin T → X) (j : Fin T) (h : first z a = j.val) :
    a j = z := by
  unfold first at h
  split at h
  · rename_i hn
    have e : (zeros z a).min' hn = j := Fin.ext h
    rw [← e]
    exact (mem_filter.mp ((zeros z a).min'_mem hn)).2
  omega

lemma absent (z : X) (a : Fin T → X) (h : T ≤ first z a) (j : Fin T) :
    a j ≠ z := by
  intro eq
  have hn : (zeros z a).Nonempty := ⟨j,mem_filter.mpr ⟨mem_univ _,eq⟩⟩
  rw [first,dif_pos hn] at h
  exact (not_le.mpr ((zeros z a).min' hn).isLt) h

section
variable [Fintype I] [Fintype X] [Fintype Y]

theorem bucket (e : I ≃ (Fin T → X) × Y) (z : X) (b : ℕ)
    (fail : (Fintype.card X-1)^T * Fintype.card X ≤ (Fintype.card X)^T) :
    (univ.filter fun i => first z (e i).1 = b).card * Fintype.card X ≤ Fintype.card I := by
  have size : Fintype.card I = Fintype.card X ^ T * Fintype.card Y := by
    rw [Fintype.card_congr e,Fintype.card_prod,Fintype.card_fun,Fintype.card_fin]
  let S := univ.filter fun i => first z (e i).1 = b
  by_cases h : b < T
  · let j : Fin T := ⟨b,h⟩
    let K := (univ : Finset (Fin T)).erase j
    let f := fun i : I => ((fun u : ↥K => (e i).1 u.val),(e i).2)
    have cap : S.card ≤ Fintype.card ((↥K → X) × Y) := by
      rw [← card_univ]
      apply card_le_card_of_injOn f (fun _ _ => mem_univ _)
      intro i hi l hl eq
      apply e.injective
      refine Prod.ext ?_ (by have key := congrArg Prod.snd eq; exact key)
      funext u
      by_cases hu : u = j
      · subst u
        exact (entry z _ j (mem_filter.mp hi).2).trans (entry z _ j (mem_filter.mp hl).2).symm
      exact congrFun (congrArg Prod.fst eq) ⟨u,mem_erase.mpr ⟨hu,mem_univ _⟩⟩
    rw [Fintype.card_prod,Fintype.card_fun,Fintype.card_coe,show K.card = T-1 by simp [K]] at cap
    apply le_trans (Nat.mul_le_mul_right _ cap)
    rw [size,Nat.mul_right_comm,← pow_succ,Nat.sub_add_cancel (by omega : 1 ≤ T)]
  let Z := (univ : Finset X).erase z
  have inside (i : ↥S) (u : Fin T) : (e i).1 u ∈ Z := by
    refine mem_erase.mpr ⟨absent _ _ ?_ _,mem_univ _⟩
    rw [(mem_filter.mp i.property).2]
    omega
  let f := fun i : ↥S => ((fun u : Fin T => (⟨(e i).1 u,inside i u⟩ : ↥Z)),(e i).2)
  have inj : Function.Injective f := by
    intro i l eq
    apply Subtype.ext
    apply e.injective
    refine Prod.ext ?_ (by have key := congrArg Prod.snd eq; exact key)
    funext u
    exact congrArg Subtype.val (congrFun (congrArg Prod.fst eq) u)
  have cap := Fintype.card_le_of_injective f inj
  rw [Fintype.card_prod,Fintype.card_fun,Fintype.card_fin,Fintype.card_coe,Fintype.card_coe,
    show Z.card = Fintype.card X - 1 by simp [Z]] at cap
  apply le_trans (Nat.mul_le_mul_right _ cap)
  rw [size,Nat.mul_right_comm]
  exact Nat.mul_le_mul_right _ fail

theorem limit {t n : ℕ} (e : I ≃ (Fin (trials t) → X) × Y) (z : X) (b : ℕ)
    (ht : 2 ≤ t) (small : t ≤ n) (bits : Fintype.card X = 2^t) (total : Fintype.card I = 2^n) :
    (univ.filter fun i => first z (e i).1 = b).card ≤ 2^(n-t) := by
  have bound := bucket e z b (by rw [bits]; exact all_fail t ht)
  rw [bits,total] at bound
  apply Nat.le_of_mul_le_mul_right _ (Nat.two_pow_pos t)
  rw [Nat.pow_sub_mul_pow 2 small]
  exact bound

end

def scan (order : List I) (B : I → ℕ) (j : I) : List I :=
  order.filter (fun i => decide (B i < B j)) ++
    (j :: order.filter (fun i => decide (B j < B i)))

theorem once [Fintype I] (order : List I) (B : I → ℕ) (i j : I)
    (nd : order.Nodup) (full : ∀ a, a ∈ order)
    (same : B i = B j → j = i) :
    (scan order B j).Nodup ∧ i ∈ scan order B j ∧
    (scan order B j).length + (univ.filter fun a => B a = B j).card = Fintype.card I+1 := by
  have mem (a) : a ∈ scan order B j ↔ B a ≠ B j ∨ a = j := by
    by_cases h : a = j
    · simp [h,scan]
    simp only [scan,List.mem_append,List.mem_filter,decide_eq_true_eq,full,true_and,
      List.mem_cons,h,false_or,or_false]
    omega
  have no : (scan order B j).Nodup := by
    rw [scan,List.nodup_append,List.nodup_cons]
    refine ⟨nd.filter _,⟨by simp,nd.filter _⟩,?_⟩
    intro a ha hb
    simp at ha hb
    rcases hb with eq|⟨_,gt⟩
    · subst a; omega
    omega
  refine ⟨no,(mem i).mpr (or_iff_not_imp_left.mpr fun hn => (same (not_not.mp hn)).symm),?_⟩
  let C := univ.filter fun a => B a = B j
  have eq : (scan order B j).toFinset = (C.erase j)ᶜ := by
    ext a
    simp [mem,C,or_comm]
  rw [← List.toFinset_card_of_nodup no,eq,card_compl,card_erase_of_mem
    (show j ∈ C by simp [C])]
  have h : 0 < C.card := card_pos.mpr ⟨j,by simp [C]⟩
  have le := card_le_univ C
  change _ + C.card = _
  omega

#print axioms limit
#print axioms once
end
end Rare
