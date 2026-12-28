import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Powerset

/-! An exact prediction of k hidden bits can hold on at most a 2^(-k)
fraction of tables, even when the chosen locations vary with the exterior. -/
namespace Revisit
open Finset
open scoped Classical
noncomputable section
abbrev Table (I : Type) := I → Bool

structure Trial (I : Type) where
  ask : Table I → Finset I
  say : Table I → Table I
  stable : ∀ x y, (∀ i, i ∉ ask x → x i = y i) → ask x = ask y ∧ say x = say y

namespace Trial
variable {I : Type} [Fintype I] [DecidableEq I] (T : Trial I)

def correct (x : Table I) := ∀ i ∈ T.ask x, T.say x i = x i
def hit (k : ℕ) := univ.filter fun x => T.correct x ∧ k ≤ (T.ask x).card
def box (x : Table I) := univ.filter fun y : Table I => ∀ i, i ∉ T.ask x → x i = y i

lemma room (x : Table I) : 2^(T.ask x).card ≤ (T.box x).card := by
  let inject : (↥(T.ask x) → Bool) → ↥(T.box x) := fun f =>
    ⟨fun i => if h : i ∈ T.ask x then f ⟨i,h⟩ else x i,
      mem_filter.mpr ⟨mem_univ _,fun i hi => by simp [hi]⟩⟩
  have h : Function.Injective inject := by
    intro f g eq
    funext i
    have e := congrFun (congrArg Subtype.val eq) i.val
    simpa only [inject,dif_pos i.property] using e
  have card := Fintype.card_le_of_injective _ h
  rwa [Fintype.card_fun,Fintype.card_bool,Fintype.card_coe,Fintype.card_coe] at card

lemma recover {x y : Table I} (valid : T.correct x) (hy : y ∈ T.box x) :
    x = fun i => if i ∈ T.ask y then T.say y i else y i := by
  have out := (mem_filter.mp hy).2
  obtain ⟨ask,say⟩ := T.stable x y out
  rw [← ask,← say]
  funext i
  split
  · exact (valid _ (by assumption)).symm
  exact out _ (by assumption)

theorem cost (k : ℕ) : (T.hit k).card * 2^k ≤ Fintype.card (Table I) := by
  have separate : (↑(T.hit k) : Set (Table I)).PairwiseDisjoint T.box := by
    intro x hx z hz ne
    refine disjoint_left.mpr fun y a b => ne ?_
    exact (T.recover (mem_filter.mp hx).2.1 a).trans
      (T.recover (mem_filter.mp hz).2.1 b).symm
  have lower := sum_le_sum (s := T.hit k) fun x hx =>
    (Nat.pow_le_pow_right (show 0 < (2:ℕ) by decide) (mem_filter.mp hx).2.2).trans (T.room x)
  rw [sum_const,nsmul_eq_mul,Nat.cast_id,← card_biUnion separate] at lower
  exact lower.trans (card_le_univ _)

/-- One table against all proposed exits, with no probability assumption
about how the actual exit is selected. -/
theorem hard {A : Type} [Fintype A] (menu : A → Trial I)
    (k : ℕ) (few : Fintype.card A < 2^k) :
    ∃ x : Table I, ∀ a, (menu a).correct x → ((menu a).ask x).card < k := by
  by_contra! no
  have covered : (univ : Finset (Table I)) ⊆ univ.biUnion (fun a => (menu a).hit k) := by
    intro x _
    obtain ⟨a,yes,many⟩ := no x
    exact mem_biUnion.mpr ⟨a,mem_univ _,mem_filter.mpr ⟨mem_univ _,yes,many⟩⟩
  have h := Nat.mul_le_mul_right (2^k) ((card_le_card covered).trans card_biUnion_le)
  rw [card_univ,sum_mul] at h
  have b := sum_le_sum (s := univ) fun a _ => (menu a).cost k
  rw [sum_const,nsmul_eq_mul,Nat.cast_id,card_univ] at b
  have low := h.trans b
  rw [Nat.mul_comm (Fintype.card (Table I))] at low
  exact not_le_of_gt (Nat.mul_lt_mul_of_pos_right few Fintype.card_pos) low

#print axioms cost
#print axioms hard
end Trial
end
end Revisit
