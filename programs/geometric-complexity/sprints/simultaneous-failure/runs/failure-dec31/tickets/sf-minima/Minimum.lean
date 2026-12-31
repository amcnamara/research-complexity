import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Nat.Log
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Minima of additive rows and the local support-count test. -/
namespace Minima
open Finset

/-- The minimizing word and translation may depend on the row. The pieces
are nonnegative on all words and translations. The exact offsets then
follow without interchanging a minimum and a positive linear map. -/
theorem remove {X J G : Type*} [Fintype G]
    (a : G → ℝ) (f : G → X → ℝ) (g : G → J → ℝ)
    (H : X → ℝ) (S : J → ℝ) (x₀ : X) (j₀ : J)
    (ha : ∀ i, 0 ≤ a i) (hf : ∀ i x, 0 ≤ f i x) (hg : ∀ i j, 0 ≤ g i j)
    (hx : H x₀ = 0) (hj : S j₀ = 0)
    (split : ∀ x j, (∑ i, a i * (f i x + g i j)) = H x + S j) :
    (∀ x, (∑ i, a i * f i x) = H x) ∧ (∀ j, (∑ i, a i * g i j) = S j) := by
  simp_rw [mul_add, sum_add_distrib] at split
  have zero := split x₀ j₀
  rw [hx, hj, add_zero] at zero
  have h₁ := sum_nonneg (s := univ) fun i _ => mul_nonneg (ha i) (hf i x₀)
  have h₂ := sum_nonneg (s := univ) fun i _ => mul_nonneg (ha i) (hg i j₀)
  have hx' : (∑ i, a i * f i x₀) = 0 := by linarith only [h₁, h₂, zero]
  have hj' : (∑ i, a i * g i j₀) = 0 := by linarith only [h₁, h₂, zero]
  exact ⟨fun x => by simpa only [hj', hj, add_zero] using split x j₀,
         fun j => by simpa only [hx', hx, zero_add] using split x₀ j⟩

def charge (total part : ℕ) := Nat.log 2 total + 1 - Nat.log 2 part
def budget (dim flags : ℕ) := 2 * (dim + Nat.log 2 flags)

theorem charge_bound {d f p h g : ℕ} (dim : f < d) (inc : h ≤ g) (sub : g ≤ p) :
    0 < charge p g ∧ 2 * charge p g + 2 * (d - f - 1) ≤ budget d p - budget f h := by
  have := Nat.log_mono_right (b := 2) inc
  have right := Nat.log_mono_right (b := 2) sub
  unfold charge budget
  omega

theorem weight {p g : ℕ} (hg : 0 < g) (sub : g ≤ p) : p ≤ 2 ^ charge p g * g := by
  have hlog := Nat.log_mono_right (b := 2) sub
  calc
    p ≤ 2 ^ (Nat.log 2 p + 1) := (Nat.lt_pow_succ_log_self (by decide : 1 < 2) p).le
    _ = 2 ^ charge p g * 2 ^ Nat.log 2 g := by
      rw [← pow_add, show charge p g + Nat.log 2 g = Nat.log 2 p + 1 from
        Nat.sub_add_cancel (by omega)]
    _ ≤ _ := Nat.mul_le_mul_left _ (Nat.pow_log_le_self 2 hg.ne')

theorem capacity {c s : ℕ} (h : 2 * c ≤ s) : 2 ^ c ≤ s.choose c := by
  refine le_trans ?_ (Nat.choose_le_choose c h)
  clear h
  induction c with
  | zero => decide
  | succ c ih =>
    rw [pow_succ, Nat.mul_two, show 2 * (c + 1) = 2 * c + 1 + 1 by omega,
      Nat.choose_succ_succ]
    exact Nat.add_le_add (ih.trans (Nat.choose_le_succ _ _))
      (ih.trans (by rw [Nat.choose_succ_succ]; omega))

/-- One fixed charge per facet works on every subfamily at any allowed
local budget. No disjointness assumption across subfamilies is needed. -/
theorem local_test {G : Type*} (A : Finset G) (flags : G → ℕ) (p s : ℕ)
    (hp : 0 < p) (hpos : ∀ i ∈ A, 0 < flags i)
    (htotal : ∑ i ∈ A, flags i ≤ p)
    (hs : ∀ i ∈ A, 2 * charge p (flags i) ≤ s) :
    (∑ i ∈ A, 1 / (s.choose (charge p (flags i)) : ℝ)) ≤ 1 := by
  have hp' : 0 < (p : ℝ) := by positivity
  calc
    _ ≤ ∑ i ∈ A, (flags i : ℝ) / p := by
      refine sum_le_sum fun i hi => ?_
      have sub := (single_le_sum (f := flags) (fun _ _ => Nat.zero_le _) hi).trans htotal
      have size := capacity (hs i hi)
      have pos : 0 < s.choose (charge p (flags i)) := lt_of_lt_of_le (by positivity) size
      rw [div_le_div_iff₀ (by exact_mod_cast pos) hp', one_mul, mul_comm (flags i : ℝ)]
      exact_mod_cast (weight (hpos i hi) sub).trans (Nat.mul_le_mul_right _ size)
    _ ≤ 1 := by
      simp_rw [div_eq_mul_inv]
      rw [← sum_mul, ← div_eq_mul_inv, div_le_one hp']
      exact_mod_cast htotal

#print axioms Minima.remove
#print axioms Minima.charge_bound
#print axioms Minima.weight
#print axioms Minima.capacity
#print axioms Minima.local_test
end Minima
