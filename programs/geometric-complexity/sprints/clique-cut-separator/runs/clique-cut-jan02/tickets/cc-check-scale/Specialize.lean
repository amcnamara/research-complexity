import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Algebra.Ring.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Extract a positive limiting root from a bivariate eliminant.
Use its support after combining like terms. No simplicity, separation
of the approximating roots or nonzero specialization at zero is assumed. -/
namespace ScaleReview
open Finset Filter Topology

abbrev Exp := ℕ × ℕ

/-- Remove the smallest power of the deformation parameter, then specialize. -/
theorem special (S : Finset Exp) (c : Exp → ℤ) (d : ℕ)
    (least : ∀ p ∈ S, d ≤ p.1)
    (t x : ℕ → ℝ) (u : ℝ) (positive : ∀ n, 0 < t n)
    (ht : Tendsto t atTop (𝓝 0)) (hx : Tendsto x atTop (𝓝 u))
    (vanish : ∀ n, ∑ p ∈ S, (c p : ℝ) * t n ^ p.1 * x n ^ p.2 = 0) :
    ∑ p ∈ S with p.1 = d, (c p : ℝ) * u ^ p.2 = 0 := by
  let f (a b : ℝ) (p : Exp) := (c p : ℝ) * a ^ (p.1 - d) * b ^ p.2
  have div (n : ℕ) : ∑ p ∈ S, f (t n) (x n) p = 0 := by
    apply (mul_eq_zero.mp (show (t n)^d * (∑ p ∈ S, f (t n) (x n) p) = 0 from ?_)).resolve_left
    · exact pow_ne_zero _ (positive n).ne'
    rw [mul_sum, ← vanish n]
    refine sum_congr rfl fun p hp => ?_
    have e : t n ^ d * t n ^ (p.1 - d) = t n ^ p.1 := by
      rw [← pow_add, Nat.add_sub_of_le (least p hp)]
    unfold f
    conv => rhs; rw [← e]
    ring
  have lim : Tendsto (fun n => ∑ p ∈ S, f (t n) (x n) p)
      atTop (𝓝 (∑ p ∈ S, f 0 u p)) := by
    exact tendsto_finset_sum _ fun p _ =>
      (tendsto_const_nhds.mul (ht.pow (p.1 - d))).mul (hx.pow p.2)
  have hzero : Tendsto (fun n => ∑ p ∈ S, f (t n) (x n) p) atTop (𝓝 0) := by
    simpa only [div] using (tendsto_const_nhds (x := (0:ℝ)) (f := atTop (α := ℕ)))
  rw [← tendsto_nhds_unique lim hzero, sum_filter]
  refine sum_congr rfl fun p hp => ?_
  by_cases eq : p.1 = d
  · simp [f, eq]
  have h : p.1 - d ≠ 0 := Nat.sub_ne_zero_of_lt (lt_of_le_of_ne (least p hp) (Ne.symm eq))
  simp [f, eq, h]

/-- The active coefficient with smallest second exponent is a nonzero
integer. Higher exponents must together cancel it. -/
theorem rootCost (T : Finset Exp) (c : Exp → ℤ) (d : ℕ) (u : ℝ)
    (hne : T.Nonempty) (nz : ∀ p ∈ T, c p ≠ 0)
    (same : ∀ p ∈ T, p.1 = d)
    (pos : 0 < u) (small : u ≤ 1)
    (vanish : ∑ p ∈ T, (c p : ℝ) * u ^ p.2 = 0) :
    1 ≤ (∑ p ∈ T, |(c p : ℝ)|) * u := by
  obtain ⟨a, ha, least⟩ := exists_min_image T Prod.snd hne
  let term (p : Exp) := (c p : ℝ) * u ^ (p.2 - a.2)
  have h : u ^ a.2 * (∑ p ∈ T, term p) = 0 := by
    rw [mul_sum, ← vanish]
    refine sum_congr rfl fun p hp => ?_
    unfold term
    rw [mul_left_comm, ← pow_add, Nat.add_sub_of_le (least p hp)]
  have hsum := (mul_eq_zero.mp h).resolve_left (pow_ne_zero _ pos.ne')
  have tail : ∑ p ∈ T.erase a, term p = -(c a : ℝ) := by
    rw [sum_erase_eq_sub ha, hsum]
    simp [term]
  have unit : 1 ≤ |(c a : ℝ)| := by exact_mod_cast Int.one_le_abs (nz a ha)
  calc
    1 ≤ |(c a : ℝ)| := unit
    _ = |∑ p ∈ T.erase a, term p| := by rw [tail, abs_neg]
    _ ≤ ∑ p ∈ T.erase a, |term p| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ p ∈ T.erase a, |(c p : ℝ)| * u := by
      refine sum_le_sum fun p hp => ?_
      obtain ⟨ne, hmem⟩ := mem_erase.mp hp
      have strict : a.2 < p.2 := lt_of_le_of_ne (least p hmem)
        (fun eq => ne (Prod.ext ((same p hmem).trans (same a ha).symm) eq.symm))
      unfold term
      rw [abs_mul, abs_pow, abs_of_pos pos]
      apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
      exact pow_le_of_le_one pos.le small (Nat.sub_ne_zero_of_lt strict)
    _ ≤ ∑ p ∈ T, |(c p : ℝ)| * u :=
      sum_le_sum_of_subset_of_nonneg (erase_subset _ _) (fun _ _ _ => mul_nonneg (abs_nonneg _) pos.le)
    _ = _ := (sum_mul ..).symm

/-- A bound on the coefficient one-norm controls any positive limiting root. -/
theorem scale (S : Finset Exp) (c : Exp → ℤ) (G : ℝ)
    (hne : S.Nonempty) (nz : ∀ p ∈ S, c p ≠ 0)
    (one : 1 ≤ G) (budget : ∑ p ∈ S, |(c p : ℝ)| ≤ G)
    (t x : ℕ → ℝ) (u : ℝ) (positive : ∀ n, 0 < t n)
    (ht : Tendsto t atTop (𝓝 0)) (hx : Tendsto x atTop (𝓝 u)) (pos : 0 < u)
    (vanish : ∀ n, ∑ p ∈ S, (c p : ℝ) * t n ^ p.1 * x n ^ p.2 = 0) :
    1 ≤ G * u := by
  rcases le_total u 1 with small | big
  · obtain ⟨a, ha, least⟩ := exists_min_image S Prod.fst hne
    have hv := special S c a.1 least t x u positive ht hx vanish
    have hT : (S.filter (fun p => p.1 = a.1)).Nonempty := ⟨a, mem_filter.mpr ⟨ha, rfl⟩⟩
    refine (rootCost _ c a.1 u hT (fun p hp => nz p (mem_filter.mp hp).1)
      (fun _ hp => (mem_filter.mp hp).2) pos small hv).trans ?_
    apply mul_le_mul_of_nonneg_right _ pos.le
    exact (sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun _ _ _ => abs_nonneg _)).trans budget
  exact big.trans (le_mul_of_one_le_left pos.le one)

#print axioms special
#print axioms rootCost
#print axioms scale
end ScaleReview
