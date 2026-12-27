import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Finite estimates for the two-partition threshold check. The first result
bounds the change of any Boolean expectation under a product tilt. The last
uses local linear functionals on finite fibers to certify a product degree. -/

namespace ThresholdCheck
open Finset

section Tilt
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- Density with respect to uniform bits when each sign has mean p. -/
def density (p : ℝ) (x : ι → Bool) : ℝ :=
  ∏ i, if x i then 1 + p else 1 - p

theorem mass (p : ℝ) :
    ∑ x : ι → Bool, density p x = (2 : ℝ) ^ Fintype.card ι := by
  let f : ι → Bool → ℝ := fun _ b => if b then 1 + p else 1 - p
  have h (i : ι) : ∑ b, f i b = 2 := by simp [f, Fintype.sum_bool]; ring
  change (∑ x : ι → Bool, ∏ i, f i (x i)) = _
  rw [← Fintype.prod_sum f]
  simp only [h, prod_const, card_univ]

theorem second (p : ℝ) :
    ∑ x : ι → Bool, (density p x) ^ 2 =
      (2 : ℝ) ^ Fintype.card ι * (1 + p ^ 2) ^ Fintype.card ι := by
  let f : ι → Bool → ℝ := fun _ b => (if b then 1 + p else 1 - p) ^ 2
  have h (i : ι) : ∑ b, f i b = 2 * (1 + p ^ 2) := by
    simp only [Fintype.sum_bool, f, Bool.false_eq_true, if_true, if_false]
    ring
  simp only [density, ← prod_pow]
  change (∑ x : ι → Bool, ∏ i, f i (x i)) = _
  rw [← Fintype.prod_sum f]
  simp only [h, prod_const, card_univ, mul_pow]

theorem centered (p : ℝ) :
    ∑ x : ι → Bool, (density p x - 1) ^ 2 =
      (2 : ℝ) ^ Fintype.card ι * ((1 + p ^ 2) ^ Fintype.card ι - 1) := by
  simp only [sub_sq, one_pow, mul_one, sum_add_distrib, sum_sub_distrib,
    ← mul_sum, second, mass]
  simp [Fintype.card_fun]
  ring

/-- Squared change of the expectation of a bounded function. -/
theorem variation (p : ℝ) (f : (ι → Bool) → ℝ) (hf : ∀ x, (f x) ^ 2 ≤ 1) :
    ((∑ x, f x * (density p x - 1)) / (2 : ℝ) ^ Fintype.card ι) ^ 2 ≤
      (1 + p ^ 2) ^ Fintype.card ι - 1 := by
  have h := sum_mul_sq_le_sq_mul_sq univ f (fun x => density p x - 1)
  have hb : (∑ x, (f x) ^ 2) ≤ (2 : ℝ) ^ Fintype.card ι := by
    refine (sum_le_sum (fun x _ => hf x)).trans_eq ?_
    simp [Fintype.card_fun]
  rw [div_pow, div_le_iff₀ (by positivity)]
  refine h.trans ((mul_le_mul_of_nonneg_right hb
    (sum_nonneg fun x _ => sq_nonneg (density p x - 1))).trans_eq ?_)
  rw [centered]
  ring

/-- None is left free. The other two outcomes prescribe one bit. -/
noncomputable def chance (p : ℝ) : Option Bool → ℝ
  | none => p
  | some _ => (1 - p) / 2

def fill (b : Bool) (a : ι → Option Bool) : ι → Bool :=
  fun i => (a i).getD b

private theorem one_bit (p : ℝ) (b y : Bool) :
    (∑ a : Option Bool, if a.getD b = y then chance p a else 0) =
      (if y then 1 + (if b then p else -p) else 1 - (if b then p else -p)) / 2 := by
  cases b <;> cases y <;> simp [Fintype.sum_option, Fintype.sum_bool, chance] <;> ring

/-- Pushing forward the ternary product law by a constant completion gives
exactly the biased product law on the Boolean cube. -/
theorem marginal (p : ℝ) (f : (ι → Bool) → ℝ) (b : Bool) :
    (∑ a, f (fill b a) * ∏ i, chance p (a i)) =
      (∑ y, f y * density (if b then p else -p) y) / (2 : ℝ) ^ Fintype.card ι := by
  let g : (ι → Bool) → ι → Option Bool → ℝ :=
    fun y i a => if a.getD b = y i then chance p a else 0
  calc
    _ = ∑ a : ι → Option Bool, ∑ y : ι → Bool, f y * ∏ i, g y i (a i) := by
      refine sum_congr rfl fun a _ => ?_
      rw [sum_eq_single (fill b a)]
      · simp [g, fill]
      · intro y _ hn
        have hne : ¬ ∀ i, (a i).getD b = y i := fun he => hn (funext he).symm
        obtain ⟨i, hi⟩ := not_forall.mp hne
        have hz : g y i (a i) = 0 := if_neg hi
        rw [prod_eq_zero (mem_univ i) hz, mul_zero]
      · simp
    _ = _ := by
      rw [sum_comm, div_eq_mul_inv, sum_mul]
      refine sum_congr rfl fun y _ => ?_
      rw [← mul_sum, ← Fintype.prod_sum (g y)]
      simp only [g, one_bit, prod_div_distrib, prod_const, card_univ, density]
      rw [div_eq_mul_inv, mul_assoc]

theorem endpoint_bound (p : ℝ) (f : (ι → Bool) → ℝ) (hf : ∀ x, (f x) ^ 2 ≤ 1) :
    (∑ a, (f (fill true a) - f (fill false a)) * ∏ i, chance p (a i)) ^ 2 ≤
      4 * ((1 + p ^ 2) ^ Fintype.card ι - 1) := by
  simp only [sub_mul, sum_sub_distrib, marginal, Bool.false_eq_true, if_true, if_false]
  have h₁ := variation p f hf
  have h₂ := variation (-p) f hf
  simp only [mul_sub, mul_one, sum_sub_distrib, sub_div, neg_sq] at h₁ h₂
  generalize (∑ x, f x * density p x) / (2 : ℝ) ^ Fintype.card ι = a at *
  generalize (∑ x, f x * density (-p) x) / (2 : ℝ) ^ Fintype.card ι = b at *
  generalize (∑ x, f x) / (2 : ℝ) ^ Fintype.card ι = c at *
  nlinarith [sq_nonneg (a + b - 2 * c)]

/-- A restriction is unstable if two completions in its Boolean interval
have different outputs. Complementing negatively weighted inputs reduces a
signed threshold on the free coordinates to the monotone case. -/
def unstable (f : (ι → Bool) → Bool) (a : ι → Option Bool) : Prop :=
  ∃ x y, fill false a ≤ x ∧ x ≤ fill true a ∧
    fill false a ≤ y ∧ y ≤ fill true a ∧ f x ≠ f y

omit [Fintype ι] [DecidableEq ι] in
private theorem extremes (a : ι → Option Bool) : fill false a ≤ fill true a := by
  intro i
  unfold fill
  cases a i <;> simp

omit [Fintype ι] [DecidableEq ι] in
private theorem interval (f : (ι → Bool) → Bool) (mono : Monotone f)
    (a : ι → Option Bool) :
    unstable f a ↔ f (fill false a) ≠ f (fill true a) := by
  have le := extremes a
  constructor
  · rintro ⟨x, y, lx, ux, ly, uy, ne⟩ eq
    apply ne
    exact le_antisymm
      ((mono ux).trans (eq.ge.trans (mono ly)))
      ((mono uy).trans (eq.ge.trans (mono lx)))
  · exact fun h => ⟨_, _, le_rfl, le, le, le_rfl, h⟩

open scoped Classical in
theorem instability (p : ℝ) (f : (ι → Bool) → Bool) (mono : Monotone f) :
    (∑ a : ι → Option Bool, if unstable f a then ∏ i, chance p (a i) else 0) ^ 2 ≤
      4 * ((1 + p ^ 2) ^ Fintype.card ι - 1) := by
  let g : (ι → Bool) → ℝ := fun x => if f x then 1 else 0
  have hf : ∀ x, (g x) ^ 2 ≤ 1 := by
    intro x
    simp only [g]
    split <;> norm_num
  refine le_trans (le_of_eq ?_) (endpoint_bound p g hf)
  congr 1
  refine sum_congr rfl fun a _ => ?_
  have le := extremes a
  have ordered := mono le
  simp only [interval f mono a, g]
  cases h₁ : f (fill false a) <;> cases h₂ : f (fill true a) <;>
    simp [h₁, h₂] at ordered ⊢
  exact False.elim ((by decide : ¬ true ≤ false) ordered)

end Tilt

section Product

variable {ι J K : Type*} [Fintype ι] [DecidableEq ι] [CommSemiring K] [Nontrivial K]
variable {X : ι → Type*} [∀ i, Fintype (X i)] [∀ i, DecidableEq (X i)]

/-- If the local dual weights annihilate all row factors below their degree
thresholds and take value one at the base point, a point polynomial on the
product has a term meeting all the thresholds at once. Each X i can itself
be a fiber. The local degree and annihilation hypotheses are inputs. -/
theorem product_term (base : ∀ i, X i) (d : ι → ℕ) (cost : J → ι → ℕ)
    (w : ∀ i, X i → K) (f : J → ∀ i, X i → K) (terms : Finset J) (c : J → K)
    (unit : ∀ i, w i (base i) = 1)
    (kill : ∀ j ∈ terms, ∀ i, cost j i < d i → ∑ z, w i z * f j i z = 0)
    (point : ∀ x : ∀ i, X i, (∑ j ∈ terms, c j * ∏ i, f j i (x i)) =
      if x = base then 1 else 0) :
    ∃ j ∈ terms, ∀ i, d i ≤ cost j i := by
  by_contra bad
  have mass_one : (∑ x : ∀ i, X i,
      (∑ j ∈ terms, c j * ∏ i, f j i (x i)) * ∏ i, w i (x i)) = 1 := by
    simp [point, ite_mul, unit]
  apply one_ne_zero (α := K)
  rw [← mass_one]
  simp only [sum_mul]
  rw [sum_comm]
  refine sum_eq_zero fun j hj => ?_
  have misses : ¬ ∀ i, d i ≤ cost j i := fun h => bad ⟨j, hj, h⟩
  obtain ⟨i, hi⟩ := not_forall.mp misses
  let g : ∀ t, X t → K := fun t z => w t z * f j t z
  have vanish : ∏ t, ∑ z, g t z = 0 :=
    prod_eq_zero (mem_univ i) (kill j hj i (lt_of_not_ge hi))
  rw [Fintype.prod_sum] at vanish
  calc
    _ = c j * ∑ x : ∀ t, X t, ∏ t, g t (x t) := by
      rw [mul_sum]
      refine sum_congr rfl fun x _ => ?_
      simp only [g, prod_mul_distrib, mul_assoc, mul_comm, mul_left_comm]
    _ = 0 := by rw [vanish, mul_zero]

end Product

#print axioms ThresholdCheck.variation
#print axioms ThresholdCheck.marginal
#print axioms ThresholdCheck.endpoint_bound
#print axioms ThresholdCheck.instability
#print axioms ThresholdCheck.product_term
end ThresholdCheck
