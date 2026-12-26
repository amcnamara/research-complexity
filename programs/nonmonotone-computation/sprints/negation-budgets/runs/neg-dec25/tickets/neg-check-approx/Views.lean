import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- From character agreement to simultaneous literal agreement.
   X may be an arbitrary finite space of complete tournaments.
   A is the set of comparisons seen on one allowed set of rows. -/
noncomputable section
namespace ApproxCheck
open Finset
variable {X E : Type} [Fintype X]
variable (read : E → X → Bool)

def sign (e : E) (x : X) : ℝ := if read e x then 1 else -1

def character (s : Finset E) (x : X) : ℝ := ∏ e ∈ s, sign read e x

def cylinder (w : X → ℝ) (pat : E → Bool) (s : Finset E) : ℝ :=
  ∑ x, w x * ∏ e ∈ s, (if read e x = pat e then (1:ℝ) else 0)

/-- Agreement on every character within one view is enough for every
    signed conjunction in that view. No sum over all unobserved edges. -/
theorem view {A : Finset E} (pat : E → Bool) (s : Finset E) (sub : s ⊆ A)
    (u v : X → ℝ)
    (agree : ∀ a ⊆ A, ∑ x, u x * character read a x = ∑ x, v x * character read a x) :
    cylinder read u pat s = cylinder read v pat s := by
  classical
  have reduce (d : X → ℝ)
      (zero : ∀ a ⊆ s, ∑ x, d x * character read a x = 0) :
      cylinder read d pat s = 0 := by
    clear agree sub u v
    induction s using Finset.induction_on generalizing d with
    | empty =>
      simpa [cylinder, character] using zero ∅ (by simp)
    | @insert e s ne ih =>
      let b : ℝ := if pat e then 1 else -1
      let f := fun x => d x * (if read e x = pat e then (1:ℝ) else 0)
      have pass (a : Finset E) (ha : a ⊆ s) :
          ∑ x, f x * character read a x = 0 := by
        have h₀ := zero a (ha.trans (subset_insert _ _))
        have h₁ := zero (insert e a) (insert_subset_insert e ha)
        have no : e ∉ a := fun h => ne (ha h)
        have twice : 2 * (∑ x, f x * character read a x) =
            (∑ x, d x * character read a x) +
            b * (∑ x, d x * character read (insert e a) x) := by
          rw [mul_sum, mul_sum, ← sum_add_distrib]
          apply sum_congr rfl
          intro x _
          unfold character
          rw [prod_insert no]
          cases h : read e x <;> cases p : pat e <;> simp [sign, f, b, h, p] <;> ring
        rw [h₀,h₁] at twice
        linarith
      have step := ih f pass
      simpa only [cylinder, prod_insert ne, f, mul_assoc] using step
  have z := reduce (fun x => u x - v x) (by
    intro a ha
    simp only [sub_mul, sum_sub_distrib, agree a (ha.trans sub), sub_self])
  simpa only [cylinder, sub_mul, sum_sub_distrib, sub_eq_zero] using z

/-- A small global perturbation of a law supported on good atoms loses
    little total and absolute mass on deleting the other atoms. -/
theorem trim {u v : X → ℝ} (bad : X → Bool) {η δ : ℝ}
    (unit : ∑ x, v x = 1)
    (before : ∑ x, |u x| ≤ 1 + η/2)
    (support : ∀ x, bad x = true → u x = 0)
    (move : ∑ x, |v x-u x| ≤ δ) :
    let y := fun x => if bad x then 0 else v x
    1-δ ≤ ∑ x, y x ∧ ∑ x, |y x| ≤ 1+η/2+δ := by
  intro y
  constructor
  · have sub : (∑ x, v x) - (∑ x, y x) ≤ ∑ x, |v x-u x| := by
      rw [← sum_sub_distrib]
      apply sum_le_sum
      intro x _
      by_cases hx : bad x = true
      · simpa [y, hx, support x hx] using le_abs_self (v x)
      · simp [y, hx]
    linarith
  · calc
      _ ≤ ∑ x, (|u x| + |v x-u x|) := by
        apply sum_le_sum
        intro x _
        by_cases hx : bad x = true
        · simp [y, hx, support x hx]
        · simpa [y, hx, add_comm] using abs_add_le (v x-u x) (u x)
      _ ≤ _ := by rw [sum_add_distrib]; exact add_le_add before move

theorem normalize (y : X → ℝ) {η δ : ℝ} (pos : 0 < η) (small : (2+η)*δ ≤ η/2)
    (lo : 1-δ ≤ ∑ x, y x) (hi : ∑ x, |y x| ≤ 1+η/2+δ) :
    let w := fun x => y x / ∑ t, y t
    (∑ x, w x) = 1 ∧ (∑ x, |w x|) ≤ 1+η ∧
      ∀ f : X → ℝ, (∑ x, y x * f x) = 0 → (∑ x, w x * f x) = 0 := by
  have p : 0 < ∑ x, y x := by
    have : δ < 1 := by
      by_contra! h
      nlinarith
    linarith
  intro w
  constructor
  · simp only [w, ← sum_div, div_self p.ne']
  constructor
  · simp only [w, abs_div, abs_of_pos p, ← sum_div]
    rw [div_le_iff₀ p]
    nlinarith
  · intro f h
    simp only [w, div_mul_eq_mul_div, ← sum_div, h, zero_div]

#print axioms view
#print axioms trim
#print axioms normalize
end ApproxCheck
