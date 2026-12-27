import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Within one schedule any accepting branch may be shared by many donors.
Count ordered pairs sharing at least one branch. Each pair's event
has the schedule's weight only once.
-/
namespace OrbitTrade
open Finset
open scoped Classical
noncomputable section

variable {L q : ℕ}

def active (P : Fin L → Fin q → Prop) (i : Fin L) := ∃ b, P i b
def together (P : Fin L → Fin q → Prop) (e : Fin L × Fin L) :=
  ∃ b, P e.1 b ∧ P e.2 b

theorem surplus (hL : 0 < L) (P : Fin L → Fin q → Prop) :
    2 * #{i | active P i} ≤ 2*q +
      #((univ : Finset (Fin L)).offDiag.filter (together P)) := by
  let A := univ.filter (active P)
  let C := (univ : Finset (Fin L)).offDiag.filter (together P)
  let pick (b : Fin q) := if h : ∃ i, P i b then h.choose else ⟨0,hL⟩
  let T := univ.image pick
  let D := A \ T
  have cardT : T.card ≤ q := card_image_le.trans (by simp)
  have rep (i : Fin L) (hi : i ∈ D) : ∃ j ∈ T, together P (i,j) := by
    obtain ⟨b,hb⟩ := (mem_filter.mp (mem_sdiff.mp hi).1).2
    have ex : ∃ z, P z b := ⟨i,hb⟩
    refine ⟨pick b,mem_image_of_mem _ (mem_univ _),b,hb,?_⟩
    simpa only [pick,dif_pos ex] using ex.choose_spec
  let r (i : Fin L) := if h : i ∈ D then (rep i h).choose else i
  have hr (i : Fin L) (hi : i ∈ D) : r i ∈ T ∧ together P (i,r i) := by
    simpa only [r,dif_pos hi] using (rep i hi).choose_spec
  let U := D.image fun i => (i,r i)
  let V := D.image fun i => (r i,i)
  have dis : Disjoint U V := by
    apply disjoint_left.mpr
    intro e a b
    obtain ⟨i,hi,rfl⟩ := mem_image.mp a
    obtain ⟨j,hj,eq⟩ := mem_image.mp b
    have he : r j = i := congrArg Prod.fst eq
    exact (mem_sdiff.mp hi).2 (he ▸ (hr j hj).1)
  have sub : U ∪ V ⊆ C := by
    intro e h
    rcases mem_union.mp h with h|h
    · obtain ⟨i,hi,rfl⟩ := mem_image.mp h
      have ne : i ≠ r i := fun eq => (mem_sdiff.mp hi).2 (eq.symm ▸ (hr i hi).1)
      exact mem_filter.mpr ⟨mem_offDiag.mpr ⟨mem_univ _,mem_univ _,ne⟩,(hr i hi).2⟩
    · obtain ⟨i,hi,rfl⟩ := mem_image.mp h
      obtain ⟨b,u,v⟩ := (hr i hi).2
      have ne : r i ≠ i := fun eq => (mem_sdiff.mp hi).2 (eq ▸ (hr i hi).1)
      exact mem_filter.mpr ⟨mem_offDiag.mpr ⟨mem_univ _,mem_univ _,ne⟩,b,v,u⟩
  have le := card_le_card sub
  have cu : U.card = D.card := card_image_of_injective _ (fun _ _ e => congrArg Prod.fst e)
  have cv : V.card = D.card := card_image_of_injective _ (fun _ _ e => congrArg Prod.snd e)
  rw [card_union_of_disjoint dis,cu,cv] at le
  have overlap : (A ∩ T).card ≤ q := (card_le_card inter_subset_right).trans cardT
  have eq : D.card + (A ∩ T).card = A.card := card_sdiff_add_card_inter A T
  change 2*A.card ≤ 2*q+C.card
  omega

variable {Ω : Type} [Fintype Ω] (w : Ω → ℝ)

def mass (R : Ω → Prop) := ∑ o ∈ univ.filter R, w o

theorem doubleCount {I : Type} (s : Finset I) (P : Ω → I → Prop) :
    ∑ o, w o * (#{i ∈ s | P o i} : ℝ) =
      ∑ i ∈ s, mass w (fun o => P o i) := by
  unfold mass
  simp_rw [← sum_boole,mul_sum,mul_ite,mul_one,mul_zero,sum_filter]
  exact sum_comm

theorem collision (P : Ω → Fin L → Fin q → Prop)
    (pos : ∀ o, 0 ≤ w o) (tot : ∑ o, w o = 1) (two : 2 ≤ L)
    (comp : ∀ i, 1/2 ≤ mass w (fun o => active (P o) i)) :
    ∃ i j : Fin L, i ≠ j ∧
      (L:ℝ) - 2*q ≤ (L*(L-1:ℝ)) * mass w (fun o => together (P o) (i,j)) := by
  let E := (univ : Finset (Fin L)).offDiag
  let a (o : Ω) := (#{i | active (P o) i} : ℝ)
  let c (o : Ω) := (#{e ∈ E | together (P o) e} : ℝ)
  have epos : E.Nonempty :=
    ⟨(⟨0,by omega⟩,⟨1,by omega⟩),mem_offDiag.mpr ⟨mem_univ _,mem_univ _,by simp⟩⟩
  have ec : (E.card : ℝ) = (L:ℝ)*(L-1) := by
    simp only [E,offDiag_card,card_univ,Fintype.card_fin]
    rw [Nat.cast_sub (Nat.le_mul_of_pos_left L (by omega)),Nat.cast_mul]
    ring
  have ac : (L:ℝ) * (1/2) ≤ ∑ o, w o * a o := by
    unfold a
    rw [doubleCount]
    simpa [sum_const] using sum_le_sum (s := univ) (fun i _ => comp i)
  have cc : (L:ℝ) - 2*q ≤ ∑ o, w o * c o := by
    have aux (o : Ω) : w o * a o * 2 ≤ w o * (2*q:ℝ) + w o * c o := by
      have le : 2 * a o ≤ 2*(q:ℝ)+c o := by
        unfold a c E
        exact_mod_cast surplus (by omega) (P o)
      linarith only [mul_le_mul_of_nonneg_left le (pos o)]
    have h := sum_le_sum (s := univ) (fun o _ => aux o)
    rw [sum_add_distrib,← sum_mul,← sum_mul,tot] at h
    linarith
  let h (e : Fin L × Fin L) := mass w (fun o => together (P o) e)
  have avg : ∑ _e ∈ E, ((L:ℝ)-2*q) ≤ ∑ e ∈ E, (L*(L-1:ℝ)) * h e := by
    rw [sum_const,nsmul_eq_mul,← mul_sum,← ec]
    refine mul_le_mul_of_nonneg_left ?_ (by positivity)
    exact cc.trans_eq (doubleCount w E (fun o => together (P o)))
  obtain ⟨⟨i,j⟩,hm,good⟩ := exists_le_of_sum_le epos avg
  exact ⟨i,j,(mem_offDiag.mp hm).2.2,good⟩

end
end OrbitTrade
#print axioms OrbitTrade.surplus
#print axioms OrbitTrade.doubleCount
#print axioms OrbitTrade.collision
