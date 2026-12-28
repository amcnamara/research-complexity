import Overlap

/- The same Chebyshev recurrence as in AffineUnion, with an order-dependent
   moment error and a one-sided lower threshold for the observed mass. -/
namespace CrossingCost
open AffineUnion

theorem price (E c : ℝ) (pos : 0 ≤ E) (small : |c| ≤ 2)
    (m : ℕ → ℕ → ℝ) (mom : ∀ i, |m 0 i| ≤ E * 2^i)
    (first : ∀ i, m 1 i = c * m 0 i - 2 * m 0 (i+1))
    (step : ∀ j i, m (j+2) i =
      2*c*m (j+1) i - 4*m (j+1) (i+1) - m j i)
    (j i : ℕ) : |m j i| ≤ E * 2^i * 13^j := by
  induction j using Nat.twoStepInduction generalizing i with
  | zero => simpa using mom i
  | one =>
    rw [first]
    apply (abs_sub ..).trans
    rw [abs_mul, abs_mul, abs_of_pos (show (0:ℝ)<2 by norm_num)]
    have b := mul_le_mul small (mom i) (abs_nonneg _) (by norm_num)
    have a := mom (i+1)
    rw [pow_succ] at a
    rw [pow_one]
    linarith [show 0 ≤ E * 2^i by positivity]
  | more j lo hi =>
    rw [step]
    apply (abs_sub ..).trans
    apply le_trans (add_le_add (abs_sub ..) (lo i))
    rw [abs_mul, abs_mul, abs_mul, abs_of_pos (show (0:ℝ)<2 by norm_num),
      abs_of_pos (show (0:ℝ)<4 by norm_num)]
    have b := mul_le_mul (mul_le_mul_of_nonneg_left small (by norm_num : (0:ℝ) ≤ 2))
      (hi i) (abs_nonneg _) (by norm_num)
    have a := hi (i+1)
    rw [pow_succ, pow_succ] at a
    rw [pow_succ] at b
    rw [pow_succ, pow_succ]
    linarith [show 0 ≤ E * 2^i * 13^j by positivity]

theorem outside (y z : ℝ) (lo : 1 ≤ y) (hi : y ≤ z) (j : ℕ) :
    T y j ≤ T z j ∧ T y (j+1) - T y j ≤ T z (j+1) - T z j := by
  induction j with
  | zero => simp [T,hi]
  | succ j ih =>
    have a : T y (j+1) ≤ T z (j+1) := by linarith
    have b : 0 ≤ T y (j+1) := by
      have q := (growth (sub_nonneg.mpr lo) (j+1)).1
      rw [show 1+(y-1) = y by ring] at q
      have n := mul_nonneg (sq_nonneg (((j+1:ℕ):ℝ))) (sub_nonneg.mpr lo)
      linarith
    refine ⟨a, ?_⟩
    rw [T, T]
    linarith [mul_le_mul (sub_le_sub hi (le_refl (1:ℝ))) a b (by linarith)]

theorem waveBounds (x q : ℝ) (h : 0 < q) (nonneg : 0 ≤ x) (prob : x ≤ 1)
    (j : ℕ) :
    0 ≤ T (1+q) j - T (1+q-2*x) j ∧
    T (1+q) j - T (1+q-2*x) j ≤ T (1+q) j + 1 ∧
    (q ≤ x → T (1+q) j - 1 ≤ T (1+q) j - T (1+q-2*x) j) := by
  have lower (r : ℝ) (hr : 1 ≤ r) : 1 ≤ T r j := by
    have low := (growth (sub_nonneg.mpr hr) j).1
    rw [show 1+(r-1) = r by ring] at low
    exact (le_add_of_nonneg_right (mul_nonneg (sq_nonneg _) (sub_nonneg.mpr hr))).trans low
  have b := lower (1+q) (by linarith)
  by_cases hy : 1 ≤ 1+q-2*x
  · have a := lower (1+q-2*x) hy
    have u := (outside _ (1+q) hy (by linarith) j).1
    exact ⟨by linarith,by linarith,by intro; linarith⟩
  · have a := abs_le.mp (oscillation (y := 1+q-2*x) (by linarith) (by linarith) j)
    exact ⟨by linarith,by linarith,by intro; linarith⟩

theorem oneSided (r walk iid err wh il : ℝ)
    (rpos : 1 < r) (lo : (r-1)*wh ≤ r-walk)
    (hi : r-iid ≤ (r+1)*il) (diff : |walk-iid| ≤ err) :
    wh ≤ ((r+1)*il + err)/(r-1) := by
  rw [le_div_iff₀ (by linarith : 0 < r-1), mul_comm]
  linarith [(abs_le.mp diff).1]

#print axioms waveBounds
#print axioms oneSided
#print axioms price
#print axioms outside
end CrossingCost
