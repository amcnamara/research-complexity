import Isolation

/- Uses the named square footprints with preoccupied groups. Exposed active
squares already occupy groups, though none count as isolated. -/
namespace ProbeExposure
open Finset GridIsolation

variable {α γ : Type*} [DecidableEq α] [DecidableEq γ] [Fintype α]
variable {f : α → Finset γ} {s : ℝ}

private lemma worst_loss (lo : 3 / 4 ≤ s) (hi : s ≤ 1)
    {i j : ℕ} (h : i ≤ j + 4) :
    s ^ j ≤ s ^ (i + 1) + 12 * (1 - s) * s ^ i := by
  have ht : 0 ≤ s - 3 / 4 := by linarith
  have hs : 0 ≤ s := by linarith
  have hp : 0 ≤ 11 * s ^ 4 - s ^ 3 - s ^ 2 - s - 1 := by
    nlinarith [pow_nonneg ht 4, pow_nonneg ht 3, sq_nonneg (s - 3 / 4)]
  have h₁ : 1 ≤ s ^ 4 * (s + 12 * (1 - s)) := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr hi) hp]
  calc
    s ^ j ≤ s ^ j * (s ^ 4 * (s + 12 * (1 - s))) :=
      le_mul_of_one_le_right (pow_nonneg hs _) h₁
    _ = s ^ (j + 4) * (s + 12 * (1 - s)) := by rw [pow_add, mul_assoc]
    _ ≤ s ^ i * (s + 12 * (1 - s)) :=
      mul_le_mul_of_nonneg_right (pow_le_pow_of_le_one hs hi h) (by linarith)
    _ = _ := by rw [pow_succ]; ring

private lemma next_sum {U : Finset γ} {A : Finset α} (h : Good f U A)
    (small : 24 * (touch f univ U).card ≤ Fintype.card α)
    (has : ∀ x, (f x).Nonempty) (size : ∀ x, (f x).card ≤ 4)
    (lo : 3 / 4 ≤ s) (hi : s ≤ 1) :
    ∑ x : α, s ^ (step f U A x).card ≤
      (Fintype.card α : ℝ) * ((1 + s) / 2) * s ^ A.card := by
  let H := touch f univ U
  let cost := 12 * (1 - s) * s ^ A.card
  have hs : 0 ≤ s := by linarith
  have hc : 0 ≤ cost := mul_nonneg (mul_nonneg (by norm_num) (sub_nonneg.mpr hi))
    (pow_nonneg hs _)
  have hH : 24 * (H.card : ℝ) ≤ Fintype.card α := by exact_mod_cast small
  calc
    _ ≤ ∑ x : α, (s ^ (A.card + 1) + if x ∈ H then cost else 0) := by
      refine sum_le_sum fun x _ => ?_
      by_cases hot : x ∈ H
      · rw [if_pos hot]
        apply worst_loss lo hi
        have hsub : touch f A (f x) ⊆ A := fun _ hi => ((touched f).mp hi).1
        have he := card_sdiff_add_card_eq_card hsub
        have hn := count f A (f x) 1 h.2
        have hx := size x
        rw [step, if_pos hot]
        omega
      · rw [if_neg hot, fresh_gain h x (has x) hot, add_zero]
    _ = Fintype.card α * s ^ (A.card + 1) + H.card * cost := by
      rw [sum_add_distrib, ← sum_filter (fun x => x ∈ H) (fun _ => cost)]
      simp [filter_mem_eq_inter]
    _ ≤ _ := by
      have hbound := mul_le_mul_of_nonneg_right hH hc
      unfold cost at hbound ⊢
      rw [pow_succ]
      linarith only [hbound]

/-- The mass of L further uniform draws is small even when up to four
groups per previously exposed draw are already occupied. Only the unseen
population α is used to normalize the mass. -/
theorem blocked {B m L : ℕ} (sparse : 96 * (m - 1) * B ≤ Fintype.card α)
    (remaining : L ≤ m) (U₀ : Finset γ) (marked : U₀.card ≤ 4 * (m - L))
    (has : ∀ x, (f x).Nonempty) (size : ∀ x, (f x).card ≤ 4)
    (cap : ∀ g, (univ.filter fun i => g ∈ f i).card ≤ B)
    (lo : 3 / 4 ≤ s) (hi : s ≤ 1) :
    mass f s L U₀ ∅ ≤ ((Fintype.card α : ℝ) * ((1 + s) / 2)) ^ L := by
  let c := (Fintype.card α : ℝ) * ((1 + s) / 2)
  have hs : 0 ≤ s := by linarith
  have pos : 0 ≤ c := by unfold c; positivity
  suffices aux : ∀ k : ℕ, k ≤ m → ∀ U A, U.card ≤ 4 * (m - k) → Good f U A →
      mass f s k U A ≤ c ^ k * s ^ A.card by
    have init : Good f U₀ ∅ := by simp [Good]
    simpa only [card_empty, pow_zero, mul_one] using aux L remaining U₀ ∅ marked init
  intro k
  induction k with
  | zero =>
    intro _ U A _ _
    simp [mass]
  | succ k ih =>
    intro km U A hu inv
    have small : 24 * (touch f univ U).card ≤ Fintype.card α := by
      calc
        _ ≤ 24 * (U.card * B) := Nat.mul_le_mul_left 24 (count f univ U B cap)
        _ = 24 * U.card * B := by rw [Nat.mul_assoc]
        _ ≤ 96 * (m - 1) * B := Nat.mul_le_mul_right B (by omega)
        _ ≤ _ := sparse
    rw [mass]
    calc
      _ ≤ ∑ x : α, c ^ k * s ^ (step f U A x).card := by
        refine sum_le_sum fun x _ => ih (by omega) _ _ ?_ (remains inv x)
        have hu' := card_union_le U (f x)
        have hx := size x
        omega
      _ ≤ c ^ k * (c * s ^ A.card) := by
        rw [← mul_sum]
        exact mul_le_mul_of_nonneg_left (next_sum inv small has size lo hi)
          (pow_nonneg pos _)
      _ = _ := by rw [pow_succ]; exact (mul_assoc _ _ _).symm

#print axioms blocked

end ProbeExposure
