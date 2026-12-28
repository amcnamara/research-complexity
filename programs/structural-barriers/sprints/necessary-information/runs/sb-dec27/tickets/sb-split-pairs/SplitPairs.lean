import Mathlib

/-! Finite steps in the comparison of the two split matching descriptions. -/
namespace SplitPairs
open Finset

/-- Given a rank within an endpoint class, both code positions fit and
recover that rank. The second alphabet is reused across groups. -/
theorem positions (j f C : ℕ) (hc : 0 < C) (hj : j < f) :
    j / C < (f + C - 1) / C ∧ j % C < C ∧ C * (j / C) + j % C = j := by
  refine ⟨?_, Nat.mod_lt _ hc, Nat.div_add_mod _ _⟩
  apply (Nat.div_lt_iff_lt_mul hc).2
  rw [Nat.mul_comm]
  have h := Nat.div_add_mod (f + C - 1) C
  have r := Nat.mod_lt (f + C - 1) hc
  omega

/-- The range bound used in (3) and (5), stated entirely over naturals. -/
theorem packing {ι : Type*} (s : Finset ι) (f : ι → ℕ) (C : ℕ)
    (hc : 0 < C) (h : (∑ i ∈ s, f i) + s.card * C ≤ C * C) :
    (∑ i ∈ s, (f i + C - 1) / C) ≤ C := by
  apply Nat.le_of_mul_le_mul_right _ hc
  rw [Finset.sum_mul]
  calc
    _ ≤ ∑ i ∈ s, (f i + C) := by
      apply sum_le_sum
      intro i _
      exact (Nat.div_mul_le_self _ _).trans (Nat.sub_le _ _)
    _ = (∑ i ∈ s, f i) + s.card * C := by rw [sum_add_distrib, sum_const, smul_eq_mul]
    _ ≤ C * C := h

/-- There are enough group positions only if their total capacity
covers every record. In one class the stated integer count is necessary. -/
theorem required (f C groups : ℕ) (hc : 0 < C) (h : f ≤ groups * C) :
    (f + C - 1) / C ≤ groups := by
  apply Nat.lt_succ_iff.mp
  apply (Nat.div_lt_iff_lt_mul hc).2
  rw [Nat.succ_mul]
  omega

/-- Uniform conditional coverage with one sixth as many marks as vertices.
The input r is the mean missed fraction. -/
theorem residual (s r b e : ℝ) (hb : b^2 = 2/3) (hp : 0 ≤ b)
    (he : 0 ≤ e) (hr : 0 ≤ r)
    (hi : s - s^2/2 - 1/6 - 2*e ≤ r)
    (hv : s - 1/3 - 2*e ≤ r) :
    s - 2*r ≤ 1-b + 4*e := by
  have hlow : 2/3 ≤ b := by nlinarith
  have hupp : b ≤ 1 := by nlinarith
  by_cases h : s ≤ 1-b
  · linarith
  by_cases t : 2/3 ≤ s
  · linarith
  have prod := mul_nonneg (show 0 ≤ s-(1-b) by linarith) (show 0 ≤ b-s by linarith)
  nlinarith only [prod, hi, hb]

/-- Undo the conditioning on the first quarter and propagate its error. -/
theorem combine (b e early late : ℝ) (ha : early ≤ 1/4) (hl : late ≤ 1-b + 4*e) :
    early + (3/4)*late ≤ 1-3*b/4 + 3*e := by
  linarith

/-- The residual multiplier is the positive square root of three eighths.
Strict separation follows for every ordered pair of crossing prices. -/
theorem prices (v i b : ℝ) (hb : b^2 = 2/3) (hp : 0 ≤ b) (hi : v < i) :
    (3*b/4)^2 = 3/8 ∧ (v+i)/2 < v + (3*b/4)*(i-v) := by
  constructor
  · nlinarith only [hb]
  · have hs : 1/2 < 3*b/4 := by nlinarith
    nlinarith only [mul_pos (sub_pos.mpr hs) (sub_pos.mpr hi)]

end SplitPairs

#print axioms SplitPairs.positions
#print axioms SplitPairs.packing
#print axioms SplitPairs.required
#print axioms SplitPairs.residual
#print axioms SplitPairs.combine
#print axioms SplitPairs.prices
