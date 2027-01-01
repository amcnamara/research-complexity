import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SwitchSecants
open Finset

theorem oneStep (l x y : ℝ) (a b : Bool) :
    ((if a then l+x else -(l+x)) - (if b then l+y else -(l+y)))^2 =
    (x-y)^2 + (if a = b then 0 else 4*(l+x)*(l+y)) := by
  cases a <;> cases b <;> simp <;> ring

theorem telescoping (r : ℕ) (x c w : ℕ → ℝ)
    (h : ∀ i < r, (x i - c i)^2 = (x (i+1) - c (i+1))^2 + w i) :
    (x 0-c 0)^2 = (x r-c r)^2 + ∑ i ∈ range r, w i := by
  induction r with
  | zero => simp
  | succ r ih =>
    rw [ih (fun i hi => h i (by exact Nat.lt_succ_of_lt hi)), h r (Nat.lt_succ_self r)]
    rw [sum_range_succ]
    ring

theorem interval (x c t : ℝ) :
    x^2 - 2*c*x + c^2 - t^2 = (x-(c-t))*(x-(c+t)) := by ring

theorem payment (a b l v : ℝ) (hl : 0 ≤ l) (hv : 0 ≤ v)
    (ha : l ≤ a) (hb : l ≤ b) (h : v ≤ l) :
    a*b-v^2 = (a-l)*b+l*(b-l)+(l^2-v^2) ∧
    0 ≤ (a-l)*b ∧ 0 ≤ l*(b-l) ∧ 0 ≤ l^2-v^2 :=
  ⟨by ring, mul_nonneg (sub_nonneg.mpr ha) (hl.trans hb),
    mul_nonneg hl (sub_nonneg.mpr hb), by nlinarith⟩

theorem twoProducts (a b v l : ℝ) (hl : 0 < l) (hv : 0 ≤ v)
    (ha : l ≤ a) (hb : l ≤ b) (h : v ≤ l) :
    a*b-v^2 = (a-v^2/l)*b+(v^2/l)*(b-l) ∧
    0 ≤ a-v^2/l ∧ 0 ≤ v^2/l ∧ 0 ≤ b-l := by
  have hv2 : v^2/l ≤ a := (div_le_iff₀ hl).mpr (by nlinarith)
  refine ⟨?_, sub_nonneg.mpr hv2, div_nonneg (sq_nonneg _) hl.le, sub_nonneg.mpr hb⟩
  have hw : (v^2/l)*l = v^2 := div_mul_cancel₀ _ hl.ne'
  linarith

theorem margin (m e l w t x : ℝ) (h : t^2 < e*l^2) :
    w + x^2 - t^2 = l^2*(m-e) + (w-l^2*m) + (e*l^2-t^2+x^2) ∧
      0 < e*l^2-t^2+x^2 :=
  ⟨by ring, by nlinarith [sq_nonneg x]⟩

theorem groupedTail (x t : ℝ) (low : -t ≤ x) (high : x ≤ t) :
    0 ≤ t^2 - x^2 := by
  nlinarith [mul_nonneg (show 0 ≤ t+x by linarith) (sub_nonneg.mpr high)]

#print axioms oneStep
#print axioms telescoping
#print axioms interval
#print axioms payment
#print axioms twoProducts
#print axioms margin
#print axioms groupedTail
end SwitchSecants
