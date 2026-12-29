import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Triply logarithmic cost proof. Algebra after the transfer and stopping
steps in compare.md. -/
namespace ControlCompare
open Finset
noncomputable section

/-- No growth of the preceding constrained error when transporting through
a permutation. -/
theorem propagation (e : ℕ → ℝ) (init δ γ : ℝ)
    (a b low : ℕ → ℝ) (n : ℕ)
    (zero : e 0 ≤ 2*init) (steps : ∀ j, j < n →
      e (j+1) ≤ a j + e j + low j ∧ low j ≤ 2*δ + b j ∧ a j ≤ 2*γ ∧ b j ≤ 2*γ) :
    e n ≤ 2*init + (n:ℝ)*(2*δ+4*γ) := by
  induction n with
  | zero => simpa using zero
  | succ j ih =>
    have p := ih (fun i hi => steps i (by omega))
    obtain ⟨h₁,h₂,h₃,h₄⟩ := steps j (by omega)
    push_cast
    linarith

/-- Both terminal quadratic observables equal the same low-degree mass. -/
theorem terminal (x y a b p q c h e : ℝ)
    (ux : |x-a| ≤ h) (uy : |y-b| ≤ h)
    (ax : |a-p| ≤ 2*e) (byy : |b-q| ≤ 2*e)
    (px : p=c) (qy : q=c) :
    |x-y| ≤ 2*h + 4*e := by
  rw [abs_le] at ux uy ax byy ⊢
  constructor <;> linarith

/-- Exact merge over two control comparisons, one red success event, and
one comparison with the blue law. No independence of the two failures. -/
theorem merge (X Y A B C red blue hit u v t : ℝ)
    (light : 2 - hit ≤ X + Y)
    (legX : X-A ≤ u) (legY : Y-B ≤ v)
    (uniq : A+B ≤ 1+red+C) (transfer : C-blue ≤ t)
    (promise : red+blue ≤ 2/3) :
    1/3 ≤ hit+u+v+t := by linarith

theorem rates (w d h : ℕ) (clip : d = w/16) (large : 16 ≤ w)
    (res : h ≤ d) :
    4*d+d < w ∧ 2*(d+h) ≤ 4*d ∧ 2*d+d ≤ 4*d := by omega

variable {I : Type} [Fintype I]

/-- Summing a uniform error over exceptional leaves. -/
theorem average (w z err : I → ℝ) (B D C : ℝ)
    (pos : ∀ i, 0 ≤ w i) (norm : ∑ i, w i = 1)
    (mean : ∑ i, w i*z i ≤ B)
    (c : 0 ≤ C) (point : ∀ i, err i ≤ D+C*z i) :
    ∑ i, w i*err i ≤ D+C*B := by
  calc
    _ ≤ ∑ i, w i*(D+C*z i) :=
      sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (point i) (pos i)
    _ = D+C*∑ i, w i*z i := by
      simp_rw [mul_add, mul_left_comm _ C]
      rw [sum_add_distrib, ← sum_mul, ← mul_sum, norm, one_mul]
    _ ≤ _ := add_le_add_left (mul_le_mul_of_nonneg_left mean c) _

#print axioms propagation
#print axioms terminal
#print axioms merge
#print axioms rates
#print axioms average
end
end ControlCompare
