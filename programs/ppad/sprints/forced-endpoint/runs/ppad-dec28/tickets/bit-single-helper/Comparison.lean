import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Unsigned and signed fields on a finite group of masks.
The raw covariance numerator uses sums, so its scale compared with (1)
in correlation.md is the same positive group-cardinality square on each side.
-/
namespace MaskComparison

open Finset Real
noncomputable section
variable {V I : Type*} [Fintype V] [AddCommGroup V]

def Character (f : V → ℝ) := ∀ x y, f (x + y) = f x * f y

lemma nonnegative {f : V → ℝ} (hf : Character f) : 0 ≤ ∑ x, f x := by
  by_cases h : ∀ y, f y = 1
  · simp [h]
  push_neg at h
  obtain ⟨y,hy⟩ := h
  have eq : f y * (∑ x, f x) = ∑ x, f x := by
    rw [mul_sum]
    apply Eq.trans _ (Equiv.sum_comp (Equiv.addLeft y) f)
    exact sum_congr rfl fun x _ => (hf y x).symm
  have : (f y - 1) * (∑ x, f x) = 0 := by rw [sub_mul, eq, one_mul, sub_self]
  exact (mul_eq_zero.mp this |>.resolve_left (sub_ne_zero.mpr hy)).ge

omit [Fintype V] in
lemma charMul {f g : V → ℝ} (hf : Character f) (hg : Character g) :
    Character (fun x => f x * g x) := by
  intro x y
  dsimp only
  rw [hf, hg]
  ring

variable (σ : I → V → ℝ)

def wt (s : Finset I) (h : I → ℝ) (x : V) :=
  exp (∑ i ∈ s, h i * σ i x)

omit [AddCommGroup V] in
lemma split [DecidableEq I] (s : Finset I) (i : I) (hi : i ∉ s)
    (sign : ∀ j x, σ j x = 1 ∨ σ j x = -1) (h : I → ℝ) (f : V → ℝ) :
    (∑ x, f x * wt σ (insert i s) h x) =
      cosh (h i) * (∑ x, f x * wt σ s h x) +
      sinh (h i) * (∑ x, (f x * σ i x) * wt σ s h x) := by
  classical
  rw [mul_sum, mul_sum, ← sum_add_distrib]
  apply sum_congr rfl
  intro x _
  have he : exp (h i * σ i x) = cosh (h i) + sinh (h i) * σ i x := by
    rcases sign i x with h1 | h1
    · rw [h1, mul_one, mul_one, cosh_add_sinh]
    · rw [h1, mul_neg_one, mul_neg_one, ← sub_eq_add_neg, cosh_sub_sinh]
  unfold wt
  rw [sum_insert hi, exp_add, he]
  ring

theorem first (s : Finset I) (char : ∀ i, Character (σ i))
    (sign : ∀ j x, σ j x = 1 ∨ σ j x = -1)
    (h k : I → ℝ) (cap : ∀ i, |h i| ≤ k i) (f : V → ℝ) (hf : Character f) :
    |∑ x, f x * wt σ s h x| ≤ ∑ x, f x * wt σ s k x := by
  classical
  induction s using Finset.induction_on generalizing f with
  | empty => simpa [wt] using (abs_of_nonneg (nonnegative hf)).le
  | @insert i s hi ih =>
    rw [split σ s i hi sign h f, split σ s i hi sign k f]
    have ch : |cosh (h i)| ≤ cosh (k i) := by
      rw [abs_of_pos (cosh_pos _), cosh_le_cosh]
      exact (cap i).trans (le_abs_self _)
    have sh : |sinh (h i)| ≤ sinh (k i) := by
      rw [abs_sinh, sinh_le_sinh]
      exact cap i
    apply (abs_add_le _ _).trans
    rw [abs_mul, abs_mul]
    exact add_le_add (mul_le_mul ch (ih f hf) (abs_nonneg _) (cosh_pos _).le)
      (mul_le_mul sh (ih _ (charMul hf (char i))) (abs_nonneg _) ((abs_nonneg _).trans sh))

def numerator (P Q W : V → ℝ) : ℝ :=
  (∑ x, P x * Q x * W x) * (∑ x, W x) -
    (∑ x, P x * W x) * (∑ x, Q x * W x)

lemma replicas (P Q W : V → ℝ) (hp : Character P) (hq : Character Q) :
    2 * numerator P Q W = ∑ z, (1-P z) * (1-Q z) *
        ∑ x, P x * Q x * (W x * W (x+z)) := by
  let A (x y : V) := (P x - P y) * (Q x - Q y) * (W x * W y)
  have expand : 2 * numerator P Q W = ∑ x, ∑ y, A x y := by
    have aux (x y : V) : A x y =
        (P x * Q x * W x) * W y + W x * (P y * Q y * W y) -
        (P x * W x) * (Q y * W y) - (Q x * W x) * (P y * W y) := by
      dsimp [A]
      ring
    simp only [aux, sum_sub_distrib, sum_add_distrib, ← mul_sum, ← sum_mul]
    unfold numerator
    ring
  rw [expand]
  simp only [mul_sum]
  rw [sum_comm (s := (univ : Finset V)) (t := (univ : Finset V))
    (f := fun z x => (1-P z) * (1-Q z) * (P x * Q x * (W x * W (x+z))))]
  apply sum_congr rfl
  intro x _
  rw [← Equiv.sum_comp (Equiv.addLeft x) (A x)]
  apply sum_congr rfl
  intro z _
  dsimp [A]
  rw [hp, hq]
  ring

def together (h : I → ℝ) (z : V) (i : I) := h i * (1 + σ i z)

omit [Fintype V] in
lemma combine (s : Finset I) (char : ∀ i, Character (σ i)) (h : I → ℝ) (x z : V) :
    wt σ s h x * wt σ s h (x+z) = wt σ s (together σ h z) x := by
  unfold wt
  rw [← exp_add, ← sum_add_distrib]
  congr 1
  apply sum_congr rfl
  intro i _
  unfold together
  rw [char i]
  ring

theorem compareNumerators (s : Finset I) (char : ∀ i, Character (σ i))
    (sign : ∀ j x, σ j x = 1 ∨ σ j x = -1)
    (h k : I → ℝ) (cap : ∀ i, |h i| ≤ k i) (p i : I) :
    |numerator (σ p) (σ i) (wt σ s h)| ≤ numerator (σ p) (σ i) (wt σ s k) := by
  apply le_of_mul_le_mul_left _ (show (0:ℝ) < 2 by norm_num)
  rw [← abs_of_pos (show (0:ℝ) < 2 by norm_num), ← abs_mul]
  simp only [abs_of_pos (show (0:ℝ) < 2 by norm_num)]
  rw [replicas _ _ _ (char p) (char i), replicas _ _ _ (char p) (char i)]
  apply (abs_sum_le_sum_abs _ _).trans
  refine sum_le_sum fun z _ => ?_
  have hn (j : I) : 0 ≤ 1 - σ j z := by rcases sign j z with a | a <;> rw [a] <;> norm_num
  have hp (j : I) : 0 ≤ 1 + σ j z := by rcases sign j z with a | a <;> rw [a] <;> norm_num
  have hh := mul_nonneg (hn p) (hn i)
  rw [abs_mul, abs_of_nonneg hh]
  apply mul_le_mul_of_nonneg_left _ hh
  simp only [combine σ s char]
  apply first σ s char sign _ _ _ _ (charMul (char p) (char i))
  intro j
  unfold together
  rw [abs_mul, abs_of_nonneg (hp j)]
  exact mul_le_mul_of_nonneg_right (cap j) (hp j)

#print axioms first
#print axioms replicas
#print axioms compareNumerators
end
end MaskComparison
