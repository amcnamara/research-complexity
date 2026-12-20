import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace TagCheck

/-- Once the deleted position is specified, the remaining word has
    exactly one completion of each parity. -/
def forget {X : Type*} (p : X → Bool) (s : Bool) :
    {z : X × Bool // xor (p z.1) z.2 = s} ≃ X where
  toFun z := z.val.1
  invFun x := ⟨(x, xor (p x) s), by
    change xor (p x) (xor (p x) s) = s
    cases p x <;> cases s <;> rfl⟩
  left_inv z := by
    rcases z with ⟨⟨x,b⟩,h⟩
    change xor (p x) b = s at h
    apply Subtype.ext
    change (x, xor (p x) s) = (x,b)
    rw [← h]
    cases p x <;> cases b <;> rfl
  right_inv _ := rfl

/-- Invert the tagged binary kernel before merging shell estimates. -/
theorem tag (a b d : ℝ) (hd : 0 < d) :
    let z := a+(1-d)*b
    let o := d*b
    (z-(1-d)*o/d, o/d) = (a,b) := by
  dsimp
  apply Prod.ext <;> dsimp <;> field_simp
  ring

/-- Square of the normal-affinity bound is below the promised slack. -/
theorem normal (r : ℝ) (h : 0 ≤ r) (lo : 9 ≤ 10*r^2) (hi : r ≤ 1) :
    (1-r)^2 / (1+r^2) < (1/8:ℝ)^2 := by
  have hr : (9:ℝ)/10 ≤ r := by nlinarith
  have hd : 0 < 1+r^2 := by nlinarith
  rw [div_lt_iff₀ hd]
  nlinarith [mul_nonneg (sub_nonneg.mpr hr) (sub_nonneg.mpr hi)]

#print axioms forget
#print axioms tag
#print axioms normal
end TagCheck
