import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max

/-!
Finite mass accounting.  Events can be terminal supports or successes of a
monotone test. The rows in different components need not be independent.
-/
namespace PriorLaw

open Finset

theorem mixture {ι E : Type} (I : Finset ι) (w : ι → ℝ)
    (law : ι → E → ℝ) (endpoint : ι → E) (easy : E → Prop) (ε : ℝ)
    (weights : ∀ i ∈ I, 0 ≤ w i) (total : ∑ i ∈ I, w i = 1)
    (nonneg : ∀ i ∈ I, ∀ e, 0 ≤ law i e)
    (supports : ∀ i ∈ I, law i (endpoint i) = 1)
    (rare : ∀ i ∈ I, ∀ e, easy e → law i e ≤ ε) :
    let mix := fun e => ∑ i ∈ I, w i * law i e
    (∀ e, easy e → mix e ≤ ε) ∧ (∀ j ∈ I, w j ≤ mix (endpoint j)) := by
  dsimp
  constructor
  · intro e he
    calc
      _ ≤ ∑ i ∈ I, w i * ε := sum_le_sum fun i hi =>
        mul_le_mul_of_nonneg_left (rare i hi e he) (weights i hi)
      _ = ε := by rw [← sum_mul, total, one_mul]
  · intro j hj
    calc
      w j = w j * law j (endpoint j) := by rw [supports j hj, mul_one]
      _ ≤ ∑ i ∈ I, w i * law i (endpoint j) :=
        single_le_sum (f := fun i => w i * law i (endpoint j))
          (fun i hi => mul_nonneg (weights i hi) (nonneg i hi _)) hj

/-- Optimize the mask after the law, with no assumption of a product measure.
The inequalities are the exponentiated form of (5). -/
theorem heavy {α : Type} (masks : Finset α) (full : α) (hfull : full ∈ masks)
    (size : α → ℕ) (mass : α → ℝ) (q : ℕ)
    (initial : mass full = 1) (bounded : ∀ x ∈ masks, size x ≤ size full) :
    ∃ z ∈ masks, 1 ≤ mass z ^ q * 2 ^ (size full - size z) ∧
      ∀ x ∈ masks, size x ≤ size z →
        mass x ^ q * 2 ^ (size z - size x) ≤ mass z ^ q := by
  obtain ⟨z, hz, best⟩ := exists_max_image masks
    (fun z => mass z ^ q * (2 : ℝ) ^ (size full - size z)) ⟨full, hfull⟩
  refine ⟨z, hz, ?_, ?_⟩
  · simpa [initial] using best full hfull
  · intro x hx xz
    have zs := bounded z hz
    have diff : size full - size x = (size z - size x) + (size full - size z) := by omega
    have choice := best x hx
    rw [diff, pow_add, ← mul_assoc] at choice
    exact le_of_mul_le_mul_right choice (pow_pos zero_lt_two _)

/-- A terminal bound from any one surviving component, regardless of the
other components' conditional weights along the path. -/
theorem retained (run : ℕ → ℝ) (L : ℝ) (m : ℕ) (pos : 0 ≤ L)
    (step : ∀ i < m, run i ≤ L * run (i+1)) :
    run 0 ≤ L^m * run m := by
  induction m with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, mul_assoc]
    exact (ih (fun i hi => step i (by omega))).trans
      (mul_le_mul_of_nonneg_left (step n n.lt_succ_self) (pow_nonneg pos n))

#print axioms mixture
#print axioms heavy
#print axioms retained

end PriorLaw
