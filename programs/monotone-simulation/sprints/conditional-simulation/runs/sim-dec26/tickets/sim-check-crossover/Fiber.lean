import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/- Fix the refined restriction and all the usual suffix path data.
   Within that fiber the chosen prefix t determines the source.
   The representative z is computed entirely from the image. -/
namespace PrefixFiber
open Finset

variable {α : Type} (s : Finset α) (t D : α → ℕ) (z : ℕ)

theorem count (B : ℕ) (inj : Set.InjOn t ↑s)
    (near : ∀ x ∈ s, t x ≤ z + B ∧ z ≤ t x + B) :
    s.card ≤ 2 * B + 1 := by
  let f := fun x => t x + B - z
  have key : Set.InjOn f ↑s := by
    intro x hx y hy eq
    apply inj hx hy
    have a := near x hx
    have b := near y hy
    dsimp [f] at eq
    omega
  rw [← card_image_of_injOn key]
  refine le_trans (card_le_card ?_) (card_range (2 * B + 1)).le
  intro i hi
  obtain ⟨x, hx, rfl⟩ := mem_image.mp hi
  have a := near x hx
  rw [mem_range]
  dsimp [f]
  omega

noncomputable def weight (d : ℕ) : ℝ := 1 / (((d : ℝ) + 1) * (d + 2))

theorem decreasing : Antitone weight := by
  intro a b hab
  have ab : (a : ℝ) ≤ b := by exact_mod_cast hab
  unfold weight
  apply one_div_le_one_div_of_le (by positivity)
  exact mul_le_mul (by linarith) (by linarith) (by positivity) (by positivity)

theorem series (m : ℕ) :
    ∑ i ∈ range m, weight i = 1 - 1 / ((m : ℝ) + 1) := by
  induction m with
  | zero => simp
  | succ m ih =>
    rw [sum_range_succ, ih, Nat.cast_succ]
    unfold weight
    have eq : (m : ℝ) + 1 + 1 = m + 2 := by ring
    rw [eq]
    field_simp
    ring

-- Sum the two signs separately. Counting distance zero twice is harmless.
theorem weighted (M : ℕ) (inj : Set.InjOn t ↑s)
    (near : ∀ x ∈ s, t x ≤ z + D x ∧ z ≤ t x + D x ∧ D x ≤ M) :
    ∑ x ∈ s, weight (D x) ≤ 2 := by
  let code := fun x => (decide (t x < z), (t x - z) + (z - t x))
  have key : Set.InjOn code ↑s := by
    intro x hx y hy eq
    apply inj hx hy
    simp only [code, Prod.mk.injEq, decide_eq_decide] at eq
    omega
  have dist (x) (hx : x ∈ s) : (code x).2 ≤ D x := by
    have a := near x hx
    dsimp [code]
    omega
  have cover : s.image code ⊆ univ ×ˢ range (M + 1) := by
    intro i hi
    obtain ⟨x, hx, rfl⟩ := mem_image.mp hi
    exact mem_product.mpr ⟨mem_univ _, mem_range.mpr
      (Nat.lt_succ_of_le ((dist _ hx).trans (near _ hx).2.2))⟩
  calc
    _ ≤ ∑ x ∈ s, weight (code x).2 :=
      sum_le_sum fun x hx => decreasing (dist x hx)
    _ = ∑ c ∈ s.image code, weight c.2 := by rw [sum_image key]
    _ ≤ ∑ c ∈ (univ : Finset Bool) ×ˢ range (M + 1), weight c.2 := by
      apply sum_le_sum_of_subset_of_nonneg cover
      intro c _ _
      unfold weight
      positivity
    _ ≤ 2 := by
      rw [sum_product]
      simp only [series, sum_const, card_univ, Fintype.card_bool, nsmul_eq_mul, Nat.cast_ofNat]
      linarith [show (0:ℝ) ≤ 1 / (((M + 1 : ℕ) : ℝ) + 1) by positivity]



-- A pointwise conversion from weighted exponential mass to mean depth.
-- K = D + 1. This avoids introducing a threshold for D in the mean.
theorem linearPow (n : ℕ) : n + 1 ≤ 2 ^ n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ]
    omega

theorem depth (h r K : ℕ) (pos : 0 < K) :
    (h : ℝ) ≤ r + (K : ℝ) + (8:ℝ)^h / ((4:ℝ)^r * K * (K+1)) := by
  by_cases small : h ≤ r + K
  · have le : (h : ℝ) ≤ r + (K : ℝ) := by exact_mod_cast small
    exact le.trans (le_add_of_nonneg_right (by positivity))
  let s := h - (r + K)
  have expand : h = r + K + s := by dsimp [s]; omega
  have base : K * (K+1) ≤ 4^K := by
    have a := linearPow K
    calc
      _ ≤ 2 ^ K * 2 ^ K := Nat.mul_le_mul (by omega) a
      _ = 4 ^ K := by rw [← mul_pow, show (2:ℕ) * 2 = 4 from rfl]
  have bound : s * (4^r * K * (K+1)) ≤ 8 ^ h := by
    calc
      _ ≤ 2 ^ s * (4 ^ r * 4 ^ K) := by
        rw [mul_assoc (4 ^ r)]
        exact Nat.mul_le_mul (Nat.le_of_succ_le (linearPow s)) (Nat.mul_le_mul_left _ base)
      _ ≤ 8 ^ s * (8 ^ r * 8 ^ K) := by
        exact Nat.mul_le_mul (Nat.pow_le_pow_left (by decide) _)
          (Nat.mul_le_mul (Nat.pow_le_pow_left (by decide) _) (Nat.pow_le_pow_left (by decide) _))
      _ = 8 ^ h := by rw [← pow_add, ← pow_add, Nat.add_comm s, ← expand]
  have div : (s : ℝ) ≤ (8:ℝ)^h / ((4:ℝ)^r * K * (K+1)) := by
    apply (le_div_iff₀ (by positivity)).mpr
    exact_mod_cast bound
  have eq : (h : ℝ) = r + (K : ℝ) + s := by exact_mod_cast expand
  exact eq.le.trans (add_le_add_left div _)

#print axioms count
#print axioms series
#print axioms weighted
#print axioms linearPow
#print axioms depth
end PrefixFiber
