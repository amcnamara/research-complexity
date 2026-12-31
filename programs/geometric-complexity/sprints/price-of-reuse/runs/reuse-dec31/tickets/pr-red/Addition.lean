import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Both diagonal certificates are subadditive, including zero diagonals.
Use unnormalized weights so the index set does not depend on the summand. -/
namespace ReuseAddition
open Finset
variable {I : Type} [Fintype I]

abbrev Table (I : Type) := I → I → ℝ

def NN (A : Table I) : Prop := ∀ i j, 0 ≤ A i j

def mass (A : Table I) (y : I → ℝ) : ℝ := ∑ i, y i * A i i

def kernel (A : Table I) (i j : I) : ℝ :=
  min (A i i * A j j) (A i j * A j i)

def cost (A : Table I) (y : I → ℝ) : ℝ :=
  ∑ i, ∑ j, (y i * y j) * kernel A i j

def EnergyBound (A : Table I) (p : ℝ) : Prop :=
  ∀ y : I → ℝ, (∀ i, 0 ≤ y i) → mass A y ^ 2 ≤ p * cost A y

def PackingBound (A : Table I) (p : ℝ) : Prop :=
  ∀ y : I → ℝ, (∀ i, 0 ≤ y i) →
    (∀ u v : I → ℝ, (∀ i, 0 ≤ u i) → (∀ i, 0 ≤ v i) →
       (∀ i j, u i * v j ≤ A i j) → mass (fun i j => u i * v j) y ≤ 1) →
    mass A y ≤ p

theorem add_mass (A B : Table I) (y : I → ℝ) :
    mass (A + B) y = mass A y + mass B y := by
  simp only [mass, Pi.add_apply, mul_add, sum_add_distrib]

theorem packing_add {A B : Table I} {p q : ℝ} (ha : NN A) (hb : NN B)
    (hA : PackingBound A p) (hB : PackingBound B q) : PackingBound (A + B) (p + q) := by
  intro y hy h
  rw [add_mass]
  apply add_le_add
  · exact hA y hy fun u v hu hv huv => h u v hu hv fun i j =>
      (huv i j).trans (le_add_of_nonneg_right (hb i j))
  · exact hB y hy fun u v hu hv huv => h u v hu hv fun i j =>
      (huv i j).trans (le_add_of_nonneg_left (ha i j))

omit [Fintype I] in
theorem kernel_super {A B : Table I} (ha : NN A) (hb : NN B) (i j : I) :
    kernel A i j + kernel B i j ≤ kernel (A + B) i j := by
  unfold kernel
  simp only [Pi.add_apply]
  apply le_min
  · apply (add_le_add (min_le_left _ _) (min_le_left _ _)).trans
    nlinarith [mul_nonneg (ha i i) (hb j j), mul_nonneg (hb i i) (ha j j)]
  · apply (add_le_add (min_le_right _ _) (min_le_right _ _)).trans
    nlinarith [mul_nonneg (ha i j) (hb j i), mul_nonneg (hb i j) (ha j i)]

theorem cost_nn {A : Table I} (ha : NN A) {y : I → ℝ} (hy : ∀ i, 0 ≤ y i) :
    0 ≤ cost A y := by
  exact sum_nonneg fun i _ => sum_nonneg fun j _ =>
    mul_nonneg (mul_nonneg (hy i) (hy j)) (le_min (mul_nonneg (ha i i) (ha j j))
      (mul_nonneg (ha i j) (ha j i)))

theorem cost_super {A B : Table I} (ha : NN A) (hb : NN B)
    {y : I → ℝ} (hy : ∀ i, 0 ≤ y i) : cost A y + cost B y ≤ cost (A + B) y := by
  unfold cost
  rw [← sum_add_distrib]
  apply sum_le_sum
  intro i _
  rw [← sum_add_distrib]
  apply sum_le_sum
  intro j _
  rw [← mul_add]
  exact mul_le_mul_of_nonneg_left (kernel_super ha hb i j) (mul_nonneg (hy i) (hy j))

theorem combine {u v p q a b : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) (ha : 0 ≤ a)
    (hb : 0 ≤ b) (hu : u ^ 2 ≤ p * a) (hv : v ^ 2 ≤ q * b) :
    (u + v) ^ 2 ≤ (p + q) * (a + b) := by
  have h := mul_le_mul hu hv (sq_nonneg v) (mul_nonneg hp ha)
  have h' : (2 * u * v) ^ 2 ≤ (p * b + q * a) ^ 2 := by
    nlinarith only [h, sq_nonneg (p * b - q * a)]
  have hx : 2 * u * v ≤ p * b + q * a := by
    by_contra! hbad
    have hn := add_nonneg (mul_nonneg hp hb) (mul_nonneg hq ha)
    have := mul_self_lt_mul_self hn hbad
    nlinarith only [this, h']
  nlinarith only [hu, hv, hx]

theorem energy_add {A B : Table I} {p q : ℝ} (ha : NN A) (hb : NN B)
    (hp : 0 ≤ p) (hq : 0 ≤ q) (hA : EnergyBound A p) (hB : EnergyBound B q) :
    EnergyBound (A + B) (p + q) := by
  intro y hy
  rw [add_mass]
  exact (combine hp hq (cost_nn ha hy) (cost_nn hb hy) (hA y hy) (hB y hy)).trans
    (mul_le_mul_of_nonneg_left (cost_super ha hb hy) (add_nonneg hp hq))

#print axioms packing_add
#print axioms kernel_super
#print axioms energy_add
end ReuseAddition
