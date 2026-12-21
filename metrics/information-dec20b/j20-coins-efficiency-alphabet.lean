import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace EfficiencyAlphabet

/-- First factor of the filter, with its zero at zero explicit. -/
noncomputable def quotient : List ℝ → ℝ → ℝ
  | [], _ => 0
  | a :: l, x => 1/a + (1-x/a) * quotient l x

theorem hit (l : List ℝ) (x : ℝ) (hx : x ≠ 0) (mem : x ∈ l) :
    x * quotient l x = 1 := by
  induction l with
  | nil => simp at mem
  | cons a l ih =>
    rw [quotient]
    rcases List.mem_cons.mp mem with h | h
    · subst a
      rw [div_self hx, sub_self, zero_mul, add_zero, mul_one_div, div_self hx]
    · calc
        _ = x/a + (1-x/a) * (x * quotient l x) := by ring
        _ = 1 := by rw [ih h]; ring

theorem filter_on_union (l : List ℝ) (x : ℝ) (hx : x ≠ 0) (mem : x ∈ l) :
    x^2 * (quotient l x)^2 = 1 := by
  rw [← mul_pow, hit l x hx mem, one_pow]

/-- Normalized Newton relation for detected powers. -/
theorem normalized (m s r n : ℝ) (a b : ℕ) (hn : n ≠ 0) :
    m/n^a * (s/n^b) + r/n^(a+b) = (m*s+r)/n^(a+b) := by
  rw [pow_add]
  field_simp

/-- Riemann grid substitution, with u = t times the mode angle. -/
theorem scale (t θ a b v : ℝ) (ht : t ≠ 0) (h : θ ≠ 0) :
    2*(a-b)*v/t^3 =
    2*θ^2*(a*(θ*(v/(t*θ)^3)) - θ*(v/(t*θ)^3*b)) := by
  field_simp
  ring

#print axioms hit
#print axioms filter_on_union
#print axioms normalized
#print axioms scale
end EfficiencyAlphabet
