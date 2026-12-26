import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace SliceFourier
open Finset

variable {I : Type}

section
variable {X Y : Type} [DecidableEq I] [DecidableEq Y] [Fintype X] [Fintype Y]

/-- Within one live support the exterior characters are orthonormal. -/
theorem oneSupport (A : Finset I) (a : I → ℝ) (w : X → ℝ) (χ : I → X → ℝ)
    (ortho : ∀ i ∈ A, ∀ j ∈ A, (∑ x, w x * χ i x * χ j x) = if i = j then 1 else 0) :
    (∑ x, w x * (∑ i ∈ A, a i * χ i x)^2) = ∑ i ∈ A, (a i)^2 := by
  have pair (x : X) : w x * (∑ i ∈ A, a i * χ i x)^2 =
      ∑ i ∈ A, ∑ j ∈ A, (a i * a j) * (w x * χ i x * χ j x) := by
    rw [sq, sum_mul]
    simp_rw [mul_sum]
    apply sum_congr rfl
    intro i _
    apply sum_congr rfl
    intro j _
    ring
  simp_rw [pair]
  rw [sum_comm]
  apply sum_congr rfl
  intro i hi
  rw [sum_comm]
  simp_rw [← mul_sum]
  rw [sum_eq_single_of_mem i hi]
  · rw [ortho i hi i hi, if_pos rfl, mul_one, sq]
  · intro j hj h
    rw [ortho i hi j hj, if_neg (Ne.symm h), mul_zero]

/-- Take A to be the global characters meeting the mask at the desired
level and part to be intersection with the mask. -/
theorem level (A : Finset I) (a : I → ℝ) (w : X → ℝ) (χ : I → X → ℝ) (part : I → Y)
    (ortho : ∀ i ∈ A, ∀ j ∈ A, part i = part j →
      (∑ x, w x * χ i x * χ j x) = if i = j then 1 else 0) :
    (∑ x, w x * ∑ y, (∑ i ∈ A with part i = y, a i * χ i x)^2) =
      ∑ i ∈ A, (a i)^2 := by
  simp_rw [mul_sum]
  rw [sum_comm, ← sum_fiberwise_of_maps_to (s := A) (t := univ) (g := part)
    (fun _ _ => mem_univ _) (fun i => (a i)^2)]
  apply sum_congr rfl
  intro y _
  apply oneSupport
  intro i hi j hj
  exact ortho i (mem_filter.mp hi).1 j (mem_filter.mp hj).1
    ((mem_filter.mp hi).2.trans (mem_filter.mp hj).2.symm)

end

/-- Shift by s first. At t=0 this is the weight of degrees at least s. -/
def moment (A : Finset I) (w : I → ℝ) (d : I → ℕ) (s t : ℕ) :=
  ∑ i ∈ A, if s ≤ d i then w i * (↑((d i - s).choose t) : ℝ) else 0

theorem pascal (A : Finset I) (w : I → ℝ) (d : I → ℕ) (s t : ℕ) :
    moment A w d s (t+1) = moment A w d (s+1) t + moment A w d (s+1) (t+1) := by
  unfold moment
  rw [← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  rcases lt_trichotomy (d i) s with h|h|h
  · simp [Nat.not_le_of_lt h, Nat.not_le_of_lt (Nat.lt_succ_of_lt h)]
  · simp [h]
  · have e : d i - s = d i - (s+1) + 1 := by omega
    simp only [if_pos (Nat.le_of_lt h), if_pos (Nat.succ_le_iff.mpr h),
      e, Nat.choose_succ_succ, Nat.cast_add, mul_add]

/-- The binomial moments are bounded by the geometric tail scale to
the power t. Finite backward induction avoids infinite series. -/
theorem shifted (A : Finset I) (w : I → ℝ) (d : I → ℕ) (M r b : ℝ)
    (hM : 0 ≤ M) (hr : 0 ≤ r) (hb : 0 ≤ b) (rate : r * (1 + b) ≤ b)
    (tail : ∀ s, moment A w d s 0 ≤ M * r^s)
    (fuel s t : ℕ) (cut : ∀ i ∈ A, d i < s + fuel) :
    moment A w d s t ≤ M * r^s * b^t := by
  have nn (u v : ℕ) := mul_nonneg (mul_nonneg hM (pow_nonneg hr u)) (pow_nonneg hb v)
  induction fuel generalizing s t with
  | zero =>
    unfold moment
    rw [sum_eq_zero]
    · exact nn s t
    · intro i hi
      exact if_neg (Nat.not_le_of_lt (cut i hi))
  | succ fuel ih =>
    cases t with
    | zero => simpa using tail s
    | succ t =>
      have hs : ∀ i ∈ A, d i < s+1 + fuel := by
        intro i hi
        have := cut i hi
        omega
      rw [pascal]
      apply (add_le_add (ih (s+1) t hs) (ih (s+1) (t+1) hs)).trans
      calc
        _ = M * r^s * b^t * (r * (1+b)) := by rw [pow_succ, pow_succ]; ring
        _ ≤ M * r^s * b^t * b := mul_le_mul_of_nonneg_left rate (nn s t)
        _ = _ := by rw [pow_succ, mul_assoc]

theorem binomial (A : Finset I) (w : I → ℝ) (d : I → ℕ) (M r b : ℝ)
    (hM : 0 ≤ M) (hr : 0 ≤ r) (hb : 0 ≤ b) (rate : r * (1 + b) ≤ b)
    (tail : ∀ s, (∑ i ∈ A with s ≤ d i, w i) ≤ M * r^s)
    (N t : ℕ) (cut : ∀ i ∈ A, d i ≤ N) :
    (∑ i ∈ A, w i * (↑((d i).choose t) : ℝ)) ≤ M * b^t := by
  have h : ∀ s, moment A w d s 0 ≤ M * r^s := by
    intro s
    simpa [moment, sum_filter] using tail s
  have hf : ∀ i ∈ A, d i < 0 + (N+1) := by
    intro i hi
    simpa using Nat.lt_succ_of_le (cut i hi)
  simpa [moment] using shifted A w d M r b hM hr hb rate h (N+1) 0 t hf

#print axioms oneSupport
#print axioms level
#print axioms pascal
#print axioms shifted
#print axioms binomial
end SliceFourier
