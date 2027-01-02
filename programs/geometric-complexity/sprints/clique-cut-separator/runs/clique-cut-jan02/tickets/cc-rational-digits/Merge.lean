import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace MergeCorrections

/-- Weights of the pair inverse, grouped by how many prescribed ends are deleted. -/
theorem inverseCounts (r : ℝ) (hr : 2 < r) :
    let x := (r-2)/r
    let y := -(r-2)/(r*(r-1))
    let z := 2/(r*(r-1))
    (r*(r-1)/2*z = 1) ∧
      ((r-1)*y+(r-1)*(r-2)/2*z = 0) ∧
      (x+2*(r-2)*y+(r-2)*(r-3)/2*z = 0) ∧
      x - 2*r*y + r*(r-1)/2*z < 4 := by
  dsimp
  have rr : 0 < r := by linarith
  have rs : 0 < r-1 := by linarith
  refine ⟨?_, ?_, ?_, ?_⟩
  · field_simp
  · field_simp
    ring
  · field_simp
    ring
  · have h1 : (r-2)/r < 1 := (div_lt_one rr).2 (by linarith)
    have h2 : 2*r*(-(r-2)/(r*(r-1))) = -2*((r-2)/(r-1)) := by
      field_simp
      ring
    have h3 : (r-2)/(r-1) < 1 := (div_lt_one rs).2 (by linarith)
    have h4 : r*(r-1)/2*(2/(r*(r-1))) = 1 := by field_simp
    linarith

/-- A vanishing triple with a marker followed by a general triple.
The variables can be any one coordinate after projecting off the reserve. -/
theorem link (e u v w uw vw : ℝ)
    (marker : e-u-v = 0) (triple : e-u-v-w+uw+vw = 0) :
    u+v = e ∧ uw+vw = w := by
  constructor <;> linarith

theorem conflict (e u : ℝ) (odd : u+u=e) (held : u+u=u) : e = 0 := by
  linarith

theorem negativePair (ij lj j k : ℝ) (edge : ij+lj=j) (opp : j+k=0) :
    -ij=lj+k := by
  linarith

/-- A correction bounded by d times its weight fits the repeated reserve. -/
theorem absorbs (d weight margin mu delta : ℝ)
    (enough : d*weight ≤ margin) (prob : 0 ≤ mu)
    (bound : -(mu*(d*weight)) ≤ delta) : 0 ≤ margin*mu+delta := by
  linarith [mul_le_mul_of_nonneg_left enough prob]

#print axioms inverseCounts
#print axioms link
#print axioms conflict
#print axioms negativePair
#print axioms absorbs
end MergeCorrections
