import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BasisJoint
open Finset

/-- A guard column reuses the old zero-word column. -/
theorem guard (g d γ τ d₀ dg gap : ℝ) (h : d = gap + dg + τ*d₀)
    (large : 1 ≤ γ*τ) :
    0 ≤ γ*τ-1 ∧ (g+d₀) + (γ*τ-1)*d₀ + γ*(gap+dg) = g + γ*d := by
  refine ⟨sub_nonneg.mpr large, ?_⟩
  rw [h]
  ring

theorem split (A r g : ℝ) (bound : |g| ≤ A) :
    0 ≤ A+g ∧ 0 ≤ A-g ∧
    max r 0*(A+g) + max (-r) 0*(A-g) = r*g + A*|r| := by
  obtain ⟨lo,hi⟩ := abs_le.mp bound
  refine ⟨by linarith, by linarith, ?_⟩
  rcases le_total r 0 with h|h
  · rw [max_eq_right h, max_eq_left (neg_nonneg.mpr h), abs_of_nonpos h]
    ring
  · rw [max_eq_left h, max_eq_right (neg_nonpos.mpr h), abs_of_nonneg h]
    ring

/-- Account for all residual pair slots and the one branch gap. -/
theorem background {E : Type*} [Fintype E] (R g : E → ℝ)
    (A t h k μ H γ gap : ℝ) (bound : ∀ e, |g e| ≤ A) :
    t*(μ-k) + h*(H-k) +
       (∑ e, (max (R e) 0*(A+g e) + max (-(R e)) 0*(A-g e))) +
       (k*(t+h) - A*(∑ e, |R e|) + γ*gap) =
    t*μ + h*H + (∑ e, R e*g e) + γ*gap := by
  have eq : ∀ e, max (R e) 0*(A+g e) + max (-(R e)) 0*(A-g e) =
      R e*g e + A*|R e| := fun e => (split A _ _ (bound e)).2.2
  simp_rw [eq]
  rw [sum_add_distrib, ← mul_sum]
  ring

/-- The sign monomial can change only with at least one mismatch. -/
theorem charge (b M s y a : ℝ) (hb : |b| ≤ M)
    (hs : |s| ≤ 1) (hy : |y| ≤ 1) (ha : 0 ≤ a)
    (hd : s = y ∨ 1 ≤ a) : 0 ≤ b*(s-y)+2*M*a := by
  have hm : 0 ≤ M := (abs_nonneg b).trans hb
  rcases hd with h|h
  · rw [h, sub_self, mul_zero, zero_add]
    exact mul_nonneg (by linarith) ha
  · have lo : |b*(s-y)| ≤ M*2 := by
      rw [abs_mul]
      exact mul_le_mul hb ((abs_sub _ _).trans (by linarith))
        (abs_nonneg _) hm
    linarith [(abs_le.mp lo).1, mul_le_mul_of_nonneg_left h hm]

/-- Even when a singleton ties, its allocated magnitude is affordable. -/
theorem endpoint (p m u d y a : ℝ) (hu : 0 ≤ u) (hd : u ≤ |d|)
    (hm : 0 ≤ m) (hp : m ≤ p)
    (sign : (a = 0 ∧ y*d = |d|) ∨ (a = 1 ∧ y*d = -|d|)) :
    0 ≤ p*(|d|-y*d) - 2*m*u*a := by
  rcases sign with ⟨rfl,h⟩|⟨rfl,h⟩
  · rw [h]
    simp
  · rw [h]
    linarith [mul_le_mul hp hd hu (hm.trans hp)]

/-- Each singleton belongs to one singleton and l-1 pairs. The total
    mismatch charge so counted cancels the singleton deduction. -/
theorem combine {S : Type*} [Fintype S] (b s y a : S → ℝ)
    (u M l hits g₁ g₂ slack : ℝ)
    (diff : g₁-g₂ = ∑ i, b i*(s i-y i))
    (incidence : ∑ i, a i = l*hits) :
    u*g₂ + (∑ i, u*(b i*(s i-y i) + 2*M*a i)) +
        (slack - 2*(M*l)*u*hits) = u*g₁ + slack := by
  rw [← mul_sum, sum_add_distrib, ← diff, ← mul_sum, incidence]
  ring

#print axioms guard
#print axioms split
#print axioms background
#print axioms charge
#print axioms endpoint
#print axioms combine
end BasisJoint
