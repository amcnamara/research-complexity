import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SuffixInterior

/-- A coordinate perturbation of the uniform clique mixture has zero effect
on the two kinds of other edges, in cleared denominators. -/
theorem axis (r z : ℝ) :
    (r-2)*(z*(z-1))+z*(-(r-2)*(z-1)) = 0 ∧
    (r-2)*(r-3)*(z*(z-1))+2*(r-2)*z*(-(r-2)*(z-1))
        + z*(z-1)*((r-1)*(r-2)) = 0 := by
  constructor <;> ring

/-- Integer-quantized signs on the padded component. The observed value
never vanishes. Subtract the fixed background for the exact tie test. -/
theorem margin (a u t s q : ℝ) (pos : 0 < a)
    (gap : u ≤ -1 ∨ 0 ≤ u) (lo : 0 < q) (bg : q ≤ t) (small : t ≤ a/4)
    (eq : s = a*u+t) :
    (s ≤ -q ∨ q ≤ s) ∧ (s < 0 ↔ u < 0) ∧ (s-t = 0 ↔ u = 0) := by
  have ha : s-t = a*u := by linarith
  have tie : s-t = 0 ↔ u = 0 := by rw [ha,mul_eq_zero,or_iff_right pos.ne']
  rcases gap with h|h
  · have h' := mul_le_mul_of_nonneg_left h pos.le
    exact ⟨Or.inl (by linarith), ⟨fun _ => by linarith, fun _ => by linarith⟩, tie⟩
  · have h' := mul_nonneg pos.le h
    exact ⟨Or.inr (by linarith), ⟨fun _ => by linarith, fun _ => by linarith⟩, tie⟩

/-- A small facet reading extends to all large masks by adding a
quadratic penalty away from the required old hit count. -/
theorem facet (f c j r : ℝ) (hc : 0 ≤ c) (hf : -c ≤ f)
    (old : j = r → 0 ≤ f) (hits : j = r ∨ 1 ≤ (j-r)^2) :
    0 ≤ f + c*(j-r)^2 := by
  rcases hits with h|h
  · exact add_nonneg (old h) (mul_nonneg hc (sq_nonneg _))
  · linarith [mul_le_mul_of_nonneg_left h hc]

/-- A strict facet failure still separates the large point. -/
theorem outside (a f g : ℝ) (pos : 0 < a) (small : g ≤ a/4)
    (bad : f ≤ -1) : a*f+g < 0 := by
  linarith [mul_le_mul_of_nonneg_left bad pos.le]

#print axioms axis
#print axioms margin
#print axioms facet
#print axioms outside
end SuffixInterior
