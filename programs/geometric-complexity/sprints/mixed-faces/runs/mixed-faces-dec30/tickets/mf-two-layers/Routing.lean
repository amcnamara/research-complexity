import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedRouting
noncomputable def sat (x : ℝ) := min 1 (max x 0)
noncomputable def clip (z h : ℝ) := max (z+h) 0 - max (z-h) 0 - h

/-- A nonempty step identifies a single owner, with full control. -/
theorem uniqueOwner {v t : ℝ} (conflict : v + t ≤ 0)
    (cap : 0 < sat (v-1)) : sat v = 1 ∧ sat t = 0 := by
  obtain ⟨_,mx⟩ := lt_min_iff.mp cap
  have hv : 0 < v-1 := (lt_max_iff.mp mx).resolve_right (lt_irrefl _)
  unfold sat
  rw [max_eq_right (by linarith : t ≤ 0), min_eq_right zero_le_one]
  exact ⟨min_eq_left (le_trans (by linarith) (le_max_left _ _)), rfl⟩

theorem largeDrop {r a b : ℝ} (h : 1 < 8*r*(a-b)) :
    sat (16*r*(a-b)-1) = 1 := by
  exact min_eq_left (le_trans (by linarith) (le_max_left _ _))

/-- The telescoping identity for arbitrary reference levels. -/
theorem splitTable (z : ℝ) (h : ℕ → ℝ) (n : ℕ) :
    ∑ k ∈ Finset.range n, (clip z (h (k+1)) - clip z (h k)) =
      clip z (h n) - clip z (h 0) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, ih]
    ring

theorem restore {z : ℝ} (hz : |z| ≤ 1) : clip z 1 - clip z 0 = z := by
  obtain ⟨h₁,h₂⟩ := abs_le.mp hz
  unfold clip
  rw [max_eq_left (by linarith : 0 ≤ z+1), max_eq_right (by linarith : z-1 ≤ 0)]
  simp

theorem increment {l u z : ℝ} (hl : 0 ≤ l) (hu : l ≤ u) (h : u ≤ 1) :
    |clip z u - clip z l| ≤ 1 := by
  unfold clip
  simp only [max_def]
  split_ifs <;> exact abs_le.mpr ⟨by linarith, by linarith⟩

#print axioms uniqueOwner
#print axioms largeDrop
#print axioms splitTable
#print axioms restore
#print axioms increment
end MixedRouting
