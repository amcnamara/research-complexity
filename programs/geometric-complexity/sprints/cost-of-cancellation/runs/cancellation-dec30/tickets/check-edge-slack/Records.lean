import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A discrete maximum bound. The estimated mass of positive prefixes
   is normalized by 9h/25 where h is one row's mass. -/
namespace EdgeSlack

open Finset

/-- Bound every prefix excess by the sum of charges for positive prefixes.
    A positive charge can occur only after adding the next row. -/
theorem record (d : ℕ → ℝ) (n : ℕ) (h : ℝ) (hh : 0 ≤ h)
    (base : d 0 = 0) (step : ∀ j < n, d (j+1) ≤ d j + h/10)
    (i : ℕ) (hi : i ≤ n) :
    d i ≤ ∑ j ∈ range n, if 0 < d (j+1) then h/10 else 0 := by
  induction n generalizing i with
  | zero =>
    rw [Nat.eq_zero_of_le_zero hi, base, sum_range_zero]
  | succ n ih =>
    rw [sum_range_succ]
    have prev := ih (fun j hj => step j (Nat.lt_succ_of_lt hj))
    have hp : 0 ≤ h/10 := by linarith
    have nn : 0 ≤ ∑ j ∈ range n, if 0 < d (j+1) then h/10 else 0 :=
      sum_nonneg fun j _ => by split <;> simp [hp]
    have last : 0 ≤ (if 0 < d (n+1) then h/10 else 0) := by split <;> simp [hp]
    rcases Nat.eq_or_lt_of_le hi with hi' | hi'
    · subst i
      by_cases hd : 0 < d (n+1)
      · rw [if_pos hd]
        exact (step n (Nat.lt_succ_self n)).trans (add_le_add (prev n le_rfl) le_rfl)
      · exact (le_of_not_gt hd).trans (add_nonneg nn last)
    · exact (prev i (Nat.le_of_lt_succ hi')).trans (le_add_of_nonneg_right last)

def mass (q : ℕ → ℝ) (n : ℕ) := ∑ i ∈ range n, q (i+1)

lemma mass_succ (q : ℕ → ℝ) (n : ℕ) :
    mass q (n+1) = mass q n + q (n+1) := sum_range_succ _ _

/-- The near-zero estimate, proved without division or square roots. -/
theorem first (q : ℕ → ℝ) (k : ℕ) (hk : 0 < k)
    (tiny : ∀ j : ℕ, 0 < j → 2 * k * (j : ℝ) * q j ^ 2 ≤ 3) :
    mass q k ≤ 5/2 := by
  have kp : 0 < (k : ℝ) := Nat.cast_pos.mpr hk
  have grow (n : ℕ) : (k : ℝ) * (mass q n)^2 ≤ 6 * n := by
    induction n with
    | zero => simp [mass]
    | succ n ih =>
      have scale : 0 < 2 * (n : ℝ) + 1 := by linarith [Nat.cast_nonneg (α := ℝ) n]
      have h := tiny (n+1) (Nat.succ_pos n)
      push_cast at h
      have inc : (k : ℝ) * (2 * mass q n * q (n+1) + q (n+1)^2) ≤ 6 := by
        apply le_of_mul_le_mul_left _ scale
        linarith only [ih, mul_le_mul_of_nonneg_left h scale.le,
          mul_nonneg kp.le (sq_nonneg (mass q n - (2 * n + 1) * q (n+1)))]
      rw [mass_succ]
      push_cast
      linarith only [ih, inc]
  have sq : (mass q k)^2 ≤ 6 := by
    apply le_of_mul_le_mul_left _ kp
    linarith only [grow k]
  nlinarith [sq_nonneg (mass q k - 5/2)]

/-- Each interval from k+1 through 2k costs at most 3/4. -/
theorem doubleBlock (q : ℕ → ℝ) (k : ℕ) (hk : 0 < k)
    (mid : ∀ j : ℕ, 0 < j → (j : ℝ) * q j ≤ 1) :
    mass q (2*k) ≤ mass q k + 3/4 := by
  have kp : 0 < (k : ℝ) := Nat.cast_pos.mpr hk
  have initial (i : ℕ) (hi : i ≤ k) :
      4 * (k : ℝ)^2 * (mass q (k+i) - mass q k) ≤ i * (4 * (k : ℝ) - i) := by
    induction i with
    | zero => simp
    | succ i ih =>
      have hp : 0 ≤ (i : ℝ) := Nat.cast_nonneg _
      have lt : (i : ℝ) + 1 ≤ k := by exact_mod_cast hi
      have next : 4 * (k : ℝ)^2 * q (k+i+1) ≤ 4 * k - 2 * i - 1 := by
        have step := mid (k+i+1) (Nat.succ_pos _)
        push_cast at step
        apply le_of_mul_le_mul_left _ (show 0 < (k : ℝ) + i + 1 by linarith)
        have w := mul_le_mul_of_nonneg_left step (show (0:ℝ) ≤ 4 * (k : ℝ)^2 by
          nlinarith [sq_nonneg (k : ℝ)])
        linarith only [w, lt, mul_nonneg hp (show 0 ≤ (k : ℝ) - i by linarith)]
      rw [← Nat.add_assoc, mass_succ]
      push_cast
      linarith only [next, ih (Nat.le_of_succ_le hi)]
  have last := initial k le_rfl
  rw [← two_mul k] at last
  apply le_of_mul_le_mul_left _ (show 0 < 4 * (k : ℝ)^2 by nlinarith [sq_pos_of_pos kp])
  linarith only [last]

/-- The fourth-moment bound gives a summable far tail. -/
theorem tail (q : ℕ → ℝ) (k : ℕ) (hk : 0 < k)
    (nn : ∀ j, 0 ≤ q j)
    (far : ∀ j : ℕ, 0 < j → 6 * (j : ℝ)^2 * q j ≤ 125 * k)
    (n : ℕ) (hn : 16*k ≤ n) :
    mass q n ≤ mass q (16*k) + 125/96 := by
  have kp : 0 < (k : ℝ) := Nat.cast_pos.mpr hk
  have strong : 96 * (n : ℝ) * (mass q n - mass q (16*k)) ≤
      125 * ((n : ℝ) - 16 * k) := by
    induction n, hn using Nat.le_induction with
    | base => simp
    | succ j hj ih =>
      have jp : 0 < (j : ℝ) := Nat.cast_pos.mpr (lt_of_lt_of_le (by omega) hj)
      have one := far (j+1) (Nat.succ_pos _)
      push_cast at one
      have step : 96 * (j : ℝ) * (j+1) * q (j+1) ≤ 2000 * k := by
        have h := mul_nonneg (show 0 ≤ (j : ℝ) + 1 by linarith) (nn (j+1))
        linarith only [one, h]
      rw [mass_succ]
      push_cast
      apply le_of_mul_le_mul_left _ jp
      linarith only [mul_le_mul_of_nonneg_left ih
        (show 0 ≤ (j : ℝ) + 1 by linarith), step]
  have np : 0 < (n : ℝ) := Nat.cast_pos.mpr (lt_of_lt_of_le (by omega) hn)
  apply le_of_mul_le_mul_left _ np
  linarith only [strong, kp]

/-- With k = 2^(t-1), take q j = (9/25)/(2k) times the sum over
    coordinates of the probability of a strictly positive excess at j.
    Set q j to zero beyond the given order. -/
theorem budget (q : ℕ → ℝ) (k : ℕ) (hk : 0 < k)
    (nn : ∀ j, 0 ≤ q j)
    (tiny : ∀ j : ℕ, 0 < j → 2 * k * (j : ℝ) * q j ^ 2 ≤ 3)
    (mid : ∀ j : ℕ, 0 < j → (j : ℝ) * q j ≤ 1)
    (far : ∀ j : ℕ, 0 < j → 6 * (j : ℝ)^2 * q j ≤ 125 * k)
    (n : ℕ) : 5/18 * mass q n ≤ 2 := by
  have grow : mass q n ≤ mass q (max (16*k) n) :=
    sum_le_sum_of_subset_of_nonneg (range_mono (le_max_right _ _)) (fun _ _ _ => nn _)
  have s1 := doubleBlock q k hk mid
  have s2 := doubleBlock q (2*k) (by omega) mid
  have s3 := doubleBlock q (4*k) (by omega) mid
  have s4 := doubleBlock q (8*k) (by omega) mid
  rw [show 2*(2*k) = 4*k by omega] at s2
  rw [show 2*(4*k) = 8*k by omega] at s3
  rw [show 2*(8*k) = 16*k by omega] at s4
  have last := tail q k hk nn far (max (16*k) n) (le_max_left _ _)
  linarith only [grow, first q k hk tiny, s1, s2, s3, s4, last]

#print axioms record
#print axioms first
#print axioms doubleBlock
#print axioms tail
#print axioms budget

/-- Conversion from the three cut moment bounds in row-count units
    to the three estimates used by budget. -/
lemma scales {j k s q A B : ℝ} (hj : 0 < j) (hk : 0 < k)
    (h : 5 * k * q = 9 * s) (hq : 0 ≤ q)
    (loss₂ : 18 * j^2 * s ≤ 5 * A) (loss₄ : 162 * j^4 * s ≤ 125 * B)
    (small : A^2 ≤ 6 * k * j^3) (mid : A ≤ 2 * k * j) (large : B ≤ 15 * k^2 * j^2) :
    2 * k * j * q^2 ≤ 3 ∧ j * q ≤ 1 ∧ 6 * j^2 * q ≤ 125 * k := by
  have e₂ : 2 * k * j^2 * q ≤ A := by
    linarith only [loss₂, congrArg (fun x : ℝ => j^2 * x) h]
  have kp : 0 < 2 * k := by linarith
  refine ⟨?_, ?_, ?_⟩
  · have sq := pow_le_pow_left₀ (mul_nonneg (mul_nonneg kp.le (sq_nonneg j)) hq) e₂ 2
    apply le_of_mul_le_mul_left _ (mul_pos kp (pow_pos hj 3))
    linarith only [sq, small]
  · apply le_of_mul_le_mul_left _ (mul_pos kp hj)
    linarith only [e₂, mid]
  · apply le_of_mul_le_mul_left _ (mul_pos hk (pow_pos hj 2))
    linarith only [congrArg (fun x : ℝ => j^4 * x) h, loss₄, large]

/-- For each column take any prefix, hence in particular a maximizing
    one. d is unnormalized excess, z is the signed cut sum in counts,
    and w is 1/(number of subsets), summed across all selectors.
    Set d and z to zero after n. No independence across columns or
    across prefixes is needed after the displayed moment estimates. -/
theorem maximal {D : Type} [Fintype D] (w : D → ℝ) (d z : D → ℕ → ℝ)
    (n k : ℕ) (hk : 0 < k) (hw : ∀ y, 0 ≤ w y)
    (base : ∀ y, d y 0 = 0)
    (step : ∀ y j, j < n → d y (j+1) ≤ d y j + 1/10)
    (hit : ∀ y j, 0 < d y j → 3 * (j : ℝ) ≤ -5 * z y j)
    (small : ∀ j : ℕ, 0 < j → (∑ y, w y * z y j ^ 2)^2 ≤ 6 * k * (j : ℝ)^3)
    (mid : ∀ j : ℕ, 0 < j → (∑ y, w y * z y j ^ 2) ≤ 2 * k * (j : ℝ))
    (large : ∀ j : ℕ, 0 < j → (∑ y, w y * z y j ^ 4) ≤ 15 * (k : ℝ)^2 * j^2)
    (i : D → ℕ) (hi : ∀ y, i y ≤ n) :
    ∑ y, w y * d y (i y) ≤ 4 * k := by
  classical
  let charge (y : D) (j : ℕ) : ℝ := if 0 < d y j then 1/10 else 0
  let s (j : ℕ) := ∑ y, w y * charge y j
  let q (j : ℕ) := 9 * s j / (5 * k)
  have kp : 0 < (k : ℝ) := Nat.cast_pos.mpr hk
  have pos : 0 < 5 * (k : ℝ) := by linarith
  have eq (j : ℕ) : 5 * (k : ℝ) * q j = 9 * s j :=
    mul_div_cancel₀ _ pos.ne'
  have nn (j : ℕ) : 0 ≤ q j := by
    have sn : 0 ≤ s j := sum_nonneg fun y _ => mul_nonneg (hw y)
      (by unfold charge; split <;> norm_num)
    exact div_nonneg (by linarith) pos.le
  have point (y : D) (j : ℕ) :
      18 * (j : ℝ)^2 * charge y j ≤ 5 * z y j^2 ∧
      162 * (j : ℝ)^4 * charge y j ≤ 125 * z y j^4 := by
    unfold charge
    split
    · next hd =>
      have h := hit y j hd
      have j0 : 0 ≤ 3 * (j : ℝ) := mul_nonneg (by norm_num) (Nat.cast_nonneg j)
      constructor
      · linarith only [pow_le_pow_left₀ j0 h 2]
      · linarith only [pow_le_pow_left₀ j0 h 4]
    · constructor <;> rw [mul_zero]
      · exact mul_nonneg (by norm_num) (sq_nonneg _)
      · exact mul_nonneg (by norm_num) (by nlinarith [sq_nonneg (z y j ^ 2)])
  have bounds (j : ℕ) (hj : 0 < j) :
      2 * k * (j : ℝ) * q j ^ 2 ≤ 3 ∧ (j : ℝ) * q j ≤ 1 ∧
      6 * (j : ℝ)^2 * q j ≤ 125 * k := by
    apply scales (Nat.cast_pos.mpr hj) kp (eq j) (nn j) _ _ (small j hj) (mid j hj) (large j hj)
    · unfold s
      rw [mul_sum, mul_sum]
      apply sum_le_sum
      intro y _
      linarith only [mul_le_mul_of_nonneg_left (point y j).1 (hw y)]
    · unfold s
      rw [mul_sum, mul_sum]
      apply sum_le_sum
      intro y _
      linarith only [mul_le_mul_of_nonneg_left (point y j).2 (hw y)]
  have lim := budget q k hk nn (fun j h => (bounds j h).1)
    (fun j h => (bounds j h).2.1) (fun j h => (bounds j h).2.2) n
  have low : ∑ y, w y * d y (i y) ≤ ∑ y, w y * ∑ j ∈ range n, charge y (j+1) :=
    sum_le_sum fun y _ => mul_le_mul_of_nonneg_left
      (record (d y) n 1 zero_le_one (base y) (step y) (i y) (hi y)) (hw y)
  apply le_trans low
  simp only [mul_sum]
  rw [sum_comm]
  change ∑ j ∈ range n, s (j+1) ≤ 4 * k
  have all : 5 * (k : ℝ) * mass q n = 9 * ∑ j ∈ range n, s (j+1) := by
    unfold mass
    rw [mul_sum, mul_sum]
    exact sum_congr rfl fun j _ => eq (j+1)
  linarith only [mul_le_mul_of_nonneg_left lim kp.le, all]

#print axioms scales
#print axioms maximal

end EdgeSlack
