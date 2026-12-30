import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The support certificate needs no acyclicity once the two recursions
   have solutions. Triangularity supplies their existence in the note. -/
namespace CubicalPair

open Finset

variable {ι : Type*} [Fintype ι]

noncomputable def width (A : ι → ι → ℝ) (b t : ι → ℝ) (i : ι) :=
  b i + ∑ j, t j * A j i

noncomputable def pre (A : ι → ι → ℝ) (v r : ι → ℝ) (i : ι) :=
  v i + ∑ j, A i j * r j

def Feasible (A : ι → ι → ℝ) (b t : ι → ℝ) :=
  ∀ i, 0 ≤ t i ∧ t i ≤ width A b t i

theorem gap (A : ι → ι → ℝ) (b t v r : ι → ℝ) :
    (∑ i, b i * r i) - (∑ i, t i * v i) =
      ∑ i, (width A b t i * r i - t i * pre A v r i) := by
  have swap : (∑ i, (∑ j, t j * A j i) * r i) =
      ∑ i, t i * (∑ j, A i j * r j) := by
    simp only [Finset.sum_mul, Finset.mul_sum, mul_assoc]
    rw [Finset.sum_comm]
  simp only [width, pre, add_mul, mul_add, Finset.sum_sub_distrib, Finset.sum_add_distrib]
  rw [swap]
  ring

theorem endpoint (z u t : ℝ) (ht : 0 ≤ t) (hu : t ≤ u) :
    0 ≤ u * max 0 z - t * z ∧
    (u * max 0 z - t * z = 0 ↔ (0 < z → t = u) ∧ (z < 0 → t = 0)) := by
  rcases lt_trichotomy z 0 with hn | he | hp
  · rw [max_eq_left hn.le, mul_zero, zero_sub]
    constructor
    · exact neg_nonneg.mpr (mul_nonpos_of_nonneg_of_nonpos ht hn.le)
    · simp [hn, hn.ne, not_lt.mpr hn.le]
  · simp [he]
  · rw [max_eq_right hp.le, ← sub_mul]
    constructor
    · exact mul_nonneg (sub_nonneg.mpr hu) hp.le
    · simp [hp, hp.ne', not_lt.mpr hp.le, sub_eq_zero, eq_comm]

theorem support (A : ι → ι → ℝ) (b v r t : ι → ℝ)
    (gate : ∀ i, r i = max 0 (pre A v r i))
    (ht : Feasible A b t) :
    (∑ i, t i * v i) ≤ (∑ i, b i * r i) ∧
    ((∑ i, t i * v i) = (∑ i, b i * r i) ↔
      ∀ i, (0 < pre A v r i → t i = width A b t i) ∧
           (pre A v r i < 0 → t i = 0)) := by
  have localGap (i : ι) :
      0 ≤ width A b t i * r i - t i * pre A v r i ∧
      (width A b t i * r i - t i * pre A v r i = 0 ↔
       (0 < pre A v r i → t i = width A b t i) ∧
       (pre A v r i < 0 → t i = 0)) := by
    have e := endpoint (pre A v r i) (width A b t i) (t i) (ht i).1 (ht i).2
    rw [← gate i] at e
    exact e
  constructor
  · rw [← sub_nonneg, gap A b t v r]
    exact sum_nonneg fun i _ => (localGap i).1
  · rw [eq_comm, ← sub_eq_zero, gap A b t v r,
        Finset.sum_eq_zero_iff_of_nonneg (fun i _ => (localGap i).1)]
    exact ⟨fun h i => (localGap i).2.mp (h i (mem_univ i)),
           fun h i _ => (localGap i).2.mpr (h i)⟩

theorem shared (q c r : ι → ℝ) :
    (∑ i, (q i + c i) * r i) - (∑ i, q i * r i) = ∑ i, c i * r i := by
  simp only [add_mul, sum_add_distrib]
  ring

#print axioms gap
#print axioms endpoint
#print axioms support
#print axioms shared

end CubicalPair
