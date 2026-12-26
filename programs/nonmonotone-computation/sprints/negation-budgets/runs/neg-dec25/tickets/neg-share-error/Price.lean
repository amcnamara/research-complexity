import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
The receiving inequality. R indexes restrictions, X the internal
tournaments and C the merged list after dropping zero coefficients.
The probability bound on heavy columns and existence of the signed
laws are hypotheses. No bound on any individual coefficient is used.
-/
noncomputable section
namespace UniformPrice

open Finset
variable {X C R : Type*} [Fintype X] [Fintype C] [Fintype R]

def pair (Y f : X → ℝ) : ℝ := ∑ x, Y x * f x

theorem test (Y f : X → ℝ) {V b : ℝ} (hb : 0 ≤ b)
    (norm : ∑ x, |Y x| ≤ V) (small : ∀ x, Y x ≠ 0 → |f x| ≤ b) :
    |pair Y f| ≤ V*b := by
  calc
    _ ≤ ∑ x, |Y x * f x| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ x, |Y x| * b := by
      refine sum_le_sum fun x _ => ?_
      by_cases h : Y x = 0
      · simp [h]
      rw [abs_mul]
      exact mul_le_mul_of_nonneg_left (small x h) (abs_nonneg _)
    _ ≤ _ := by rw [← sum_mul]; exact mul_le_mul_of_nonneg_right norm hb

def charged (h : C → Bool) (a : C → ℝ) :=
  ∑ c, if h c then a c else 0

theorem restriction (Y : X → ℝ) (W : C → X → ℝ) (a : C → ℝ)
    (h : C → Bool) {V e : ℝ} (hV : 0 < V) (he : 0 ≤ e)
    (mass : ∑ x, Y x = 1) (norm : ∑ x, |Y x| ≤ V)
    (bounded : ∀ c x, |W c x| ≤ 1)
    (zero : ∀ c, h c = false → pair Y (W c) = 0)
    (approx : ∀ x, Y x ≠ 0 → |1 - ∑ c, a c * W c x| ≤ e) :
    1/V - e ≤ charged h (fun c => |a c|) := by
  have identity : pair Y (fun x => 1 - ∑ c, a c * W c x) =
      1 - ∑ c, a c * pair Y (W c) := by
    unfold pair
    simp_rw [mul_sub, mul_one, mul_sum]
    rw [sum_sub_distrib, mass, sum_comm]
    congr 1
    exact sum_congr rfl fun c _ => sum_congr rfl fun x _ => mul_left_comm _ _ _
  have herr := (le_abs_self _).trans (test Y _ he norm approx)
  rw [identity] at herr
  have cost : (∑ c, a c * pair Y (W c)) ≤
      charged h (fun c => |a c|) * V := by
    unfold charged
    rw [sum_mul]
    refine sum_le_sum fun c _ => ?_
    cases hc : h c with
    | false => simp [zero c hc]
    | true =>
      simp only [if_true]
      apply (le_abs_self _).trans
      rw [abs_mul]
      apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
      simpa using test Y (W c) zero_le_one norm (fun x _ => bounded c x)
  rw [sub_le_iff_le_add, div_le_iff₀ hV]
  linarith

theorem average (p : R → ℝ) (h : R → C → Bool) (b : C → ℝ)
    {α d : ℝ} (pos : ∀ r, 0 ≤ p r) (one : ∑ r, p r = 1)
    (rare : ∀ c, (∑ r, if h r c then p r else 0) ≤ α)
    (nb : ∀ c, 0 ≤ b c) (all : ∀ r, d ≤ charged (h r) b) :
    d ≤ α * ∑ c, b c := by
  calc
    d = ∑ r, p r * d := by rw [← sum_mul, one, one_mul]
    _ ≤ ∑ r, p r * charged (h r) b :=
      sum_le_sum fun r _ => mul_le_mul_of_nonneg_left (all r) (pos r)
    _ = ∑ c, (∑ r, if h r c then p r else 0) * b c := by
      simp_rw [charged, mul_sum, sum_mul]
      rw [sum_comm]
      refine sum_congr rfl fun c _ => sum_congr rfl fun r _ => ?_
      cases h r c <;> simp
    _ ≤ _ := by
      rw [mul_sum]
      exact sum_le_sum fun c _ => mul_le_mul_of_nonneg_right (rare c) (nb c)

theorem price (p : R → ℝ) (h : R → C → Bool) (a : C → ℝ)
    (Y : R → X → ℝ) (W : R → C → X → ℝ)
    {α V e : ℝ} (hV : 0 < V) (he : 0 ≤ e) (gap : e < 1/V)
    (pos : ∀ r, 0 ≤ p r) (one : ∑ r, p r = 1)
    (rare : ∀ c, (∑ r, if h r c then p r else 0) ≤ α)
    (mass : ∀ r, ∑ x, Y r x = 1) (norm : ∀ r, ∑ x, |Y r x| ≤ V)
    (bounded : ∀ r c x, |W r c x| ≤ 1)
    (zero : ∀ r c, h r c = false → pair (Y r) (W r c) = 0)
    (approx : ∀ r x, Y r x ≠ 0 → |1 - ∑ c, a c * W r c x| ≤ e) :
    1 ≤ α * Fintype.card C ∧ 1/V - e ≤ α * ∑ c, |a c| := by
  have each := fun r => restriction (Y r) (W r) a (h r) hV he
     (mass r) (norm r) (bounded r) (zero r) (approx r)
  refine ⟨?_, average p h _ pos one rare (fun _ => abs_nonneg _) each⟩
  suffices count : ∀ r, 1 ≤ charged (h r) (fun _ => 1) by
    simpa using average p h _ pos one rare (fun _ => zero_le_one) count
  intro r
  by_cases hit : ∃ c, h r c = true
  · obtain ⟨c, hc⟩ := hit
    unfold charged
    have lower := single_le_sum (f := fun j => if h r j then (1:ℝ) else 0)
      (fun j (_ : j ∈ (univ : Finset C)) => by cases h1 : h r j <;> simp [h1]) (mem_univ c)
    simpa [hc] using lower
  · have no : ∀ c, ¬h r c = true := not_exists.mp hit
    have contra := each r
    simp [charged, no] at contra
    exact False.elim ((not_le.mpr gap) (by simpa using contra))

#print axioms price

end UniformPrice
