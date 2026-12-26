import Mathlib.Data.Nat.Choose.Central
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The full-word TV calculation for the two-tilt target. -/
namespace ParityCost
open Finset
noncomputable section

variable {X Y : Type*}

private theorem clip_sum (J : Finset Y) (f : Y → ℝ) (t : ℝ)
    (ht : 0 ≤ t) (hf : ∀ j ∈ J, 0 ≤ f j) :
    min (∑ j ∈ J, f j) t ≤ ∑ j ∈ J, min (f j) t := by
  by_cases hi : ∃ j ∈ J, t ≤ f j
  · obtain ⟨j, hj, h⟩ := hi
    exact (min_le_right _ _).trans ((le_min h le_rfl).trans
      (single_le_sum (f := fun i => min (f i) t) (fun i h' => le_min (hf i h') ht) hj))
  · have low : ∑ j ∈ J, min (f j) t = ∑ j ∈ J, f j :=
      sum_congr rfl fun i hi' => min_eq_left (le_of_not_ge (fun he => hi ⟨i, hi', he⟩))
    rw [low]
    exact min_le_left _ _

/-- Contributions u are already weighted. The mixture argument needs
no common graph and no lower bound on any label probability. -/
theorem cost (I : Finset X) (J : Finset Y) (hit : X → Prop) [DecidablePred hit]
    (P Q : X → ℝ) (u : X → Y → ℝ) (t d ε : ℝ)
    (ht : 0 ≤ t) (hu : ∀ i ∈ I, ∀ j ∈ J, 0 ≤ u i j)
    (mix : ∀ i ∈ I, Q i = ∑ j ∈ J, u i j)
    (flat : ∀ i ∈ I, hit i → P i = t)
    (bias : (∑ i ∈ I, if hit i then P i else -P i) = 1/8)
    (tv : (∑ i ∈ I, |P i - Q i|) ≤ 2*ε)
    (cap : ∀ j ∈ J,
      (∑ i ∈ I, if hit i then min (u i j) t else -(u i j)) ≤ d) :
    1/8 - 2*ε ≤ J.card*d := by
  let row (i : X) (j : Y) := if hit i then min (u i j) t else -(u i j)
  have atom (i : X) (hi : i ∈ I) :
      (if hit i then P i else -P i) ≤ |P i - Q i| + ∑ j ∈ J, row i j := by
    by_cases h : hit i
    · simp only [row, if_pos h]
      have lower : P i - |P i - Q i| ≤ min (Q i) t := by
        refine le_min ?_ ?_
        · linarith only [le_abs_self (P i - Q i)]
        · linarith only [abs_nonneg (P i - Q i), flat i hi h]
      rw [mix i hi] at lower ⊢
      exact (sub_le_iff_le_add'.mp (lower.trans (clip_sum J _ _ ht (hu i hi))))
    · simp only [row, if_neg h, sum_neg_distrib, ← mix i hi]
      linarith only [neg_le_abs (P i - Q i)]
  have hsum := sum_le_sum atom
  rw [bias, sum_add_distrib, sum_comm (s := I) (t := J)] at hsum
  have hb : (∑ j ∈ J, ∑ i ∈ I, row i j) ≤ J.card*d := by
    calc
      _ ≤ ∑ _j ∈ J, d := sum_le_sum cap
      _ = _ := by rw [sum_const, nsmul_eq_mul]
  linarith only [hsum, hb, tv]

theorem linear (n K : ℕ) (b : ℝ)
    (bound : 1/8 - 2*(1/100 : ℝ) ≤ K*(9/4*b^2))
    (central : (n+1 : ℝ)*b^2 ≤ 1) :
    (7 : ℝ)/150 * (n+1) ≤ K := by
  have h : (7 : ℝ)/150 ≤ K*b^2 := by linarith only [bound]
  calc
    _ ≤ (K*b^2)*(n+1) := mul_le_mul_of_nonneg_right h
         (add_nonneg (Nat.cast_nonneg _) zero_le_one)
    _ = K*((n+1)*b^2) := by ring
    _ ≤ K := by simpa using mul_le_mul_of_nonneg_left central (Nat.cast_nonneg K)

private theorem even_bound (k : ℕ) :
    (2*(k:ℝ)+1)*(k.centralBinom:ℝ)^2 ≤ 16^k := by
  induction k with
  | zero => simp
  | succ k ih =>
    have h : ((k:ℝ)+1)*((k+1).centralBinom:ℝ) =
        2*(2*(k:ℝ)+1)*(k.centralBinom:ℝ) := by
      exact_mod_cast Nat.succ_mul_centralBinom_succ k
    push_cast
    have pos : 0 < ((k:ℝ)+1)^2 := by positivity
    apply le_of_mul_le_mul_left _ pos
    calc
      _ = (2*((k:ℝ)+1)+1)*(((k:ℝ)+1)*((k+1).centralBinom:ℝ))^2 := by ring
      _ = (4*(2*(k:ℝ)+1)*(2*(k:ℝ)+3))*((2*(k:ℝ)+1)*(k.centralBinom:ℝ)^2) := by
        rw [h]; ring
      _ ≤ (16*((k:ℝ)+1)^2)*16^k :=
        mul_le_mul (by linarith) ih (by positivity) (by positivity)
      _ = _ := by rw [pow_succ]; ring

/-- Includes n = 0 and odd block lengths. -/
theorem central (n : ℕ) :
    ((n:ℝ)+1)*((n.choose (n/2):ℝ)/2^n)^2 ≤ 1 := by
  rw [div_pow, ← mul_div_assoc, div_le_iff₀ (by positivity), one_mul]
  obtain ⟨k, hk⟩ : ∃ k, n = 2*k ∨ n = 2*k+1 := ⟨n/2, by omega⟩
  rcases hk with rfl | rfl
  · rw [show 2*k/2 = k by omega, ← Nat.centralBinom_eq_two_mul_choose, pow_mul,
        ← pow_mul, mul_comm k 2, pow_mul]
    push_cast
    norm_num
    exact even_bound k
  · have h : (k+1).centralBinom = 2*((2*k+1).choose k) := by
      rw [Nat.centralBinom_eq_two_mul_choose, show 2*(k+1) = 2*k+1+1 by omega,
        Nat.choose, ← Nat.choose_symm (show k+1 ≤ 2*k+1 by omega),
        show 2*k+1-(k+1) = k by omega, two_mul ((2*k+1).choose k)]
    have aux := even_bound (k+1)
    rw [h, pow_succ (16 : ℝ) k] at aux
    rw [show (2*k+1)/2 = k by omega, pow_succ (2 : ℝ) (2*k), pow_mul]
    push_cast at aux ⊢
    rw [mul_pow (((2:ℝ)^2)^k) 2 2, ← pow_mul, mul_comm k 2, pow_mul]
    norm_num
    nlinarith only [aux, sq_nonneg (((2*k+1).choose k):ℝ)]

theorem two_marks (n : ℕ) (I : Finset X) (J : Finset Y)
    (hit : X → Prop) [DecidablePred hit] (P Q : X → ℝ) (u : X → Y → ℝ) (t : ℝ)
    (ht : 0 ≤ t) (hu : ∀ i ∈ I, ∀ j ∈ J, 0 ≤ u i j)
    (mix : ∀ i ∈ I, Q i = ∑ j ∈ J, u i j)
    (flat : ∀ i ∈ I, hit i → P i = t)
    (bias : (∑ i ∈ I, if hit i then P i else -P i) = 1/8)
    (tv : (∑ i ∈ I, |P i - Q i|) ≤ 2*(1/100))
    (cap : ∀ j ∈ J, (∑ i ∈ I, if hit i then min (u i j) t else -(u i j)) ≤
      9/4*((n.choose (n/2):ℝ)/2^n)^2) :
    (7:ℝ)/150 * (n+1) ≤ J.card :=
  linear n J.card _ (cost I J hit P Q u t _ _ ht hu mix flat bias tv cap) (central n)

#print axioms two_marks
#print axioms central
#print axioms cost
#print axioms linear
end
end ParityCost
