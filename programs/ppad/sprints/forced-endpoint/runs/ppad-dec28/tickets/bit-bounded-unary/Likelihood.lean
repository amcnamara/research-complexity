import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! Counting beta fibers in the two laws. All weights use the common
denominator of the uniform law, so only natural numbers are needed. -/
namespace Likelihood
open Finset
open scoped Classical
noncomputable section

variable {B Z : Type} [Fintype B] [DecidableEq Z]
def restricted (used : Finset B) (live : Finset Z) (F : B → Finset Z) (b : B) :=
  if b ∈ used then F b ∩ live else F b

def base (F : B → Finset Z) := (Fintype.piFinset F).card

def weighted (H : ℕ) (used : Finset B) (live : Finset Z) (F : B → Finset Z) :=
  H ^ used.card * base (restricted used live F)


def factor (J : Finset B) (k : ℕ) (b : B) := if b ∈ J then k else 1

theorem factors (J : Finset B) (k : ℕ) : ∏ b, factor J k b = k ^ J.card := by
  unfold factor
  rw [prod_ite_mem univ J (fun _ => k), univ_inter, prod_const]

theorem ratio (H : ℕ) (J : Finset B) (U : Finset Z) (F : B → Finset Z) :
    weighted H J U F = ∏ b, if b ∈ J then H * (F b ∩ U).card else (F b).card := by
  unfold weighted base
  rw [Fintype.card_piFinset, ← factors, ← prod_mul_distrib]
  apply prod_congr rfl
  intro b _
  by_cases e : b ∈ J <;> simp [restricted, factor, e]

theorem normalized (H : ℕ) (J : Finset B) (U A : Finset Z)
    (sub : U ⊆ A) (size : A.card = H * U.card) :
    weighted H J U (fun _ => A) = base (fun _ : B => A) := by
  rw [ratio, base, Fintype.card_piFinset]
  apply prod_congr rfl
  intro b _
  simp [inter_eq_right.mpr sub, size]

theorem coarse {H n : ℕ} {J : Finset B} (U : Finset Z) (F : B → Finset Z)
    (pos : 0 < H) (hu : J.card ≤ n) : weighted H J U F ≤ H ^ n * base F := by
  apply Nat.mul_le_mul (Nat.pow_le_pow_right pos hu)
  unfold base
  rw [Fintype.card_piFinset, Fintype.card_piFinset]
  refine prod_le_prod' (fun b _ => card_le_card ?_)
  unfold restricted
  split
  · exact inter_subset_left
  · exact Subset.rfl

theorem good {H n : ℕ} {J : Finset B} (U : Finset Z) (F : B → Finset Z)
    (thin : Finset B) (pos : 0 < H) (hu : J.card ≤ n) (few : H * thin.card ≤ n)
    (balanced : ∀ b, b ∉ thin → H * (F b ∩ U).card ≤ 2 * (F b).card) :
    weighted H J U F ≤ 4 ^ n * base F := by
  have hp (b : B) : 1 ≤ factor thin H b := by
    unfold factor
    split <;> omega
  have hb : H ^ thin.card ≤ 2 ^ n := by
    calc
      _ ≤ (2 ^ H) ^ thin.card := Nat.pow_le_pow_left Nat.lt_two_pow_self.le _
      _ ≤ 2 ^ n := by rw [← pow_mul]; exact Nat.pow_le_pow_right (by decide) few
  calc
    _ ≤ ∏ b, (factor J 2 b * factor thin H b * (F b).card) := by
      rw [ratio]
      apply prod_le_prod'
      intro b _
      by_cases inJ : b ∈ J
      · rw [if_pos inJ, show factor J 2 b = 2 from if_pos inJ]
        by_cases e : b ∈ thin
        · rw [show factor thin H b = H from if_pos e]
          exact Nat.mul_le_mul (by omega) (card_le_card inter_subset_left)
        · rw [show factor thin H b = 1 from if_neg e, mul_one]
          exact balanced b e
      · rw [if_neg inJ, show factor J 2 b = 1 from if_neg inJ, one_mul]
        exact Nat.le_mul_of_pos_left _ (hp b)
    _ = (2 ^ J.card * H ^ thin.card) * base F := by
      rw [prod_mul_distrib, prod_mul_distrib, factors, factors, base, Fintype.card_piFinset]
    _ ≤ (2 ^ n * 2 ^ n) * base F :=
      Nat.mul_le_mul_right _ (Nat.mul_le_mul (Nat.pow_le_pow_right (by decide) hu) hb)
    _ = _ := by rw [← mul_pow]; rfl

/-- The sum is over atoms of the observed data (gamma, first beta replies).
The exceptional term is only needed on those atoms having too many thin cells. -/
theorem transfer {Ω : Type} {H n : ℕ} (bad : Finset Ω) (U : Finset Z) (pos : 0 < H)
    (used thin : Ω → Finset B) (F : Ω → B → Finset Z)
    (hu : ∀ a, (used a).card ≤ n)
    (balanced : ∀ a b, b ∉ thin a → H * (F a b ∩ U).card ≤ 2 * (F a b).card) :
    ∑ a ∈ bad, weighted H (used a) U (F a) ≤
      4 ^ n * (∑ a ∈ bad, base (F a)) +
      H ^ n * (∑ a ∈ bad.filter (fun u => n < H * (thin u).card), base (F a)) := by
  rw [sum_filter, mul_sum, mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro a _
  split
  next => exact le_add_left (coarse U _ pos (hu a))
  next h =>
    exact le_add_right (good U _ (thin a) pos (hu a) (le_of_not_gt h) (balanced a))

#print axioms ratio
#print axioms normalized
#print axioms good
#print axioms transfer
end
end Likelihood
