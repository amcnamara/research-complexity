import Mathlib.Tactic

namespace LiftThree.Guard.Routed

/-- A switch transmits one affine contribution at each position.
    The route is never provided as a separate input. -/
theorem accumulate {ι : Type} (I : Finset ι) (x : ι → ZMod 2) (s : ZMod 2) :
    (∑ i ∈ I, x i * s) = (∑ i ∈ I, x i) * s := by
  rw [Finset.sum_mul]

theorem choose (s u v : ZMod 2) :
    (1+s)*u+s*v = if s = 0 then u else v := by
  revert s u v
  decide

theorem disagree (s u v : ZMod 2) (h : u+v = 1) :
    (1+s)*u+s*v = u+s := by
  calc
    _ = u+s*(u+v) := by ring
    _ = _ := by rw [h, mul_one]

/-- No tuple of the triple matches both pins. All three coefficients are forced. -/
theorem marker (x y z : ZMod 2) :
    (x = 1 ∧ y+z = 0 ∧ x+y = 0 ∧ z = 1) ↔
      (x = 1 ∧ y = 1 ∧ z = 1) := by
  revert x y z
  decide

/-- An affine equation on enabled columns is inherited by their odd sum. -/
theorem project {ι : Type} (I : Finset ι)
    (w a b : ι → ZMod 2) (c d : ZMod 2)
    (odd : ∑ i ∈ I, w i = 1)
    (ok : ∀ i ∈ I, b i = c*a i + d) :
    ∑ i ∈ I, w i * b i = c*(∑ i ∈ I, w i * a i) + d := by
  calc
    _ = ∑ i ∈ I, (c * (w i * a i) + w i * d) := by
      refine Finset.sum_congr rfl ?_
      intro i hi
      rw [ok i hi]
      ring
    _ = _ := by rw [Finset.sum_add_distrib, ← Finset.mul_sum,
      ← Finset.sum_mul, odd, one_mul]

#print axioms accumulate
#print axioms choose
#print axioms disagree
#print axioms marker
#print axioms project

end LiftThree.Guard.Routed
