import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Algebra.Module.Pi
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! Local formal steps in the adverse test for individual products.
The parent geometry, price identities and charge decomposition are by hand. -/
namespace ErasureCharge
open Finset

theorem opposite_swap {a b d e : ℝ} (hd : 0 ≤ d) (he : 0 ≤ e)
    (gap : a + 1 ≤ b ∨ b + 1 ≤ a)
    (s : a - b ≤ d) (t : b - a ≤ e) : 1 ≤ d + e := by
  rcases gap with h | h <;> linarith

theorem across_mixtures {I : Type} (s : Finset I) (w d e : I → ℝ)
    (nn : ∀ i ∈ s, 0 ≤ w i) (mass : ∑ i ∈ s, w i = 1)
    (gap : ∀ i ∈ s, 1 ≤ d i + e i) :
    1 ≤ (∑ i ∈ s, w i * d i) + ∑ i ∈ s, w i * e i := by
  rw [← sum_add_distrib, ← mass]
  exact sum_le_sum fun i hi => by
    rw [← mul_add]
    exact le_mul_of_one_le_right (nn i hi) (gap i hi)

theorem two_swap_classes {I : Type} (s : Finset I) (p : I → Prop)
    [DecidablePred p] (w : I → ℝ) (d : ℝ)
    (up : (∑ i ∈ s.filter p, w i) ≤ d)
    (down : (∑ i ∈ s.filter (fun i => ¬ p i), w i) ≤ d) :
    (∑ i ∈ s, w i) ≤ 2*d := by
  rw [← sum_filter_add_sum_filter_not s p w]
  linarith

/-- A product of the row class indicator with the column weight given by
a maximum. For each possible maximizing witness i we know one of the two
alternative crossed inequalities. No simultaneous winner is assumed. -/
theorem dominated_max {I : Type} (s : Finset I) (hs : s.Nonempty)
    (g : I → ℝ) (d h : ℝ) (hd : 0 ≤ d) (hh : 0 ≤ h)
    (hg : ∀ i ∈ s, 0 ≤ g i)
    (cross : ∀ i ∈ s, 1 ≤ h ∨ 1 ≤ g i + d) :
    s.sup' hs (fun i => max 0 (1 - g i)) ≤ d + h := by
  apply Finset.sup'_le
  intro i hi
  apply max_le (add_nonneg hd hh)
  rcases cross i hi with hj | hj <;> linarith [hg i hi]

theorem target_deficit {I : Type} (s : Finset I) (hs : s.Nonempty)
    (g : I → ℝ) (i : I) (hi : i ∈ s) :
    1 ≤ s.sup' hs (fun j => max 0 (1 - g j)) + g i := by
  have h := Finset.le_sup' (fun j => max 0 (1 - g j)) hi
  have h' := le_max_right (0 : ℝ) (1 - g i)
  linarith

abbrev Table (I J : Type) := I → J → ℝ
def product {I J : Type} (u : I → ℝ) (v : J → ℝ) : Table I J :=
  fun i j => u i * v j

/-- The charge inequality with an arbitrary nonnegative remainder.
The monotonicity hypothesis is precisely where signed tests drop out. -/
theorem charge {I J K : Type} (s : Finset K) (M H G : Table I J)
    (W : Table I J →ₗ[ℝ] ℝ) (mono : Monotone W)
    (test : ∀ u v, 0 ≤ u → 0 ≤ v → product u v ≤ M → W (product u v) ≤ 1)
    (u : K → I → ℝ) (v : K → J → ℝ)
    (hu : ∀ k ∈ s, 0 ≤ u k) (hv : ∀ k ∈ s, 0 ≤ v k)
    (dom : ∀ k ∈ s, product (u k) (v k) ≤ M)
    (target : H ≤ (∑ k ∈ s, product (u k) (v k)) + G) :
    W H ≤ (s.card : ℝ) + W G := by
  apply (mono target).trans
  rw [map_add, map_sum]
  apply add_le_add_right
  calc
    _ ≤ ∑ _k ∈ s, (1 : ℝ) :=
      sum_le_sum fun k hk => test _ _ (hu k hk) (hv k hk) (dom k hk)
    _ = (s.card : ℝ) := by simp

#print axioms opposite_swap
#print axioms across_mixtures
#print axioms two_swap_classes
#print axioms dominated_max
#print axioms target_deficit
#print axioms charge
end ErasureCharge
