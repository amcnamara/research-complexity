import Mathlib.Data.Real.Basic
import Mathlib.Data.Fin.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace PathStability
open Finset

-- Choosing the straight edge with bit s at each layer leaves a path
-- exactly when consecutive edge bits match.
theorem connected {n : ℕ} (s : Fin (n+1) → Bool)
    (h : ∀ i : Fin n, s i.castSucc = s i.succ) : ∀ j, s j = s 0 := by
  intro j
  induction j using Fin.induction with
  | zero => rfl
  | succ i ih => exact (h i).symm.trans ih

theorem invalid_both {n : ℕ} (s : Fin (n+1) → Bool)
    (h : ¬ ∀ j, s j = s 0) :
    ∃ i : Fin n, s i.castSucc ≠ s i.succ ∧ (!s i.castSucc) ≠ (!s i.succ) := by
  by_contra hnone
  apply h
  apply connected
  intro i
  by_contra diff
  apply hnone
  exact ⟨i, diff, by simpa using diff⟩

theorem mixed {ι : Type*} (s : Finset ι) (a : ι → ℝ) (g t B e : ℝ)
    (bad : ∀ i ∈ s, |a i| ≤ e)
    (test : |2*g + (∑ i ∈ s, a i) - 2*t| ≤ B) :
    2*|g-t| ≤ B + (s.card : ℝ)*e := by
  have h : |∑ i ∈ s, a i| ≤ (s.card : ℝ)*e := by
    apply le_trans (abs_sum_le_sum_abs _ _)
    simpa using (sum_le_sum bad)
  obtain ⟨h1,h2⟩ := abs_le.mp h
  obtain ⟨h3,h4⟩ := abs_le.mp test
  rcases le_total t g with hgt | hgt
  · rw [abs_of_nonneg (sub_nonneg.mpr hgt)]
    linarith
  · rw [abs_of_nonpos (sub_nonpos.mpr hgt)]
    linarith

-- E = I minus the real cross Gram. Any kernel vector of I − E vanishes.
theorem trivial_kernel {ι : Type*} [Fintype ι] [Nonempty ι]
    (E : ι → ι → ℝ) (v : ι → ℝ)
    (row : ∀ i, ∑ j, |E i j| < 1)
    (hv : ∀ i, v i = ∑ j, E i j * v j) : ∀ i, v i = 0 := by
  obtain ⟨i, _, hmax⟩ := exists_max_image univ (fun j => |v j|) univ_nonempty
  have b : |v i| ≤ (∑ j, |E i j|) * |v i| := by
    calc
      |v i| = |∑ j, E i j * v j| := congrArg abs (hv i)
      _ ≤ ∑ j, |E i j * v j| := abs_sum_le_sum_abs _ _
      _ ≤ _ := by
        rw [sum_mul]
        exact sum_le_sum fun j hj => by
          rw [abs_mul]
          exact mul_le_mul_of_nonneg_left (hmax j hj) (abs_nonneg _)
  intro a
  by_contra neq
  have hpos : 0 < |v i| := lt_of_lt_of_le (abs_pos.mpr neq) (hmax a (mem_univ a))
  exact (not_lt.mpr b) (by simpa using mul_lt_mul_of_pos_right (row i) hpos)

#print axioms connected
#print axioms invalid_both
#print axioms mixed
#print axioms trivial_kernel
end PathStability
