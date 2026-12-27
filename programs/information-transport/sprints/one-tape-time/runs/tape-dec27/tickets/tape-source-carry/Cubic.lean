import Mathlib.Tactic.Ring
import Mathlib.Algebra.Field.Basic

/-!
In characteristic two, degrees at most two have constant differences.
The two basepoints of equal cubic differences at a nonzero direction
must either agree or be the ends of the same unordered pair.
-/
namespace CarryRows
variable {F : Type} [Field F]

theorem quadratic (two : ∀ z : F, z+z=0) (c b r x a : F) :
    (c*(x+a)^2+b*(x+a)+r) - (c*x^2+b*x+r) = c*a^2+b*a := by
  calc
    _ = c*a^2+b*a + (a+a)*c*x := by ring
    _ = _ := by rw [two]; ring

theorem cubicFactor (two : ∀ z : F, z+z=0) (x y a : F) :
    ((x+a)^3-x^3)-((y+a)^3-y^3) = a*(x-y)*(x-y-a) := by
  calc
    _ = a*(x-y)*(x-y-a)+(a+a)*(x-y)*(x+2*y+2*a) := by ring
    _ = _ := by rw [two]; ring

theorem cubicChange (two : ∀ z : F, z+z=0) {x y a : F}
    (ha : a ≠ 0) (hxy : x ≠ y) (diff : x-y ≠ a) :
    (x+a)^3-x^3 ≠ (y+a)^3-y^3 := by
  rw [← sub_ne_zero,cubicFactor two]
  exact mul_ne_zero (mul_ne_zero ha (sub_ne_zero.mpr hxy)) (sub_ne_zero.mpr diff)

end CarryRows
#print axioms CarryRows.quadratic
#print axioms CarryRows.cubicFactor
#print axioms CarryRows.cubicChange
