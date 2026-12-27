import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.Module.Pi
import Mathlib.Algebra.Algebra.Pi
import Mathlib.Algebra.BigOperators.Module
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! The signed comparison on one leaf and a whole partition, for arbitrary
finite orthogonal systems. The applications use the sign monomials, restricted
on columns to a known opposite sign. All integrals are positive linear forms. -/
namespace LiftCompletion

noncomputable section
open Finset

variable {X Y I : Type}
abbrev Mean (X : Type) := (X → ℝ) →ₗ[ℝ] ℝ
def Positive (P : Mean X) := ∀ f, 0 ≤ P (f * f)

variable (P : Mean X) (Q : Mean Y) (s : Finset I) (u : I → X → ℝ)
    (v : I → Y → ℝ)

def Orth (P : Mean X) (s : Finset I) (u : I → X → ℝ) : Prop :=
  ∀ i ∈ s, ∀ j ∈ s, i ≠ j → P (u i * u j) = 0

def mix (s : Finset I) (u : I → X → ℝ) (a : I → ℝ) := ∑ i ∈ s, a i • u i

theorem test (a : I → ℝ) (f : X → ℝ) :
    P (f * mix s u a) = ∑ i ∈ s, a i * P (f * u i) := by
  rw [mix, mul_sum, map_sum]
  refine sum_congr rfl fun i _ => ?_
  rw [mul_smul_comm, map_smul, smul_eq_mul]

theorem energy (ho : Orth P s u) (a : I → ℝ) :
    P (mix s u a * mix s u a) = ∑ i ∈ s, a i ^ 2 * P (u i * u i) := by
  rw [test]
  refine sum_congr rfl fun i hi => ?_
  rw [mul_comm (mix s u a), test, sum_eq_single_of_mem i hi]
  · ring
  · intro j hj h
    rw [ho i hi j hj h.symm, mul_zero]

theorem bessel (hp : Positive P) (ho : Orth P s u)
    (hn : ∀ i ∈ s, P (u i * u i) = 1) (f : X → ℝ) :
    ∑ i ∈ s, P (f * u i) ^ 2 ≤ P (f * f) := by
  let a := fun i => P (f * u i)
  have h₁ : P (f * mix s u a) = ∑ i ∈ s, P (f * u i) ^ 2 := by
    rw [test]
    exact sum_congr rfl fun i _ => (pow_two _).symm
  have h₂ : P (mix s u a * mix s u a) = ∑ i ∈ s, P (f * u i) ^ 2 := by
    rw [energy P s u ho]
    exact sum_congr rfl fun i hi => by rw [hn i hi, mul_one]
  have e := hp (f - mix s u a)
  rw [sub_mul, mul_sub, mul_sub, mul_comm (mix s u a) f,
    map_sub, map_sub, map_sub, h₁, h₂] at e
  linarith

theorem cauchy (hp : Positive P) (f g : X → ℝ) :
    P (f * g) ^ 2 ≤ P (f * f) * P (g * g) := by
  have h (a : ℝ) : 0 ≤ P (f * f) - a * P (f * g) -
      (a * P (f * g) - a * (a * P (g * g))) := by
    have h' := hp (f - a • g)
    rw [sub_mul, mul_sub, mul_sub, mul_smul_comm, smul_mul_assoc,
        smul_mul_assoc, mul_smul_comm, mul_comm g f, map_sub, map_sub, map_sub,
        map_smul, map_smul, map_smul] at h'
    exact h'
  rcases (hp g).eq_or_lt with z|z
  · rw [← z, mul_zero]
    by_cases hz : P (f * g) = 0
    · rw [hz]; exact le_of_eq (by ring)
    have e := h ((P (f * f) + 1) / P (f * g))
    rw [div_mul_cancel₀ _ hz, ← z, mul_zero, mul_zero] at e
    linarith [hp f]
  · have e := h (P (f * g) / P (g * g))
    rw [div_mul_cancel₀ _ z.ne', sub_self, sub_zero, div_mul_eq_mul_div] at e
    rw [sq]
    exact (div_le_iff₀ z).mp (sub_nonneg.mp e)

theorem leaf (hp : Positive P) (hq : Positive Q)
    (hu : Orth P s u) (hv : Orth Q s v)
    (hn : ∀ i ∈ s, P (u i * u i) = 1)
    (f : X → ℝ) (g : Y → ℝ) (w : I → ℝ) (D : ℝ)
    (hw : ∀ i ∈ s, w i ^ 2 * Q (v i * v i) ≤ D) (hd : 0 ≤ D) :
    (∑ i ∈ s, w i * P (f * u i) * Q (g * v i)) ^ 2 ≤ D * P (f * f) * Q (g * g) := by
  let a := fun i => w i * P (f * u i)
  have h : Q (mix s v a * mix s v a) ≤ D * P (f * f) := by
    rw [energy Q s v hv]
    refine le_trans ?_ (mul_le_mul_of_nonneg_left (bessel P s u hp hu hn f) hd)
    rw [mul_sum]
    refine sum_le_sum fun i hi => ?_
    dsimp [a]
    rw [mul_pow, mul_right_comm]
    exact mul_le_mul_of_nonneg_right (hw i hi) (sq_nonneg _)
  have c := cauchy Q hq g (mix s v a)
  rw [test, mul_comm (Q (g*g))] at c
  exact le_trans c (mul_le_mul_of_nonneg_right h (hq g))

/-- On a rail-certifying rectangle, each flipped coefficient product
has the opposite sign. The column basis in hv is already restricted to
the known opposite sign. The top-level flipped weights may be zero. -/
theorem paired (hp : Positive P) (hq : Positive Q)
    (hu : Orth P s u) (hv : Orth Q s v)
    (hn : ∀ i ∈ s, P (u i * u i) = 1)
    (f : X → ℝ) (g : Y → ℝ) (w z : I → ℝ) (D a : ℝ)
    (ua : I → X → ℝ) (va : I → Y → ℝ)
    (ha : a ^ 2 = 1)
    (hpos : ∀ i ∈ s, f * ua i = a • (f * u i))
    (hneg : ∀ i ∈ s, g * va i = (-a) • (g * v i))
    (hw : ∀ i ∈ s, (w i - z i) ^ 2 * Q (v i * v i) ≤ D) (hd : 0 ≤ D) :
    ((∑ i ∈ s, w i * P (f * u i) * Q (g * v i)) +
      (∑ i ∈ s, z i * P (f * ua i) * Q (g * va i))) ^ 2 ≤
    D * P (f * f) * Q (g * g) := by
  refine le_trans (le_of_eq ?_) (leaf P Q s u v hp hq hu hv hn f g
    (fun i => w i - z i) D hw hd)
  congr 1
  rw [← sum_add_distrib]
  refine sum_congr rfl fun i hi => ?_
  rw [hpos i hi, hneg i hi, map_smul, map_smul, smul_eq_mul, smul_eq_mul]
  linear_combination -z i * P (f * u i) * Q (g * v i) * ha

/-- The signed rectangle values sum to the rejected mass (row marginal
one), and the rectangle masses sum to it by the partition hypothesis. -/
theorem partition (value mass : I → ℝ) (β D : ℝ)
    (hs : ∑ i ∈ s, value i = β) (hm : ∑ i ∈ s, mass i = β)
    (hb : 0 ≤ β) (hd : 0 ≤ D) (hleaf : ∀ i ∈ s, value i ^ 2 ≤ D * mass i) :
    β ≤ (s.card : ℝ) * D := by
  rcases hb.eq_or_lt with z|z
  · rw [← z]
    exact mul_nonneg (Nat.cast_nonneg _) hd
  have c := sum_mul_sq_le_sq_mul_sq s (fun _ => (1 : ℝ)) value
  simp only [one_mul, hs, one_pow, sum_const, nsmul_eq_mul, mul_one] at c
  have q := sum_le_sum hleaf
  rw [← mul_sum, hm] at q
  rw [sq] at c
  apply le_of_mul_le_mul_right _ z
  rw [mul_assoc]
  exact c.trans (mul_le_mul_of_nonneg_left q (Nat.cast_nonneg _))

#print axioms paired
#print axioms partition

end
end LiftCompletion
