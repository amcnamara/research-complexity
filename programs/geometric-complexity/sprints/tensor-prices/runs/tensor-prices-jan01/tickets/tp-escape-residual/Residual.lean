import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Local checks for local.md, grid.md, colors.md, cut.md and rigidity.md. -/
namespace SupportedResidual
open Finset

/-- The unit box of coefficients is inside the rank-plus-one simplex.
    Its base point is all minus one. Each other point increases a single
    coordinate by twice the dimension. -/
theorem box {I : Type*} [Fintype I] (u z : I → ℝ) (L N : ℝ)
    (n : N = (Fintype.card I : ℝ)) (hn : 0 < N)
    (bound : ∀ i, |z i| ≤ 1) :
    let b := L - ∑ i, u i
    let w := fun i => (1 + z i)/(2*N)
    (∀ i, 0 ≤ w i) ∧ (0 ≤ 1 - ∑ i, w i) ∧
    (1 - ∑ i, w i) * b + (∑ i, w i * (b + 2*N*u i)) = L + ∑ i, u i * z i := by
  intro b w
  have hd : 0 < 2*N := by linarith
  refine ⟨fun i => div_nonneg (by linarith [(abs_le.mp (bound i)).1]) hd.le, ?_, ?_⟩
  · have h : ∑ i, w i ≤ ∑ _i : I, 2/(2*N) := by
      apply sum_le_sum
      intro i _
      exact div_le_div_of_nonneg_right (by linarith [(abs_le.mp (bound i)).2]) hd.le
    rw [sum_const, card_univ, nsmul_eq_mul, ← n] at h
    have h1 : N * (2 / (2*N)) = 1 := by
      field_simp
      ring
    linarith
  · have split : ∑ i, w i * (b + 2*N*u i) =
        (∑ i, w i) * b + ∑ i, u i + ∑ i, u i * z i := by
      rw [sum_mul, ← sum_add_distrib, ← sum_add_distrib]
      apply sum_congr rfl
      intro i _
      dsimp [w]
      field_simp
      ring
    rw [split]
    dsimp [b]
    ring

/-- The fixed replacement wins wherever the residual sees a contact.
    Use the minimum gap over the body, before knowing it is nonnegative. -/
theorem leastGap {tau gap alt : ℝ} (ht : 1 < tau) (h : gap ≤ alt)
    (hr : 0 ≤ tau*gap - alt) : 0 ≤ gap ∧ (gap = 0 → alt = 0) := by
  constructor
  · apply nonneg_of_mul_nonneg_right _ (by linarith : 0 < tau-1)
    linarith
  · intro eq
    rw [eq] at h hr
    linarith

/-- Invert the scaled difference when the replacement is idempotent. -/
theorem recovered (tau a b : ℝ) (ht : 1 < tau) :
    (tau*a-b)/tau + (tau*b-b)/(tau*(tau-1)) = a := by
  have nz : tau ≠ 0 := by linarith
  have nd : tau-1 ≠ 0 := by linarith
  field_simp
  ring

/-- Bit products are imposed only on the bounded projected coordinates. -/
theorem bitProduct {x z q lo hi : ℝ} (bit : x = 0 ∨ x = 1)
    (h₀ : lo*x ≤ z) (h₁ : z ≤ hi*x)
    (h₂ : lo*(1-x) ≤ q-z) (h₃ : q-z ≤ hi*(1-x)) : z = x*q := by
  rcases bit with h | h <;> subst x <;> linarith

/-- At the successful terminal system even a tied endpoint at an earlier
    scale forces the intended bit at the last positive scale. -/
theorem activate {s a x z w D C : ℝ} (zero : D = 0)
    (lo : s-C*D ≤ w) (hi : w ≤ s) (bit : x = 0 ∨ x = a)
    (h₀ : 0 ≤ z) (h₁ : z ≤ w) (h₂ : z ≤ x) (h₃ : w-z ≤ a-x) :
    w = s ∧ (x = 0 → z = 0) ∧ (x = a → z = s) ∧ (z = 0 ∨ z = s) := by
  rw [zero] at lo
  have eq : w = s := by linarith
  have b₀ : x = 0 → z = 0 := by
    intro h
    linarith
  have b₁ : x = a → z = s := by
    intro h
    linarith
  exact ⟨eq, b₀, b₁, bit.imp b₀ b₁⟩

/-- Strict signs through duplicate digit descriptions and unequal scales. -/
theorem leading {a b c u v p q : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hc : 1 ≤ |c|) (hu : |u| ≤ a/4) (hv : |v| ≤ b/4)
    (left : p = a*c+u) (right : q = b*c+v) :
    (0 < p ∧ 0 < q) ∨ (p < 0 ∧ q < 0) := by
  obtain ⟨l₁, h₁⟩ := abs_le.mp hu
  obtain ⟨l₂, h₂⟩ := abs_le.mp hv
  rcases le_total 0 c with pos | neg
  · rw [abs_of_nonneg pos] at hc
    exact Or.inl ⟨by linarith [mul_le_mul_of_nonneg_left hc ha.le],
                  by linarith [mul_le_mul_of_nonneg_left hc hb.le]⟩
  · rw [abs_of_nonpos neg] at hc
    exact Or.inr ⟨by linarith [mul_le_mul_of_nonneg_left hc ha.le],
                  by linarith [mul_le_mul_of_nonneg_left hc hb.le]⟩

/-- A wrong word is excluded at a binary test by a maximizing vertex
    and the zero-word equation, regardless of which of its ties was used. -/
theorem safe {h t m : ℝ} (projected : t ≤ h) (atZero : 0 ≤ t-h)
    (atWord : 0 ≤ m+t-h) : t = h ∧ 0 ≤ m := by
  constructor <;> linarith

/-- Exact change of normalized barycentric coordinates and column inverse.
    x,p are the row and column classes. z is the linear tent prediction. -/
theorem patch (H d g l x p z a : ℝ) (h : 0 < 1+d*p*l) :
    H + d*x*a*g - d*p*g/(1+d*p*l)*(z+d*x*a*l) - H =
        d*g/(1+d*p*l)*((x-p)*a+p*(a-z)) := by
  have ne := ne_of_gt h
  field_simp
  ring


/-- One denominator bit, with the zero activation included. -/
theorem scaledBit {t b u e c : ℝ} (bit : b = 0 ∨ b = t)
    (val : |u| ≤ c*b) (diff : |e-u| ≤ c*(t-b)) :
    (b = 0 → u = 0) ∧ (b = t → u = e) ∧ (u = 0 ∨ u = e) := by
  have off : b = 0 → u = 0 := by
    intro h
    rw [h, mul_zero] at val
    exact abs_nonpos_iff.mp val
  have onBit : b = t → u = e := by
    intro h
    rw [h, sub_self, mul_zero] at diff
    exact (sub_eq_zero.mp (abs_nonpos_iff.mp diff)).symm
  exact ⟨off, onBit, bit.imp off onBit⟩

/-- On a common cone, the increment of each color is a linear reading
    of the stage vector. Division and scaling recover the original sum. -/
theorem prefixSum {I : Type*} [Fintype I] (a b v w s p : I → ℝ)
    (digits : ∀ i, a i - b i = w i * v i) (places : ∀ i, 0 < w i)
    (denom : ∀ i, 0 < p i) :
    (∑ i, s i * (a i - b i) / (p i * w i)) = ∑ i, s i * v i / p i := by
  apply sum_congr rfl
  intro i _
  rw [digits i]
  have wi := ne_of_gt (places i)
  have pi := ne_of_gt (denom i)
  field_simp
  ring

/-- The pair block at any full-cell winner enforces the true height
    and the exact price in any optimal solution of rigidity.md (4).
    a can have either sign. Only the total payment is fixed in advance. -/
theorem oneSign {I : Type*} [Fintype I] [Nonempty I]
    (w z r : I → ℝ) (a L u : ℝ) (ha : a ≠ 0) (hL : 0 < L)
    (mass : ∑ i, w i = ∑ i, z i) (hr : ∀ i, 0 ≤ r i)
    (h : ∀ i, r i = L*u+a*(w i - z i)) :
    0 ≤ u ∧ (u = 0 → ∀ i, w i = z i) := by
  have ht : ∑ i, r i = (Fintype.card I : ℝ)*(L*u) := by
    simp_rw [h]
    rw [sum_add_distrib, sum_const, card_univ, nsmul_eq_mul, ← mul_sum,
        sum_sub_distrib, mass, sub_self, mul_zero, add_zero]
  have pos : (0:ℝ) < Fintype.card I := by exact_mod_cast Fintype.card_pos
  have nn : 0 ≤ ∑ i, r i := sum_nonneg (fun i _ => hr i)
  rw [ht] at nn
  refine ⟨nonneg_of_mul_nonneg_right (nonneg_of_mul_nonneg_right nn pos) hL, ?_⟩
  intro eq i
  rw [eq, mul_zero, mul_zero] at ht
  have hz := (sum_eq_zero_iff_of_nonneg (fun i _ => hr i)).mp ht i (mem_univ i)
  rw [h i, eq, mul_zero, zero_add] at hz
  exact sub_eq_zero.mp ((mul_eq_zero.mp hz).resolve_left ha)

#print axioms oneSign
#print axioms scaledBit
#print axioms prefixSum
#print axioms box
#print axioms leastGap
#print axioms recovered
#print axioms bitProduct
#print axioms activate
#print axioms leading
#print axioms safe
#print axioms patch
end SupportedResidual
