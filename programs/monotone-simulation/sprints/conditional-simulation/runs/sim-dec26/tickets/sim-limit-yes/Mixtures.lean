import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace YesMixtures

open Finset

/-- The baseline is shared across the two lists. Counts need not
sum to the mass of comparison negatives, even across all blocks. -/
noncomputable def gap (s : Finset ℕ) (a p q : ℕ → ℝ) (z b : ℝ) : ℝ :=
  b + (∑ i ∈ s, a i * p i) - z * (∑ i ∈ s, q i * p i)

theorem cancel (s : Finset ℕ) (a p r q h : ℕ → ℝ) (z b : ℝ)
    (pair : ∀ i ∈ s, 2*(p i-r i) = h i) :
    2*(gap s a p q z b - gap s a r q z b) =
      ∑ i ∈ s, (a i - z*q i)*h i := by
  unfold gap
  rw [show ∀ P Q R S : ℝ, 2*(b+P-z*Q-(b+R-z*S)) =
      2*((P-R)-z*(Q-S)) by intros; ring]
  simp only [← sum_sub_distrib, mul_sum]
  refine sum_congr rfl fun i hi => ?_
  rw [← pair i hi]
  ring

/-- Full forward and reverse *specified* means use complements.
The actual means need only have the corresponding one-sided bounds. -/
theorem reverseGap (y n ry rn : ℝ) (yes : 1-y ≤ ry) (no : rn ≤ 1-n) :
    -(y-n) ≤ ry-rn := by linarith

/-- Compare the positive parts after hiding the address. -/
theorem pair (a b c h d F B : ℝ) (fa : c ≤ a) (fb : c ≤ b)
    (nn : 0 ≤ h) (forward : a*(h+d)/2 ≤ F) (backward : b*(h-d)/2 ≤ B) :
    c*(h+|d|) ≤ 2*(max F 0 + max B 0) := by
  rcases le_total 0 d with hd|hd
  · rw [abs_of_nonneg hd]
    have w := mul_le_mul_of_nonneg_right fa (add_nonneg nn hd)
    linarith only [forward, w, le_max_left F 0, le_max_right B 0]
  · rw [abs_of_nonpos hd, ← sub_eq_add_neg]
    have w := mul_le_mul_of_nonneg_right fb (sub_nonneg.mpr (hd.trans nn))
    linarith only [backward, w, le_max_left B 0, le_max_right F 0]

/-- S and T are sums of positive parts from two matched pairs of weights.
The estimate is uniform over the value of the baseline. -/
theorem twoLists (S T c h d e v : ℝ) (hc : 0 ≤ c)
    (first : c*(h+|d|) ≤ 2*S) (second : c*(h+|e|) ≤ 2*T)
    (signal : 2*(d-e) = v) : c*(4*h + |v|) ≤ 4*(S+T) := by
  have tri : |v| ≤ 2*(|d|+|e|) := by
    apply abs_le.mpr
    constructor
    · linarith only [signal, neg_le_abs d, le_abs_self e]
    · linarith only [signal, neg_le_abs e, le_abs_self d]
  linarith only [first, second, mul_le_mul_of_nonneg_left tri hc]

/-- Either arbitrary no mass off the comparator pays in the clip, or the
active coordinates pay at least their common tree lower bound. -/
theorem split (z bonus clip tree : ℝ) (hz : z ≤ 1) (hc : 0 ≤ clip)
    (hb : 0 ≤ bonus) (large : 1/2 ≤ z → tree ≤ bonus) :
    min (clip/2) tree ≤ (1-z)*clip + bonus := by
  rcases le_total (1/2) z with h|h
  · have q := mul_nonneg (sub_nonneg.mpr hz) hc
    linarith only [min_le_right (clip/2) tree, large h, q]
  · have q := mul_le_mul_of_nonneg_right h hc
    linarith only [min_le_left (clip/2) tree, q, hb]

/-- If the integer phase length is short, the cap P^2 must have
been attained and the requested mass bound limits the block count. -/
theorem shortPhase (P G B m k : ℕ) (p : 0 < P) (kpos : 0 < k) (g : 0 < G)
    (groups : G = min (m/(2*k*P)) (B/P)) (fit : G*P ≤ B)
    (short : 2*(G*P*min P (B/(G*P))) < B) :
    min P (B/(G*P)) = P ∧ m < 4*k*P*G := by
  have gp := Nat.mul_pos g p
  have full : B < 2*(G*P*(B/(G*P))) := by
    have ha := Nat.mod_lt B gp
    have hb := Nat.mod_add_div B (G*P)
    have hq := Nat.mul_le_mul_left (G*P) (Nat.div_pos fit gp : 1 ≤ B/(G*P))
    rw [Nat.mul_one] at hq
    omega
  have lim : P < B/(G*P) := by
    apply lt_of_not_ge
    intro h
    rw [min_eq_right h] at short
    omega
  have small : G < B/P := by
    apply lt_of_not_ge
    intro h
    have ha := Nat.mod_lt B p
    have hb := Nat.mod_add_div B P
    have q := Nat.mul_le_mul_right P h
    rw [Nat.mul_comm (B/P) P] at q
    have q' := Nat.mul_le_mul_left P g
    simp only [Nat.mul_one] at q'
    rw [Nat.mul_comm P G] at q'
    have r := Nat.mul_le_mul_left (G*P) (show 1 ≤ min P (B/(G*P)) by omega)
    rw [Nat.mul_one] at r
    omega
  have bound : m/(2*k*P) < G+1 := by omega
  have a := (Nat.div_lt_iff_lt_mul (Nat.mul_pos (Nat.mul_pos (by decide : 0 < 2) kpos) p)).mp bound
  constructor
  · exact min_eq_left lim.le
  · calc
      m < (G+1)*(2*k*P) := a
      _ ≤ (2*G)*(2*k*P) := Nat.mul_le_mul_right _ (by omega)
      _ = 4*k*P*G := by ring

#print axioms cancel
#print axioms reverseGap
#print axioms pair
#print axioms twoLists
#print axioms split
#print axioms shortPhase
end YesMixtures
