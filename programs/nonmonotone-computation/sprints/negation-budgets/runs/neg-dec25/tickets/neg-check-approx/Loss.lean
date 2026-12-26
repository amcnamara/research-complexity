import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- X is the support domain of the signed law. It may consist entirely of
   winnerless inputs. The pointwise error assumption is restricted to X. -/
noncomputable section
namespace ApproxCheck
open Finset

variable {X C I : Type} [Fintype X] [Fintype C] [Fintype I]

def test (w f : X → ℝ) : ℝ := ∑ x, w x * f x

theorem cap (w f : X → ℝ) {D a : ℝ} (norm : ∑ x, |w x| ≤ D) (ha : 0 ≤ a)
    (bounded : ∀ x, |f x| ≤ a) : |test w f| ≤ D * a := by
  calc
    _ ≤ ∑ x, |w x * f x| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ x, |w x| * a := sum_le_sum fun x _ => by
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (bounded x) (abs_nonneg _)
    _ ≤ _ := by rw [← sum_mul]; exact mul_le_mul_of_nonneg_right norm ha

def bit (b : Bool) : ℝ := if b then 1 else 0

/-- A single restriction. A column may survive even when its evaluation is
    zero. No control of the original list on the other inputs is used. -/
theorem local_price (w : X → ℝ) (f : C → X → ℝ) (c : C → ℝ) (live : C → Bool)
    {D ε : ℝ} (pos : 0 < D) (he : 0 ≤ ε) (unit : ∑ x, w x = 1)
    (norm : ∑ x, |w x| ≤ D) (col : ∀ j x, |f j x| ≤ 1)
    (kill : ∀ j, live j = false → test w (f j) = 0)
    (approx : ∀ x, |(∑ j, c j * f j x) - 1| ≤ ε) :
    1/D - ε ≤ ∑ j, |c j| * bit (live j) := by
  let g := fun x => (∑ j, c j * f j x) - 1
  have eq : test w g = (∑ j, c j * test w (f j)) - 1 := by
    simp only [test, g, mul_sub, mul_one, sum_sub_distrib, mul_sum, unit]
    rw [sum_comm]
    congr 1
    apply sum_congr rfl
    intro j _
    apply sum_congr rfl
    intro x _
    ring
  have low := (abs_le.mp (cap w g norm he approx)).1
  rw [eq] at low
  have high : ∑ j, c j * test w (f j) ≤ (∑ j, |c j| * bit (live j)) * D := by
    rw [sum_mul]
    apply sum_le_sum
    intro j _
    cases l : live j with
    | false => simp [bit, kill j l]
    | true =>
      have b := cap w (f j) norm zero_le_one (col j)
      calc
        _ ≤ |c j * test w (f j)| := le_abs_self _
        _ ≤ _ := by
          simp only [abs_mul, bit, if_true, mul_one]
          exact mul_le_mul_of_nonneg_left (by simpa using b) (abs_nonneg _)
  apply le_of_mul_le_mul_right _ pos
  rw [sub_mul, div_mul_cancel₀ _ pos.ne']
  linarith

/-- Charge an arbitrary nonnegative quantity per original column. -/
theorem sum_price (prob : I → ℝ) (live : I → C → Bool) (a : C → ℝ)
    {z δ : ℝ} (p : ∀ i, 0 ≤ prob i) (unit : ∑ i, prob i = 1) (hz : 0 ≤ z)
    (nonneg : ∀ j, 0 ≤ a j)
    (cover : ∀ i, δ ≤ ∑ j, a j * bit (live i j))
    (rare : ∀ j, (∑ i, prob i * bit (live i j)) * z ≤ 1) :
    δ*z ≤ ∑ j, a j := by
  calc
    _ = (∑ i, prob i * δ) * z := by rw [← sum_mul, unit, one_mul]
    _ ≤ (∑ i, prob i * ∑ j, a j * bit (live i j)) * z :=
      mul_le_mul_of_nonneg_right (sum_le_sum fun i _ =>
        mul_le_mul_of_nonneg_left (cover i) (p i)) hz
    _ = ∑ j, a j * ((∑ i, prob i * bit (live i j)) * z) := by
      simp only [mul_sum, sum_mul]
      rw [sum_comm]
      apply sum_congr rfl
      intro j _
      apply sum_congr rfl
      intro i _
      ring
    _ ≤ _ := sum_le_sum fun j _ => mul_le_of_le_one_right (nonneg j) (rare j)

theorem both (prob : I → ℝ) (live : I → C → Bool) (c : C → ℝ)
    {z D ε : ℝ} (p : ∀ i, 0 ≤ prob i) (unit : ∑ i, prob i = 1) (hz : 0 ≤ z)
    (strict : ε < 1/D)
    (cover : ∀ i, 1/D - ε ≤ ∑ j, |c j| * bit (live i j))
    (rare : ∀ j, (∑ i, prob i * bit (live i j)) * z ≤ 1) :
    z ≤ (Fintype.card C : ℝ) ∧ (1/D - ε) * z ≤ ∑ j, |c j| := by
  have one (i : I) : (1:ℝ) ≤ ∑ j, (1:ℝ) * bit (live i j) := by
    have ex : ∃ j, live i j = true := by
      by_contra h
      have all (j : C) : live i j = false := Bool.eq_false_iff.mpr (fun b => h ⟨j,b⟩)
      have bad := cover i
      simp [all, bit] at bad
      exact (not_lt_of_ge bad) (by simpa using strict)
    obtain ⟨j, hj⟩ := ex
    have nn (t : C) (_ : t ∈ univ) : 0 ≤ (1:ℝ) * bit (live i t) := by
      unfold bit
      split <;> simp
    simpa [bit, hj] using single_le_sum nn (mem_univ j)
  constructor
  · simpa using sum_price prob live (fun _ => 1) p unit hz (fun _ => zero_le_one) one rare
  · exact sum_price prob live _ p unit hz (fun j => abs_nonneg (c j)) cover rare

#print axioms cap
#print axioms local_price
#print axioms sum_price
#print axioms both
end ApproxCheck
