import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Incidence count for directions.md. The two replay implications are
hypotheses. No randomness or independence across neighbours is needed. -/
namespace Directions
open Finset
open scoped Classical
noncomputable section
variable {X I R : Type} [Fintype X] [Fintype I]

/-- Flipping a fixed bit permutes the cube. -/
theorem count (flip : I → X → X) (rev : ∀ i, Function.Involutive (flip i))
    (out : X → Finset I) :
    (∑ x, (out x).card) =
      ∑ y, (univ.filter fun i => i ∈ out (flip i y)).card := by
  have f (A : Finset I) : A.card = ∑ i : I, if i ∈ A then 1 else (0 : ℕ) := by
    rw [← sum_filter, sum_const, smul_eq_mul, mul_one]
    congr 1
    ext
    simp
  have z (y : X) :
      (univ.filter fun i => i ∈ out (flip i y)).card =
        ∑ i : I, if i ∈ out (flip i y) then 1 else (0 : ℕ) := by
    rw [← sum_filter, sum_const, smul_eq_mul, mul_one]
  simp_rw [z]
  conv_lhs => arg 2; ext x; rw [f]
  rw [sum_comm, sum_comm (s := (univ : Finset X))]
  refine sum_congr rfl fun i _ => ?_
  let p : Equiv X X := ⟨flip i, flip i, rev i, rev i⟩
  exact (Equiv.sum_comp p (fun x => if i ∈ out x then 1 else (0 : ℕ))).symm

/-- At a singleton the same padded name replays. Otherwise the extra
source must disappear, so its post-setup test has to read the flip. -/
theorem incidence (flip : I → X → X) (rev : ∀ i, Function.Involutive (flip i))
    (good single : Finset X) (free sourceRead : X → Finset I) (r q : ℕ)
    (size : ∀ x, (free x).card = r)
    (sourceSize : ∀ y ∉ single, (sourceRead y).card ≤ 4*q)
    (failed : ∀ x ∈ good, ∀ i ∈ free x, flip i x ∉ good)
    (same : ∀ x ∈ good, ∀ i ∈ free x, flip i x ∈ single → free x = free (flip i x))
    (kill : ∀ x ∈ good, ∀ i ∈ free x, flip i x ∉ single → i ∈ sourceRead (flip i x)) :
    good.card * r ≤ (univ \ good).card * max r (4*q) := by
  let out (x : X) := if x ∈ good then free x else ∅
  let incoming (y : X) := univ.filter fun i => i ∈ out (flip i y)
  have total : good.card * r = ∑ x, (out x).card := by
    simp only [out, apply_ite Finset.card, size, card_empty]
    rw [← sum_filter, sum_const, smul_eq_mul]
    simp
  have point (y : X) (i : I) (hi : i ∈ incoming y) :
      y ∉ good ∧ (y ∈ single → i ∈ free y) ∧ (y ∉ single → i ∈ sourceRead y) := by
    have h : flip i y ∈ good ∧ i ∈ free (flip i y) := by
      by_cases hx : flip i y ∈ good
      · exact ⟨hx, by simpa [incoming, out, hx] using hi⟩
      · simp [incoming, out, hx] at hi
    have a := failed _ h.1 i h.2
    have b := same _ h.1 i h.2
    have c := kill _ h.1 i h.2
    rw [rev i y] at a b c
    exact ⟨a, fun hs => b hs ▸ h.2, c⟩
  rw [total, count flip rev]
  change (∑ y, (incoming y).card) ≤ _
  calc
    _ ≤ ∑ y, if y ∈ (univ \ good) then max r (4*q) else 0 := by
      refine sum_le_sum fun y _ => ?_
      by_cases g : y ∈ good
      · have void : incoming y = ∅ :=
          eq_empty_of_forall_not_mem (fun i hi => (point y i hi).1 g)
        simp [g, void]
      rw [if_pos (mem_sdiff.mpr ⟨mem_univ y, g⟩)]
      by_cases s : y ∈ single
      · have h : incoming y ⊆ free y := fun i hi => (point y i hi).2.1 s
        exact (card_le_card h).trans ((size y).le.trans (le_max_left _ _))
      have h : incoming y ⊆ sourceRead y := fun i hi => (point y i hi).2.2 s
      exact (card_le_card h).trans ((sourceSize y s).trans (le_max_right _ _))
    _ = _ := by
      rw [← sum_filter, sum_const, smul_eq_mul]
      have f (A : Finset X) : (univ.filter fun x => x ∈ A) = A := by ext; simp
      rw [f]

/-- Some seed meets the average success guarantee on the uniform cube. -/
theorem pick [Nonempty X] (seeds : Finset R) (mass : R → ℝ) (ok : R → Finset X)
    (pos : ∀ a ∈ seeds, 0 ≤ mass a) (norm : ∑ a ∈ seeds, mass a = 1)
    (success : ∀ x, 2/3 ≤ ∑ a ∈ seeds, if x ∈ ok a then mass a else 0) :
    ∃ a ∈ seeds, 2 * (univ \ ok a).card ≤ (ok a).card := by
  have H : ∑ _x : X, (2/3 : ℝ) ≤
      ∑ x : X, ∑ a ∈ seeds, if x ∈ ok a then mass a else 0 :=
    sum_le_sum fun x _ => success x
  rw [sum_const, nsmul_eq_mul, sum_comm] at H
  by_contra! none
  have exist : ∃ a ∈ seeds, 0 < mass a := by
    by_contra! all
    have := sum_nonpos all
    linarith
  have N (a : R) (ha : a ∈ seeds) :
      ((ok a).card : ℝ) < univ.card (α := X) * (2/3 : ℝ) := by
    have z := none a ha
    rw [card_sdiff (subset_univ _)] at z
    have h : 3 * (ok a).card < 2 * (univ : Finset X).card := by omega
    have hh : 3 * ((ok a).card : ℝ) < 2 * ((univ : Finset X).card : ℝ) := by
      exact_mod_cast h
    linarith
  have K : ∀ a, (∑ x : X, if x ∈ ok a then mass a else 0) = (ok a).card * mass a := by
    intro a
    rw [← sum_filter, sum_const, nsmul_eq_mul]
    simp
  simp_rw [K] at H
  obtain ⟨a, ha, pa⟩ := exist
  have Z := sum_lt_sum (s := seeds) (fun i hi => mul_le_mul_of_nonneg_right (N i hi).le
    (pos i hi)) ⟨a,ha,mul_lt_mul_of_pos_right (N a ha) pa⟩
  rw [← mul_sum, norm, mul_one] at Z
  exact (not_lt_of_ge H) Z

theorem price [Nonempty X] (good : Finset X) (d p q e : ℕ)
    (many : 2 * (univ \ good).card ≤ good.card)
    (cap : good.card * (d - (p+4*q+e)) ≤
      (univ \ good).card * max (d - (p+4*q+e)) (4*q)) :
    d ≤ p+6*q+e ∧ 2*d ≤ 3*(p+4*q+e) := by
  by_cases full : d ≤ p+4*q+e
  · omega
  have pos : 0 < d - (p+4*q+e) := by omega
  have u : 0 < (univ : Finset X).card := card_pos.mpr univ_nonempty
  have b : 0 < (univ \ good).card := by
    by_contra! h
    have z : (univ \ good).card = 0 := by omega
    rw [z, zero_mul] at cap
    have g : 0 < good.card := by
      rw [card_sdiff (subset_univ _)] at z
      omega
    exact (Nat.not_le_of_gt (Nat.mul_pos g pos)) cap
  have le := (Nat.mul_le_mul_right _ many).trans cap
  rw [Nat.mul_comm 2 _, Nat.mul_assoc] at le
  have := Nat.le_of_mul_le_mul_left le b
  omega

#print axioms count
#print axioms incidence
#print axioms pick
#print axioms price
end
end Directions
