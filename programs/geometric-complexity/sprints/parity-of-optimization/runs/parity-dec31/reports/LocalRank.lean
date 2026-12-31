import Mathlib.Data.Finite.Prod
import Mathlib.GroupTheory.QuotientGroup.Finite
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.GroupTheory.QuotientGroup.Basic
import Mathlib.GroupTheory.Coset.Card
import Mathlib.Data.Set.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith

/- A finite projection estimate for the local rank argument.
   The fan and circuit reductions are separate written arguments. -/
namespace LocalRank
open Finset
variable {G V : Type} [AddCommGroup G] [AddCommGroup V] [Finite V]

def diff (f : G → V) (a x : G) := f (x + a) - f x

def Quadratic (f : G → V) : Prop :=
  ∀ a x y, diff f a (x+y) - diff f a x = diff f a y - diff f a 0

def Spans (f : G → V) : Prop :=
  ∀ H : AddSubgroup V, (∀ x, f x ∈ H) → ∀ z : V, z ∈ H

theorem smallDir (f : G → V) (two : ∀ z : V, z + z = 0)
    (hq : Quadratic f) (a : G) :
    ∃ H : AddSubgroup V, (∀ x, diff f a x ∈ H) ∧
      Nat.card H ≤ 2 * (Nat.card (Set.range f))^2 := by
  classical
  let d := diff f a
  have rel (x y : G) : d (x+y) = d x + d y - d 0 := by
    change diff f a (x+y) = _
    have he : d (x+y) - d x = d y - d 0 := hq a x y
    exact (sub_eq_iff_eq_add.mp he).trans (by abel)
  let H : AddSubgroup V := {
    carrier := {v | ∃ x, v = d x ∨ v = d x - d 0}
    zero_mem' := ⟨0, Or.inr (sub_self _).symm⟩
    neg_mem' := by
      intro z hz
      rw [show -z = z from neg_eq_of_add_eq_zero_right (two z)]
      exact hz
    add_mem' := by
      rintro _ _ ⟨x, rfl | rfl⟩ ⟨y, rfl | rfl⟩
      · exact ⟨x+y, Or.inr (by rw [rel, sub_sub, two, sub_zero])⟩
      · exact ⟨x+y, Or.inl (by rw [rel]; abel)⟩
      · exact ⟨x+y, Or.inl (by rw [rel]; abel)⟩
      · exact ⟨x+y, Or.inr (by rw [rel]; abel)⟩ }
  refine ⟨H, fun x => ⟨x, Or.inl rfl⟩, ?_⟩
  let read : Bool × Set.range f × Set.range f → V :=
    fun b => b.2.1.val - b.2.2.val - (if b.1 then d 0 else 0)
  have lift (v : H) : ∃ b, read b = v.val := by
    obtain ⟨x, hx | hx⟩ := v.property
    · exact ⟨(false, ⟨_, x+a, rfl⟩, ⟨_, x, rfl⟩), (sub_zero _).trans hx.symm⟩
    · exact ⟨(true, ⟨_, x+a, rfl⟩, ⟨_, x, rfl⟩), hx.symm⟩
  let pick := fun v => (lift v).choose
  have inj : Function.Injective pick := by
    intro v w h
    apply Subtype.ext
    exact (lift v).choose_spec.symm.trans ((congrArg read h).trans (lift w).choose_spec)
  simpa [Nat.card_prod, show Nat.card Bool = 2 by simp [Nat.card_eq_fintype_card], sq]
    using Nat.card_le_card_of_injective pick inj

omit [AddCommGroup G] [AddCommGroup V] in
theorem halves {W : Type} [Finite W] (f : G → V) (π : V → W)
    (pair : ∀ x, ∃ y, π (f y) = π (f x) ∧ f x ≠ f y) :
    2 * Nat.card (Set.range (π ∘ f)) ≤ Nat.card (Set.range f) := by
  classical
  letI := Fintype.ofFinite V
  letI := Fintype.ofFinite W
  let A := (Set.range f).toFinset
  let B := (Set.range (π ∘ f)).toFinset
  have mem (x : G) : f x ∈ A := Set.mem_toFinset.mpr ⟨x, rfl⟩
  have h : Set.MapsTo π ↑A ↑B := by
    intro v hv
    obtain ⟨x,rfl⟩ := Set.mem_toFinset.mp hv
    exact Set.mem_toFinset.mpr ⟨x,rfl⟩
  rw [Nat.card_eq_fintype_card, Nat.card_eq_fintype_card,
    ← Set.toFinset_card, ← Set.toFinset_card]
  change 2 * B.card ≤ A.card
  rw [mul_comm, card_eq_sum_card_fiberwise h, ← smul_eq_mul, ← sum_const]
  apply sum_le_sum
  intro w hw
  obtain ⟨x,rfl⟩ := Set.mem_toFinset.mp hw
  obtain ⟨y, hy, ne⟩ := pair x
  exact one_lt_card.mpr ⟨_, mem_filter.mpr ⟨mem x, rfl⟩, _, mem_filter.mpr ⟨mem y, hy⟩, ne⟩

theorem reduce (f : G → V) (two : ∀ z : V, z + z = 0) (zero : f 0 = 0)
    (hq : Quadratic f) (nz : ∃ a, f a ≠ 0) :
    ∃ H : AddSubgroup V, 2 * Nat.card (Set.range ((QuotientAddGroup.mk' H) ∘ f)) ≤
      Nat.card (Set.range f) ∧ Nat.card H ≤ (2 * (Nat.card (Set.range f))^2)^2 := by
  classical
  obtain ⟨a, ha⟩ := nz
  have alt : ∃ b, ∀ x, diff f a x ≠ 0 ∨ diff f a (x + b) ≠ 0 := by
    by_cases all : ∀ x, diff f a x ≠ 0
    · exact ⟨0, fun x => Or.inl (all x)⟩
    push_neg at all
    obtain ⟨b,hb⟩ := all
    refine ⟨b, fun x => or_iff_not_imp_left.mpr fun hx => ?_⟩
    have he := hq a x b
    rw [not_not.mp hx, hb, sub_zero, zero_sub] at he
    rw [he, neg_ne_zero]
    simpa [diff,zero] using ha
  obtain ⟨b,hb⟩ := alt
  obtain ⟨A, hA, cA⟩ := smallDir f two hq a
  obtain ⟨B, hB, cB⟩ := smallDir f two hq b
  let H := A ⊔ B
  letI : Finite (V ⧸ H) := Finite.of_surjective _ (QuotientAddGroup.mk'_surjective H)
  refine ⟨H, halves f _ ?_, ?_⟩
  · have pa (x) : (QuotientAddGroup.mk' H) (f (x+a)) = (QuotientAddGroup.mk' H) (f x) :=
      QuotientAddGroup.eq_iff_sub_mem.mpr ((show A ≤ H from le_sup_left) (hA x))
    have pb (x) : (QuotientAddGroup.mk' H) (f (x+b)) = (QuotientAddGroup.mk' H) (f x) :=
      QuotientAddGroup.eq_iff_sub_mem.mpr ((show B ≤ H from le_sup_right) (hB x))
    intro x
    rcases hb x with h | h
    · exact ⟨x+a, pa x, (sub_ne_zero.mp h).symm⟩
    by_cases he : f x = f (x+b)
    · exact ⟨x+b+a, (pa _).trans (pb x), fun hh => (sub_ne_zero.mp h) (hh.symm.trans he)⟩
    · exact ⟨x+b, pb x, he⟩
  · let plus : A × B → H := fun p => ⟨p.1.val + p.2.val,
      AddSubgroup.mem_sup.mpr ⟨_, p.1.property, _, p.2.property, rfl⟩⟩
    have onto : Function.Surjective plus := by
      intro v
      obtain ⟨y,hy,z,hz,he⟩ := AddSubgroup.mem_sup.mp v.property
      exact ⟨(⟨y,hy⟩,⟨z,hz⟩), Subtype.ext he⟩
    exact (Nat.card_le_card_of_surjective plus onto).trans
      (by rw [Nat.card_prod, sq (2 * _)]; exact Nat.mul_le_mul cA cB)

theorem quadraticImage (k : ℕ) (f : G → V) (two : ∀ z : V, z + z = 0)
    (zero : f 0 = 0) (hq : Quadratic f) (gen : Spans f)
    (size : Nat.card (Set.range f) ≤ 2^k) :
    Nat.card V ≤ 2^(2*k*(k+2)) := by
  classical
  induction k generalizing V with
  | zero =>
    have pos : 0 < Nat.card (Set.range f) := Nat.card_pos
    rw [pow_zero] at size
    have sub := (Nat.card_eq_one_iff_unique.mp (by omega : Nat.card (Set.range f) = 1)).1
    have hz (x) : f x ∈ (⊥ : AddSubgroup V) := by
      have he := sub.elim (⟨_, x, rfl⟩ : Set.range f) ⟨_, 0, rfl⟩
      exact (congrArg Subtype.val he).trans zero
    haveI : Subsingleton V := ⟨fun v w =>
      (show v = 0 from gen _ hz v).trans (show w = 0 from gen _ hz w).symm⟩
    simp [Nat.card_unique]
  | succ k ih =>
    by_cases nz : ∃ a, f a ≠ 0
    case neg =>
      push_neg at nz
      have hz (x) : f x ∈ (⊥ : AddSubgroup V) := nz x
      haveI : Subsingleton V := ⟨fun v w =>
        (show v = 0 from gen _ hz v).trans (show w = 0 from gen _ hz w).symm⟩
      rw [Nat.card_unique]
      exact Nat.one_le_pow _ _ (by decide)
    obtain ⟨H, small, cost⟩ := reduce f two zero hq nz
    let π := QuotientAddGroup.mk' H
    have onto := QuotientAddGroup.mk'_surjective H
    letI : Finite (V ⧸ H) := Finite.of_surjective _ onto
    have e : ∀ z : V ⧸ H, z + z = 0 := by
      intro z
      obtain ⟨v,rfl⟩ := onto z
      rw [← map_add, two, map_zero]
    have q : Quadratic (π ∘ f) := by
      intro a x y
      simpa only [diff, Function.comp_apply, map_sub] using congrArg π (hq a x y)
    have s : Spans (π ∘ f) := by
      intro J mem z
      obtain ⟨v,rfl⟩ := onto z
      exact gen (J.comap π) mem v
    have sz : Nat.card (Set.range (π ∘ f)) ≤ 2^k := by
      rw [pow_succ] at size
      exact Nat.le_of_mul_le_mul_left (small.trans (by rw [mul_comm]; exact size)) (by decide)
    have step := ih (π ∘ f) e (by simp [zero]) q s sz
    rw [AddSubgroup.card_eq_card_quotient_mul_card_addSubgroup H]
    calc
      _ ≤ 2^(2*k*(k+2)) * (2 * (2^(k+1))^2)^2 :=
        Nat.mul_le_mul step (cost.trans (Nat.pow_le_pow_left
          (Nat.mul_le_mul_left 2 (Nat.pow_le_pow_left size 2)) 2))
      _ = _ := by
        rw [← pow_mul, ← pow_succ', ← pow_mul, ← pow_add]
        congr 1
        nlinarith

#print axioms smallDir
#print axioms halves
#print axioms reduce
#print axioms quadraticImage
end LocalRank
