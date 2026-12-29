import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The input and output bands may live on different history spaces.
Bound the averaged pairing by the two band energies, charging only
the upper tail on the input side. -/
namespace ControlTransport
open Finset
open scoped Classical
noncomputable section

variable {I J T : Type} [Fintype I] [Fintype J] [Fintype T]

def mass (S : I → Prop) (a : I → ℝ) := ∑ i, if S i then a i ^ 2 else 0

def band (h level r : ℕ) := level < r + h ∧ r ≤ level+h

def cut (A : J → I → ℝ) (b : J → ℝ) (a : I → ℝ)
    (e : J → ℕ) (f : I → ℕ) (t : ℕ) : ℝ :=
  ∑ j, ∑ i, b j * A j i * a i * ((if f i ≤ t then 1 else 0) -
    if e j ≤ t then 1 else 0)

/-- Rectangular crossing terms vanish outside the simultaneous bands. -/
theorem localize (A : J → I → ℝ) (b : J → ℝ) (a : I → ℝ)
    (e : J → ℕ) (f : I → ℕ) (h t : ℕ)
    (near : ∀ j i, A j i ≠ 0 → e j ≤ f i+h ∧ f i ≤ e j+h) :
    cut A b a e f t =
      cut A (fun j => if band h t (e j) then b j else 0)
        (fun i => if band h t (f i) then a i else 0) e f t := by
  unfold cut
  refine sum_congr rfl fun j _ => sum_congr rfl fun i _ => ?_
  by_cases n : A j i = 0
  · simp [n]
  have nn := near j i n
  by_cases h₁ : f i ≤ t
  · by_cases h₂ : e j ≤ t
    · simp [h₁,h₂]
    · have h₃ : band h t (f i) := by unfold band; omega
      have h₄ : band h t (e j) := by unfold band; omega
      simp [h₃,h₄]
  · by_cases h₂ : e j ≤ t
    · have h₃ : band h t (f i) := by unfold band; omega
      have h₄ : band h t (e j) := by unfold band; omega
      simp [h₃,h₄]
    · simp [h₁,h₂]

theorem bands (a : I → ℝ) (w : T → ℝ) (S : T → I → Prop) (R : I → Prop)
    (sub : ∀ t i, S t i → R i)
    (δ : ℝ) (cap : ∀ i, ∑ t, (if S t i then w t else 0) ≤ δ) :
    ∑ t, w t * mass (S t) a ≤ δ * mass R a := by
  unfold mass
  simp_rw [mul_sum]
  rw [sum_comm]
  refine sum_le_sum fun i _ => ?_
  by_cases r : R i
  · calc
      _ = (∑ t, if S t i then w t else 0) * a i ^ 2 := by
        rw [sum_mul]
        refine sum_congr rfl fun t _ => ?_
        by_cases h : S t i <;> simp [h]
      _ ≤ _ := by simpa [r] using mul_le_mul_of_nonneg_right (cap i) (sq_nonneg (a i))
  · have no (t : T) : ¬ S t i := fun a => r (sub t i a)
    simp [no, r]

/-- Normalize each nonzero tail and test vector first. Then twice the
absolute pairing is at most the sum of their squared band norms. -/
theorem averaged (a : I → ℝ) (b : J → ℝ) (w z : T → ℝ)
    (S : T → I → Prop) (Q : T → J → Prop) (R : I → Prop)
    (p : ∀ t, 0 ≤ w t) (sub : ∀ t i, S t i → R i)
    (δ : ℝ) (d : 0 ≤ δ)
    (capS : ∀ i, ∑ t, (if S t i then w t else 0) ≤ δ)
    (capQ : ∀ j, ∑ t, (if Q t j then w t else 0) ≤ δ)
    (na : mass R a ≤ 1) (nb : mass (fun _ => True) b ≤ 1)
    (point : ∀ t, 2 * |z t| ≤ mass (S t) a + mass (Q t) b) :
    |∑ t, w t * z t| ≤ δ := by
  have h := bands a w S R sub δ capS
  have g := bands b w Q (fun _ => True) (fun _ _ _ => trivial) δ capQ
  have c : 2 * |∑ t, w t * z t| ≤ (∑ t, w t * mass (S t) a) +
      ∑ t, w t * mass (Q t) b := by
    refine (mul_le_mul_of_nonneg_left (abs_sum_le_sum_abs _ _) (by norm_num : (0:ℝ) ≤ 2)).trans ?_
    rw [mul_sum, ← sum_add_distrib]
    refine sum_le_sum fun t _ => ?_
    rw [abs_mul, abs_of_nonneg (p t), mul_left_comm, ← mul_add]
    exact mul_le_mul_of_nonneg_left (point t) (p t)
  linarith [mul_le_mul_of_nonneg_left na d, mul_le_mul_of_nonneg_left nb d]

theorem tail (a : I → ℝ) (f : I → ℕ) (d : ℕ) (s : ℝ)
    (laplace : ∑ i, ((f i : ℝ)*a i)^2 ≤ s^2) :
    (d:ℝ)^2 * mass (fun i => d < 4 * f i) a ≤ 16*s^2 := by
  refine le_trans ?_ (mul_le_mul_of_nonneg_left laplace (by norm_num : (0:ℝ) ≤ 16))
  unfold mass
  rw [mul_sum,mul_sum]
  refine sum_le_sum fun i _ => ?_
  by_cases h : d < 4*f i
  · simp only [h, if_true, mul_pow]
    have r : (d:ℝ) ≤ 4*(f i:ℝ) := by exact_mod_cast h.le
    have v : (d:ℝ)^2 ≤ 16*(f i:ℝ)^2 := by nlinarith
    linarith [mul_le_mul_of_nonneg_right v (sq_nonneg (a i))]
  · simp only [h, if_false, mul_zero]
    exact mul_nonneg (by norm_num) (sq_nonneg _)

/-- Accumulation on the constrained law. The recurrence uses norm, not
squared norm. In particular there is no geometric growth. -/
theorem history (e : ℕ → ℝ) (init step : ℝ) (n : ℕ) (zero : e 0 ≤ init)
    (layer : ∀ i, i < n → e (i+1) ≤ e i + 3*step) :
    e n ≤ init + n*(3*step) := by
  induction n with
  | zero => simpa using zero
  | succ n ih =>
    have q := ih (fun i h => layer i (by omega))
    have p := layer n (by omega)
    push_cast
    linarith

theorem bernstein (f c y z err : ℝ)
    (first : |y - (f+c)| ≤ err)
    (second : |z - (f+c/2)| ≤ err/4) :
    |(2*z-y)-f| ≤ 3*err/2 := by
  rw [abs_le] at first second ⊢
  constructor <;> linarith

#print axioms localize
#print axioms bands
#print axioms averaged
#print axioms tail
#print axioms history
#print axioms bernstein
end
end ControlTransport
