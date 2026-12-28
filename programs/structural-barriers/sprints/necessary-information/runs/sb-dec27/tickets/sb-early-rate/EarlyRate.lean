import Mathlib

/-! Finite steps in the minimum early rate argument. -/
namespace EarlyRate
open Finset
noncomputable section

def c (j : ℕ) : ℝ := Nat.centralBinom j

lemma c_pos (j : ℕ) : 0 < c j := by
  unfold c
  exact_mod_cast Nat.centralBinom_pos j

lemma c_step (j : ℕ) : c (j + 1) = 2 * (2 * (j : ℝ) + 1) * c j / (j + 1) := by
  apply (eq_div_iff (by positivity : (j : ℝ) + 1 ≠ 0)).2
  rw [mul_comm]
  unfold c
  exact_mod_cast Nat.succ_mul_centralBinom_succ j

def ratio (j : ℕ) : ℝ := 4^j * c j / c (2*j)

/-- Recurrence (2), with the denominator cleared. -/
theorem ratio_step (j : ℕ) :
    ratio (j+1) * ((4*(j:ℝ)+1)*(4*j+3)) = ratio j * (4*(2*j+1)^2) := by
  have h := (c_pos (2*j)).ne'
  unfold ratio
  rw [show 2*(j+1) = 2*j+1+1 by omega, c_step j, c_step (2*j+1), c_step (2*j), pow_succ]
  push_cast
  field_simp
  ring

/-- The rational upper invariant x ≤ 2 - 1/t avoids logarithmic estimates. -/
lemma propagate (t x y : ℝ) (ht : 0 < t) (hx : 1 ≤ x) (hu : x*t ≤ 2*t-1)
    (hs : y * (t*(t+2)) = x * (t*(t+2)+1)) :
    1 ≤ y ∧ y*(t+4) ≤ 2*(t+4)-1 := by
  have hd : 0 < t*(t+2) := by positivity
  constructor
  · apply le_of_mul_le_mul_right _ hd
    rw [hs]
    nlinarith only [hx, mul_le_mul_of_nonneg_right hx hd.le]
  · apply le_of_mul_le_mul_right _ (mul_pos ht hd)
    calc
      _ = (x*t) * ((t*(t+2)+1)*(t+4)) := by linear_combination t*(t+4)*hs
      _ ≤ (2*t-1) * ((t*(t+2)+1)*(t+4)) :=
        mul_le_mul_of_nonneg_right hu (by positivity)
      _ ≤ _ := by linarith only [sq_nonneg t, ht]

lemma invariant (j : ℕ) :
    1 ≤ ratio j ∧ ratio j * (4*(j:ℝ)+1) ≤ 2*(4*j+1)-1 := by
  induction j with
  | zero => norm_num [ratio, c]
  | succ j ih =>
    push_cast
    rw [show 4*((j:ℝ)+1)+1 = (4*j+1)+4 by ring]
    apply propagate _ (ratio j) _ (by positivity) ih.1 ih.2
    convert ratio_step j using 1 <;> ring

/-- Exact normalized closure bound (1) for a half of size 2j. -/
theorem closure (j : ℕ) : 1 ≤ ratio j ∧ ratio j < 2 := by
  obtain ⟨hl, hu⟩ := invariant j
  refine ⟨hl, ?_⟩
  apply lt_of_mul_lt_mul_right _ (show 0 ≤ 4*(j:ℝ)+1 by positivity)
  linarith

/-- Distinguish full matching counts (3) from incident records (5).
Here x is the matching count on a-2 vertices and p on a vertices. -/
theorem twoCrossings (a p x : ℝ) (hp : p = (a-1)*x) :
    p^2 + 2*(a*(a-1)/2)^2*x^2 = p^2*(1+a^2/2) ∧
    p + a*(a-1)/2*a*(a-1)*x = p*(1+a^2*(a-1)/2) := by
  subst p
  constructor <;> ring

/-- One step of the estimate controlling the exact late floor. -/
theorem slackStep (b : ℝ) (hb : 64 ≤ b) :
    (3/4)*(1+32*(b+1)^3) < 1+32*b^3 := by
  have h : 0 ≤ b-64 := by linarith
  linarith only [h, sq_nonneg (b-64), pow_nonneg h 3]

/-- Fractional saving versus the distance to the repaired indicator in (12). -/
theorem repair (u z y : ℝ) (h0 : 0 ≤ u) (h1 : u ≤ 1)
    (hz : z = 0 ∨ z = 1) (hy : y = 0 ∨ y = 1) :
    u*(2*z-1) ≤ y - |u-y| + 2*z*(1-y) := by
  rcases hz with rfl | rfl <;> rcases hy with rfl | rfl <;>
    simp only [sub_zero, abs_of_nonneg h0, abs_of_nonpos (sub_nonpos.mpr h1)] <;> linarith

/-- Finite sum version. Each deleted endpoint costs at most two units. -/
theorem totalRepair {ι : Type*} (s : Finset ι) (u z y : ι → ℝ)
    (hu : ∀ j ∈ s, u j ∈ Set.Icc 0 1)
    (hz : ∀ j ∈ s, z j = 0 ∨ z j = 1)
    (hy : ∀ j ∈ s, y j = 0 ∨ y j = 1)
    (a k : ℝ) (ha : ∑ j ∈ s, y j = a)
    (hk : ∑ j ∈ s, z j * (1-y j) ≤ 2*k) :
    ∑ j ∈ s, u j * (2*z j-1) ≤ a - ∑ j ∈ s, |u j-y j| + 4*k := by
  have h := sum_le_sum (s := s) fun j hj =>
    repair (u j) (z j) (y j) (hu j hj).1 (hu j hj).2 (hz j hj) (hy j hj)
  simp only [sum_add_distrib, sum_sub_distrib, ha, mul_assoc, ← mul_sum] at h
  linarith only [h, hk]

/-- The entropy at a conditional mean absolute prediction error (15)
dominates the actual bit entropy, even for fractional first counts. -/
theorem mixedEntropy (q u : ℝ) (hq : q ∈ Set.Icc 0 1) (hu : u ∈ Set.Icc 0 1) :
    Real.binEntropy q ≤ Real.binEntropy ((1-u)*q + u*(1-q)) := by
  have hq' : 1-q ∈ Set.Icc (0:ℝ) 1 := ⟨sub_nonneg.mpr hq.2, sub_le_self _ hq.1⟩
  have h := Real.strictConcave_binEntropy.concaveOn.2 hq hq'
    (sub_nonneg.mpr hu.2) hu.1 (by ring : 1-u+u = 1)
  simp only [smul_eq_mul, Real.binEntropy_one_sub] at h
  linarith only [h]

end
end EarlyRate

#print axioms EarlyRate.ratio_step
#print axioms EarlyRate.closure
#print axioms EarlyRate.twoCrossings
#print axioms EarlyRate.slackStep
#print axioms EarlyRate.repair
#print axioms EarlyRate.totalRepair
#print axioms EarlyRate.mixedEntropy
