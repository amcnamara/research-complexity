import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Sign estimates for the two-word comparison and the change of both
base words in (16). The rate hypotheses come from the directed score.
The last argument uses a linear consequence of the quadratic score. -/

namespace TotalPrice

theorem forwardTail {L r q : ℝ} (positive : 0 < L) (close : q ≤ L * r) :
    -(r - q / (2*L)) + q / (8*L) ≤ -3*r/8 := by
  have aux : q / (8*L) ≤ r/8 := by
    apply (div_le_iff₀ (by linarith : 0 < 8*L)).mpr
    linarith
  have eq : q / (2*L) = 4*(q / (8*L)) := by
    field_simp
    ring
  linarith

theorem farTail {L r q : ℝ} (positive : 0 < L) (far : 4*L*r ≤ q) :
    r - q / (2*L) + q / (8*L) ≤ -r/2 := by
  have aux : r/2 ≤ q / (8*L) := by
    apply (le_div_iff₀ (by linarith : 0 < 8*L)).mpr
    linarith
  have eq : q / (2*L) = 4*(q / (8*L)) := by
    field_simp
    ring
  linarith

theorem backwardsTail {L r q : ℝ} (positive : 0 < L) (hq : 0 ≤ q) :
    r - q / (2*L) + q / (8*L) ≤ r := by
  have aux := div_nonneg hq (show (0:ℝ) ≤ 8*L by linarith)
  have eq : q / (2*L) = 4*(q / (8*L)) := by
    field_simp
    ring
  linarith

theorem comparison {L A B : ℝ} (positive : 0 < L) :
    0 < A - B - (A + B)/(2*L) ↔ (2*L+1)*B < (2*L-1)*A := by
  rw [sub_pos, div_lt_iff₀ (by linarith : 0 < 2*L)]
  constructor <;> intro h <;> linarith

def score (p q l : ℝ) := max (p-q) 0 ^ 2 ≤ l*(p+q)

theorem oneStep {p l : ℝ} (hl : 0 ≤ l) (h : score p 0 l) : p ≤ l := by
  by_contra! hh
  unfold score at h
  rw [sub_zero, add_zero, max_eq_left (by linarith)] at h
  nlinarith

theorem tangent {p q l : ℝ} (hl : 0 < l) (h : score p q l) :
    3*p ≤ 5*q + 4*l := by
  unfold score at h
  have lb := le_max_left (p-q) 0
  have hs := sq_nonneg (max (p-q) 0 - 2*l)
  have ha := mul_le_mul_of_nonneg_left lb hl.le
  apply le_of_mul_le_mul_left _ hl
  nlinarith

variable {I J : Type*} [Fintype I] [Fintype J]

theorem twoSteps (a : I → ℝ) (b : J → ℝ)
    (_ha : ∀ i, 0 ≤ a i) (hb : ∀ j, 0 ≤ b j)
    (_asum : ∑ i, a i = 1) (bsum : ∑ j, b j = 1)
    (W : I → J → ℝ) (Z : J → J → ℝ)
    {l : ℝ} (hl : 0 < l)
    (first : ∀ i, score (∑ j, b j * Z i j) 0 l)
    (second : ∀ j, score (∑ i, a i * W i j) (∑ i, b i * Z i j) l) :
    ∑ j, b j * ∑ i, a i * W i j ≤ 3*l := by
  have mid : ∑ j, b j * ∑ i, b i * Z i j ≤ l := by
    simp_rw [Finset.mul_sum]
    rw [Finset.sum_comm]
    calc
      _ = ∑ i, b i * ∑ j, b j * Z i j := by
        simp_rw [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro i _
        apply Finset.sum_congr rfl
        intro j _
        ring
      _ ≤ ∑ i, b i * l := Finset.sum_le_sum fun i _ =>
        mul_le_mul_of_nonneg_left (oneStep hl.le (first i)) (hb i)
      _ = l := by rw [← Finset.sum_mul, bsum, one_mul]
  have tang : 3*(∑ j, b j * ∑ i, a i * W i j) ≤
      5*(∑ j, b j * ∑ i, b i * Z i j) + 4*l := by
    calc
      _ ≤ ∑ j, b j * (5*(∑ i, b i * Z i j) + 4*l) := by
        rw [Finset.mul_sum]
        apply Finset.sum_le_sum
        intro j _
        rw [mul_left_comm]
        exact mul_le_mul_of_nonneg_left (tangent hl (second j)) (hb j)
      _ = _ := by
        simp_rw [mul_add, Finset.sum_add_distrib]
        rw [← Finset.sum_mul, bsum, one_mul, Finset.mul_sum]
        congr 1
        apply Finset.sum_congr rfl
        intro j _
        ring
  linarith


/-- Residual edge count (5). P is the set of remaining centers and E
the set of distinct undirected edges. The incidence may hold more than
once per edge. L bounds the incidence count for each center and list. -/
theorem edgeCount {P E : Type*} [Fintype P] [Fintype E]
    (charge : P → I → ℝ) (inc : P → I → E → ℝ) {L ρ : ℝ}
    (positive : 0 ≤ L) (cost : ∀ p, ∑ i, charge p i ≤ ρ)
    (nonneg : ∀ p i, 0 ≤ charge p i)
    (cover : ∀ e, 1 ≤ ∑ p, ∑ i, charge p i * inc p i e)
    (degree : ∀ p i, ∑ e, inc p i e ≤ L) :
    (Fintype.card E : ℝ) ≤ Fintype.card P * (ρ * L) := by
  calc
    _ = ∑ _e : E, (1:ℝ) := by simp
    _ ≤ ∑ e, ∑ p, ∑ i, charge p i * inc p i e :=
      Finset.sum_le_sum (fun e _ => cover e)
    _ ≤ ∑ _p : P, ρ * L := by
      rw [Finset.sum_comm]
      apply Finset.sum_le_sum
      intro p _
      rw [Finset.sum_comm]
      calc
        _ ≤ ∑ i, charge p i * L := by
          apply Finset.sum_le_sum
          intro i _
          rw [← Finset.mul_sum]
          exact mul_le_mul_of_nonneg_left (degree p i) (nonneg p i)
        _ ≤ ρ * L := by
          rw [← Finset.sum_mul]
          exact mul_le_mul_of_nonneg_right (cost p) positive
    _ = _ := by simp

#print axioms edgeCount
#print axioms forwardTail
#print axioms farTail
#print axioms backwardsTail
#print axioms comparison
#print axioms oneStep
#print axioms tangent
#print axioms twoSteps

end TotalPrice
