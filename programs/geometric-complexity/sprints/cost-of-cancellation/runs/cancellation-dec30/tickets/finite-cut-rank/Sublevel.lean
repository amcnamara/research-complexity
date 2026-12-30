import Mathlib.Data.Real.Archimedean
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Module.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Module
import Mathlib.Tactic.Ring

/-!
The rounding step in sublevel.md. The differences of the chosen points
are K times integer vectors. We return integer coefficients on the divided
differences and a convex representation with half the mass still at v.
-/

namespace FiniteCut
open Finset

variable {ι : Type*} [Fintype ι]

theorem latticeMidpoint {E : Type*} [AddCommGroup E] [Module ℝ E]
    (v p₀ : E) (p r : ι → E) (α : ι → ℝ) (K a : ℝ)
    (hK : 0 < K) (ha : 1 / K ≤ a)
    (mass : a + ∑ _i : ι, a = 1/2)
    (hd : ∀ i, p i - p₀ = K • r i)
    (hmid : (1/2 : ℝ) • v + (a • p₀ + ∑ i, a • p i) =
      p₀ + ∑ i, α i • (p i - p₀)) :
    ∃ (z : ι → ℤ) (b : ℝ) (w : ι → ℝ), 0 ≤ b ∧ (∀ i, 0 ≤ w i) ∧
      b + ∑ i, w i = 1/2 ∧
      p₀ + ∑ i, (z i : ℝ) • r i =
        (1/2 : ℝ) • v + (b • p₀ + ∑ i, w i • p i) := by
  let z : ι → ℤ := fun i => ⌊α i * K⌋
  let u : ι → ℝ := fun i => (α i * K - z i) / K
  have pos (i : ι) : 0 ≤ u i := div_nonneg (sub_nonneg.mpr (Int.floor_le _)) hK.le
  have bound (i : ι) : u i ≤ a := by
    apply le_trans _ ha
    apply div_le_div_of_nonneg_right _ hK.le
    exact (Int.fract_lt_one (α i * K)).le
  refine ⟨z, a + ∑ i, u i, fun i => a - u i, ?_, ?_, ?_, ?_⟩
  · exact add_nonneg ((div_nonneg zero_le_one hK.le).trans ha)
      (sum_nonneg fun i _ => pos i)
  · exact fun i => sub_nonneg.mpr (bound i)
  · rw [sum_sub_distrib]
    linarith
  · calc
      _ = (p₀ + ∑ i, α i • (p i - p₀)) - ∑ i, u i • (p i - p₀) := by
        rw [add_sub_assoc, ← sum_sub_distrib]
        apply congrArg (p₀ + ·)
        refine sum_congr rfl fun i _ => ?_
        rw [hd i, smul_smul, smul_smul, ← sub_smul]
        have mulK : u i * K = α i * K - z i := div_mul_cancel₀ _ hK.ne'
        rw [mulK, sub_sub_cancel]
      _ = _ := by
        rw [← hmid]
        simp_rw [smul_sub, sub_smul]
        rw [sum_sub_distrib, sum_sub_distrib, ← sum_smul]
        module

/-- Control a single coordinate of the half-mass contribution. -/
theorem transverseNoise (w y : ι → ℝ) (a : ℝ)
    (pos : ∀ i, 0 ≤ w i) (mass : ∑ i, w i = 1/2)
    (box : ∀ i, |y i| ≤ a) :
    |∑ i, w i * y i| ≤ a / 2 := by
  calc
    _ ≤ ∑ i, |w i * y i| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ i, w i * a := by
      refine sum_le_sum fun i _ => ?_
      rw [abs_mul, abs_of_nonneg (pos i)]
      exact mul_le_mul_of_nonneg_left (box i) (pos i)
    _ = _ := by rw [← sum_mul, mass]; ring

/-- A transverse coordinate at the outer radius cannot round back into
the unit-error sublevel. Here d is the transverse dimension. -/
theorem noEscape (d a t e : ℝ) (hd : 0 ≤ d) (ha : 1 ≤ a)
    (ht : |t| = 16 * (d + 1) * a) (he : |e| ≤ a / 2) :
    2 * a < |t / 2 + e| / (d + 1) - 1 := by
  have h := abs_sub (t / 2 + e) e
  rw [add_sub_cancel_right, abs_div, abs_of_pos (by norm_num : (0 : ℝ) < 2), ht] at h
  rw [lt_sub_iff_add_lt, lt_div_iff₀ (by linarith : 0 < d + 1)]
  nlinarith [mul_nonneg hd (sub_nonneg.mpr ha)]

/-- Sum the per-window bound including the loss of early pivots.
The memberships and the one-threshold loss are explicit hypotheses. -/
theorem lostWindows (cuts labels : Finset ℕ) (hit : ℕ → ℕ → ℕ)
    (rank : ℕ → ℕ) (H d h : ℕ)
    (enough : d ≤ labels.card + 3*h + 1)
    (occ : ∀ i ∈ labels, ∑ k ∈ cuts, hit k i = H)
    (cap : ∀ k ∈ cuts, ∑ i ∈ labels, hit k i ≤ rank k + 2*h) :
    H*d ≤ (∑ k ∈ cuts, rank k) + H + (3*H + 2*cuts.card)*h := by
  have t : labels.card * H ≤ ∑ k ∈ cuts, (rank k + 2*h) := by
    calc
      _ = ∑ i ∈ labels, H := by simp
      _ = ∑ i ∈ labels, ∑ k ∈ cuts, hit k i := sum_congr rfl fun i hi => (occ i hi).symm
      _ = ∑ k ∈ cuts, ∑ i ∈ labels, hit k i := sum_comm
      _ ≤ _ := sum_le_sum cap
  rw [sum_add_distrib, sum_const, smul_eq_mul] at t
  nlinarith [Nat.mul_le_mul_left H enough]

#print axioms latticeMidpoint
#print axioms transverseNoise
#print axioms noEscape
#print axioms lostWindows

end FiniteCut
