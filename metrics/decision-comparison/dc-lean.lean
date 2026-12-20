import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Four reports. Questions 0..3 are singletons, 4..6 are the pairs 01, 02, 03.
The other three pairs use complementary answers. -/
noncomputable section
namespace DecisionComparison
open Finset

abbrev Pattern := Fin 7 → Bool
abbrev Report := Fin 4

def count (a : Fin 7 → ℝ) := a 0 + a 1 + a 2 + a 3

def degree (a : Fin 7 → ℝ) : Report → ℝ :=
  ![a 4 + a 5 + a 6, a 4 + (1 - a 6) + (1 - a 5),
    a 5 + (1 - a 6) + (1 - a 4), a 6 + (1 - a 5) + (1 - a 4)]

def weight (a : Fin 7 → ℝ) (i : Report) :=
  4 * a (i.castLE (by decide)) + degree a i - count a

def answer (z : Pattern) (j : Fin 7) : ℝ := (z j).toNat

theorem total (a : Fin 7 → ℝ) : ∑ i, weight a i = 6 := by
  simp [Fin.sum_univ_succ, weight, degree, count, Fin.castLE]
  ring

set_option maxHeartbeats 2000000 in
private theorem checkBits : ∀ a b c d e f g : Bool,
    let s : ℤ := a.toNat + (b.toNat : ℤ) + c.toNat + d.toNat
    let x : ℤ := e.toNat
    let y : ℤ := f.toNat
    let z : ℤ := g.toNat
    max (s - (4 * (a.toNat : ℤ) + (x + y + z))) 0 +
    max (s - (4 * (b.toNat : ℤ) + (x + (1-z) + (1-y)))) 0 +
    max (s - (4 * (c.toNat : ℤ) + (y + (1-z) + (1-x)))) 0 +
    max (s - (4 * (d.toNat : ℤ) + (z + (1-y) + (1-x)))) 0 ≤ s := by
  decide +kernel

theorem deficit (z : Pattern) :
    ∑ i, max (-(weight (answer z) i)) 0 ≤ count (answer z) := by
  have h := checkBits (z 0) (z 1) (z 2) (z 3) (z 4) (z 5) (z 6)
  dsimp only at h
  have hr := (Int.cast_le (R := ℝ)).mpr h
  push_cast at hr
  simpa [Fin.sum_univ_succ, weight, degree, count, answer, Fin.castLE, neg_sub, ← add_assoc] using hr

def positive (z : Pattern) (i : Report) := max (weight (answer z) i) 0

def rule (z : Pattern) (i : Report) := positive z i / ∑ j, positive z j

theorem denominator (z : Pattern) : 6 ≤ ∑ i, positive z i :=
  (total (answer z)).symm.le.trans (sum_le_sum fun _ _ => le_max_left _ _)

theorem stochastic (z : Pattern) :
    (∀ i, 0 ≤ rule z i) ∧ ∑ i, rule z i = 1 := by
  have h : 0 < ∑ i, positive z i := lt_of_lt_of_le (by norm_num) (denominator z)
  refine ⟨fun _ => div_nonneg (le_max_right _ _) h.le, ?_⟩
  simp only [rule, div_eq_mul_inv, ← sum_mul, mul_inv_cancel₀ h.ne']

theorem pointwise (z : Pattern) (T : Finset Report) :
    6 * ∑ i ∈ T, rule z i ≤ (∑ i ∈ T, weight (answer z) i) + count (answer z) := by
  calc
    _ ≤ ∑ i ∈ T, positive z i := by
      rw [mul_sum]
      refine sum_le_sum fun i _ => ?_
      have h := denominator z
      rw [rule, ← mul_div_assoc, div_le_iff₀ (by linarith : 0 < ∑ j, positive z j), mul_comm]
      exact mul_le_mul_of_nonneg_left h (le_max_right _ _)
    _ ≤ ∑ i ∈ T, (weight (answer z) i + max (-(weight (answer z) i)) 0) := by
      refine sum_le_sum fun i _ => max_le ?_ ?_
      · exact le_add_of_nonneg_right (le_max_right _ _)
      · linarith [le_max_left (-(weight (answer z) i)) 0]
    _ ≤ _ := by
      rw [sum_add_distrib]
      exact add_le_add le_rfl ((sum_le_sum_of_subset_of_nonneg (subset_univ T)
        (fun _ _ _ => le_max_right _ _)).trans (deficit z))

#print axioms pointwise
#print axioms stochastic

/-- The seven required means, in question order. -/
def targets (b : Report → ℝ) : Fin 7 → ℝ :=
  ![b 0, b 1, b 2, b 3, b 0 + b 1, b 0 + b 2, b 0 + b 3]

variable (p : Pattern → ℝ) (b : Report → ℝ)
  (hp : ∀ z, 0 ≤ p z) (mass : ∑ z, p z = 1) (row : ∑ i, b i = 1)
  (means : ∀ j, ∑ z, p z * answer z j = targets b j)

include row means in
theorem countMean : ∑ z, p z * count (answer z) = 1 := by
  simp only [count, mul_add, sum_add_distrib, means]
  simp [Fin.sum_univ_succ] at row
  simp [targets, add_assoc, row]

include row means mass in
theorem weightMean (i : Report) : ∑ z, p z * weight (answer z) i = 6 * b i := by
  have c := countMean p b row means
  simp [Fin.sum_univ_succ] at row
  fin_cases i <;>
    simp [weight, degree, Fin.castLE, mul_add, mul_sub, sum_add_distrib, sum_sub_distrib,
      mul_left_comm (p _) (4 : ℝ), ← mul_sum, mass, c, means, targets] <;> linarith

include hp mass row means in
theorem upper (T : Finset Report) :
    (∑ z, p z * ∑ i ∈ T, rule z i) - (∑ i ∈ T, b i) ≤ 1 / 6 := by
  have h := sum_le_sum (s := univ) fun z _ =>
    mul_le_mul_of_nonneg_left (pointwise z T) (hp z)
  simp only [mul_add, sum_add_distrib, countMean p b row means,
    mul_left_comm (p _) (6 : ℝ), ← mul_sum] at h
  have e : ∑ z, p z * (∑ i ∈ T, weight (answer z) i) = 6 * ∑ i ∈ T, b i := by
    simp only [mul_sum]
    rw [sum_comm]
    simp_rw [weightMean p b mass row means]
  rw [e] at h
  linarith

include hp mass row means in
theorem eventError (T : Finset Report) :
    |(∑ z, p z * ∑ i ∈ T, rule z i) - (∑ i ∈ T, b i)| ≤ 1 / 6 := by
  refine abs_le.mpr ⟨?_, upper p b hp mass row means T⟩
  have h := upper p b hp mass row means Tᶜ
  have comp : (∑ z, p z * ∑ i ∈ T, rule z i) + (∑ z, p z * ∑ i ∈ Tᶜ, rule z i) = 1 := by
    rw [← sum_add_distrib]
    simp_rw [← mul_add, sum_add_sum_compl, fun z => (stochastic z).2, mul_one, mass]
  linarith [sum_add_sum_compl T b]

#print axioms eventError
end DecisionComparison
