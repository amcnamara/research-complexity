import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Finite mass accounting for controls and mixed layouts. Each site may use
a different coupling. Only the output marginal has to be shared.
-/
namespace Thinning
open Finset
open scoped Classical
noncomputable section

variable {B R I A C : Type} [Fintype B]

def mass (w : B → ℕ) (event : B → Prop) :=
  ∑ b, if event b then w b else 0

def kept (s : Finset R) (affected : B → Prop) (changed : R → B → Prop) (b : B) :=
  ¬affected b ∧ ∀ a ∈ s, ¬changed a b

/-- Fix an entire control before choosing its answer or counting any losses. -/
theorem conditional (w : B → ℕ) (s : Finset R)
    (affected : B → Prop) (changed : R → B → Prop)
    {p : ℕ} (hp : 0 < p) (reads : s.card ≤ 4*p)
    (aux : 4 * mass w affected ≤ ∑ b, w b)
    (loss : ∀ a ∈ s, 64*p * mass w (changed a) ≤ 3 * ∑ b, w b) :
    (∑ b, w b) ≤ 2 * mass w (kept s affected changed) := by
  have union : (∑ b, w b) ≤
      mass w (kept s affected changed) + mass w affected +
      ∑ a ∈ s, mass w (changed a) := by
    unfold mass
    rw [sum_comm (s := s), ← sum_add_distrib, ← sum_add_distrib]
    apply sum_le_sum
    intro b _
    by_cases ha : affected b
    · simp only [if_pos ha]
      exact (Nat.le_add_left _ _).trans (Nat.le_add_right _ _)
    by_cases hk : kept s affected changed b
    · rw [if_pos hk]
      exact (Nat.le_add_right _ _).trans (Nat.le_add_right _ _)
    have ex : ∃ a ∈ s, changed a b := by
      by_contra h
      exact hk ⟨ha, fun a hab hch => h ⟨a, hab, hch⟩⟩
    obtain ⟨a, hab, hch⟩ := ex
    apply le_trans _ (Nat.le_add_left _ _)
    exact le_trans (le_of_eq (if_pos hch).symm)
      (single_le_sum (f := fun a => if changed a b then w b else 0)
        (fun _ _ => Nat.zero_le _) hab)
  have total : 64*p * (∑ a ∈ s, mass w (changed a)) ≤ 4*p * (3 * ∑ b, w b) := by
    rw [mul_sum]
    refine (sum_le_sum loss).trans ?_
    simpa using Nat.mul_le_mul_right (3 * ∑ b, w b) reads
  have small : 4 * (∑ a ∈ s, mass w (changed a)) ≤ ∑ b, w b := by
    apply Nat.le_of_mul_le_mul_left _ hp
    nlinarith only [total, Nat.zero_le (p * (∑ a ∈ s, mass w (changed a)))]
  omega

variable [Fintype C] [Fintype I]

/-- A single mixed board may bear answers from many controls.
A deterministic site decoded from each retained log prevents double counting. -/
theorem population (w : I → C → B → ℕ) (W : B → ℕ)
    (s : I → C → Finset R) (affected : I → C → B → Prop)
    (changed : I → C → R → B → Prop)
    (blue : B → Finset A) (decode : B → A → I)
    (marginal : ∀ i b, ∑ c, w i c b = W b)
    {p : ℕ} (hp : 0 < p) (reads : ∀ i c, (s i c).card ≤ 4*p)
    (aux : ∀ i c, 4 * mass (w i c) (affected i c) ≤ ∑ b, w i c b)
    (loss : ∀ i c, ∀ a ∈ s i c,
      64*p * mass (w i c) (changed i c a) ≤ 3 * ∑ b, w i c b)
    (replay : ∀ i c b, 0 < w i c b →
      kept (s i c) (affected i c) (changed i c) b →
      ∃ a ∈ blue b, decode b a = i) :
    Fintype.card I * (∑ b, W b) ≤ 2 * ∑ b, (blue b).card * W b := by
  let served (b : B) := (blue b).image (decode b)
  have perSite (i : I) : (∑ b, W b) ≤ 2 * mass W (fun b => i ∈ served b) := by
    have one (c : C) : (∑ b, w i c b) ≤
        2 * mass (w i c) (fun b => i ∈ served b) := by
      apply (conditional _ _ _ _ hp (reads i c) (aux i c) (loss i c)).trans
      apply Nat.mul_le_mul_left
      apply sum_le_sum
      intro b _
      by_cases h : kept (s i c) (affected i c) (changed i c) b
      · by_cases hpos : 0 < w i c b
        · have hi : i ∈ served b := mem_image.mpr (replay i c b hpos h)
          simp only [if_pos h, if_pos hi, le_refl]
        · simp [Nat.eq_zero_of_not_pos hpos]
      · simp [h]
    calc
      _ = ∑ c, ∑ b, w i c b := by rw [sum_comm]; simp only [marginal]
      _ ≤ ∑ c, 2 * mass (w i c) (fun b => i ∈ served b) :=
        sum_le_sum fun c _ => one c
      _ = _ := by
        unfold mass
        rw [← mul_sum, sum_comm]
        congr 1
        apply sum_congr rfl
        intro b _
        by_cases h : i ∈ served b <;> simp [h, marginal]
  calc
    _ = ∑ _i : I, ∑ b, W b := by simp
    _ ≤ ∑ i, 2 * mass W (fun b => i ∈ served b) :=
      sum_le_sum fun i _ => perSite i
    _ = 2 * ∑ b, (served b).card * W b := by
      unfold mass
      rw [← mul_sum, sum_comm]
      congr 1
      apply sum_congr rfl
      intro b _
      calc
        _ = ∑ i : I, if i ∈ served b then W b else 0 := by
          apply sum_congr rfl
          intro i _
          by_cases hi : i ∈ served b <;> simp [hi]
        _ = _ := by simp
    _ ≤ _ := Nat.mul_le_mul_left _ (sum_le_sum fun b _ =>
      Nat.mul_le_mul_right _ (card_image_le (s := blue b)))

theorem cap (W : B → ℕ) (blue : B → Finset A) {K e : ℕ}
    (positive : 0 < ∑ b, W b)
    (bound : K * (∑ b, W b) ≤ 2 * ∑ b, (blue b).card * W b)
    (cost : ∀ b, (blue b).card ≤ e) : K ≤ 2*e := by
  apply Nat.le_of_mul_le_mul_right _ positive
  apply bound.trans
  rw [mul_assoc, mul_sum (a := e)]
  exact Nat.mul_le_mul_left _ (sum_le_sum fun b _ => Nat.mul_le_mul_right _ (cost b))

#print axioms population
#print axioms cap
#print axioms conditional
end
end Thinning
