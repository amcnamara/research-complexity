import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace CliqueBackground

/-- The ratio read off the pivot column makes the updated row vanish there. -/
theorem orthogonal {ι : Type*} (s : Finset ι) (x a b : ι → ℝ)
    (c : ℝ) (hc : (∑ i ∈ s, x i * b i) = c * (∑ i ∈ s, a i * b i)) :
    ∑ i ∈ s, (x i - c * a i) * b i = 0 := by
  simp_rw [sub_mul, mul_assoc, Finset.sum_sub_distrib, ← Finset.mul_sum]
  exact sub_eq_zero.mpr hc

/-- One factor can now be removed simultaneously for every surviving entry.
    Here x is an updated row, b the old pivot column, y an old column. -/
theorem eliminate {ι : Type*} [DecidableEq ι] (s : Finset ι) (p : ι)
    (x b y : ι → ℝ) (hp : p ∈ s) (hb : b p ≠ 0)
    (hx : ∑ i ∈ s, x i * b i = 0) :
    (∑ i ∈ s, x i * y i) =
      ∑ i ∈ s.erase p, x i * (y i - b i * (y p / b p)) := by
  have he : x p * (y p - b p * (y p / b p)) = 0 := by
    field_simp
  rw [Finset.sum_erase_eq_sub hp, he, sub_zero]
  simp_rw [mul_sub, ← mul_assoc, Finset.sum_sub_distrib, ← Finset.sum_mul, hx]
  ring

/-- The diagonal shift survives the rectangular pivot with two deleted labels. -/
theorem preserve (d x a b t : ℝ) :
    (d+x) - (a/t)*b = d + (x - (a/t)*b) := by ring

theorem majority (m h t bad : ℕ) (hsize : 2*h < m) (ht : t ≤ h)
    (hbad : bad ≤ h-t) : 2*bad < m-2*t := by omega

#print axioms orthogonal
#print axioms eliminate
#print axioms preserve
#print axioms majority

end CliqueBackground
