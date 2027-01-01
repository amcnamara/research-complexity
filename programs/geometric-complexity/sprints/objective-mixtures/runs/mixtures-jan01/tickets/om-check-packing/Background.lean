import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Module

/-! The lift argument needs two copies of the background.
Costs and masses below are unnormalized. -/
namespace PackingReview
open Finset

/-- The shortfall at an arbitrary winner of the single-background test. -/
theorem missing (hJ qJ q₀ qμ φ₀ φμ : ℝ) :
    (qJ + q₀ - hJ - φ₀) + (qJ + qμ - hJ - φμ) =
    (qJ + q₀ + qμ - hJ - φ₀ - φμ) - (hJ - qJ) := by ring

/-- For the repeated start, the proposed bound fails even for the best winner. -/
theorem repeated (M D r : ℝ) (large : 4*M < D) (start : r ≤ M-D) :
    r+r < -2*M-D := by linarith

/-- Three even masses p,q,r and four odd masses a,b,c,z.
The last three marginals each use one fresh and one old label. -/
theorem doubled_seven (p q r a b c z : ℝ)
    (e₁ : p+z = 2) (e₂ : q+z = 2) (e₃ : r+z = 2)
    (o₁ : a+q = 2) (o₂ : b+r = 2) (o₃ : c+p = 2)
    (hp : 0 ≤ p) (hz : 0 ≤ z) :
    p = 2-z ∧ q = 2-z ∧ r = 2-z ∧ a = z ∧ b = z ∧ c = z ∧
    0 ≤ z ∧ z ≤ 2 := by
  refine ⟨?_,?_,?_,?_,?_,?_,hz,?_⟩ <;> linarith

/-- E is the sum of the three fixed even prices and O the sum of the
four odd prices. The equality works in arbitrary edge coordinates. -/
theorem restore {V : Type*} [AddCommGroup V] [Module ℝ V] (U E O : V)
    (z : ℝ) (parity : U + E = O) :
    (2-z) • E + z • O = (2:ℝ) • E + z • U := by
  rw [← parity]
  module

/-- Cost identity at a single reverse step. B is the fixed height sum.
After removing the seven corners, Q is the cost of the remainder. -/
theorem cost (Q B U O z : ℝ) :
    (Q + (2-z)*B + z*O) + z*(U+B-O) = Q + z*U + 2*B := by ring

/-- A chosen output is any of the four odd atoms. The amount inserted
by peeling the next step cannot exceed this output mass. -/
theorem next_le (a b c z inserted : ℝ) (ha : a = z) (hb : b = z) (hc : c = z)
    (out : inserted ≤ a ∨ inserted ≤ b ∨ inserted ≤ c ∨ inserted ≤ z) :
    inserted ≤ z := by
  simpa [ha,hb,hc] using out

/-- A linear monochromatic reading on the restored price certifies
that the restored start has mass at most one, regardless of support. -/
theorem mono_cap {V I : Type*} [AddCommGroup V] [Module ℝ V]
    (loss : V →ₗ[ℝ] ℝ) (s : Finset I) (price : I → V) (w : I → ℝ)
    (start : I) (μ : V) (z : ℝ)
    (recover : ∑ i ∈ s, w i • price i = price start + μ)
    (nn : ∀ i ∈ s, 0 ≤ w i) (nonneg : ∀ i ∈ s, 0 ≤ loss (price i))
    (member : start ∈ s) (put : z ≤ w start)
    (mono : loss (price start) = 1) (mixed : loss μ = 0) :
    z ≤ 1 := by
  have hl := congrArg loss recover
  simp only [map_sum, map_smul, smul_eq_mul, map_add, mono, mixed, add_zero] at hl
  have v := single_le_sum (f := fun i => w i * loss (price i))
    (fun i hi => mul_nonneg (nn i hi) (nonneg i hi)) member
  dsimp only at v
  rw [mono,mul_one,hl] at v
  exact put.trans v

/-- Q i is the pure cost with steps beyond i already removed, C i is
the doubled fixed cost through i, and P i the corresponding signed drop.
The last z is a zero sentinel. Negative individual drops are allowed. -/
theorem live_cost (Q C P z : ℕ → ℝ) (D : ℝ) (n : ℕ)
    (p₀ : P 0 = 0) (c₀ : C 0 = 0) (start : z 0 ≤ 1) (last : z n = 0)
    (cap : ∀ i ≤ n, P i ≤ D) (dec : ∀ i < n, z (i+1) ≤ z i)
    (step : ∀ i < n, Q (i+1) + z i * (P (i+1) - P i) =
                          Q i + (C (i+1) - C i)) :
    Q 0 + C n - D ≤ Q n := by
  have inv (i : ℕ) (hi : i ≤ n) :
      Q 0 - D + z i * (D - P i) ≤ Q i - C i := by
    induction i with
    | zero =>
      have hd := cap 0 (Nat.zero_le n)
      rw [p₀] at hd
      rw [p₀,c₀,sub_zero,sub_zero]
      linarith [mul_le_mul_of_nonneg_right start hd]
    | succ i ih =>
      have v := mul_le_mul_of_nonneg_right (dec i hi) (sub_nonneg.mpr (cap (i+1) hi))
      linarith only [v, ih (by omega), step i hi]
  have s := inv n (le_refl _)
  rw [last, zero_mul] at s
  linarith

/-- Input bounds are on the restored two units of old mass and on
individual pure readings. The assembled support inequality follows
from the doubled price and live_cost, without assuming a bound on
the background deficit or the sum of the two residuals. -/
theorem repair (Q C P z : ℕ → ℝ) (n : ℕ) (D M hJ qJ q₀ qμ φ₀ φμ : ℝ)
    (p₀ : P 0 = 0) (c₀ : C 0 = 0) (start : z 0 ≤ 1) (last : z n = 0)
    (cap : ∀ i ≤ n, P i ≤ D) (dec : ∀ i < n, z (i+1) ≤ z i)
    (step : ∀ i < n, Q (i+1) + z i * (P (i+1) - P i) =
                          Q i + (C (i+1) - C i))
    (base : φ₀ + φμ - 2*M ≤ Q 0) (bg : C n = 2*hJ)
    (attain : Q n = 2*qJ + q₀ + qμ)
    (prefix_test : qJ + q₀ ≤ hJ + φ₀ + M - D)
    (pure : qμ ≤ φμ + M) (valid : qJ ≤ hJ) :
    let a := qJ + q₀ - hJ - φ₀
    let b := qJ + qμ - hJ - φμ
    (-2*M-D ≤ a+b) ∧ -3*M ≤ b ∧ D ≤ M-a ∧ M-a ≤ D+4*M ∧ hJ-qJ ≤ 4*M := by
  have c := live_cost Q C P z D n p₀ c₀ start last cap dec step
  dsimp only
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem mean_abs {I : Type*} (s : Finset I) (w r : I → ℝ) (M : ℝ)
    (hp : 0 ≤ M) (nn : ∀ i ∈ s, 0 ≤ w i) (one : ∑ i ∈ s, w i = 1)
    (pure : ∀ i ∈ s, r i ≤ M)
    (mean : -3*M ≤ ∑ i ∈ s, w i*r i) :
    ∑ i ∈ s, w i*|r i| ≤ 5*M := by
  have v (i : I) (hi : i ∈ s) : w i*|r i| ≤ w i*(2*M-r i) := by
    apply mul_le_mul_of_nonneg_left _ (nn i hi)
    rw [abs_le]
    constructor <;> linarith [pure i hi]
  have a := sum_le_sum v
  simp_rw [mul_sub] at a
  rw [sum_sub_distrib, ← sum_mul, one] at a
  linarith

#print axioms missing
#print axioms repeated
#print axioms doubled_seven
#print axioms restore
#print axioms cost
#print axioms next_le
#print axioms mono_cap
#print axioms live_cost
#print axioms repair
#print axioms mean_abs

end PackingReview
