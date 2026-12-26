import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A finite common-prefix test. Sorted atoms use indices 0,...,n-1.
   Admissible sets are already intersected with the prefix. -/
namespace Diffuse
open Finset
variable (p : ℕ → ℝ) (c e d : ℝ)

theorem headMass (k : ℕ) (hcap : ∀ i, p i ≤ c) (hc : 0 < c)
    (s : Finset ℕ) (hs : s ⊆ range k) (small : ∑ i ∈ s, p i ≤ e)
    (many : d * k < s.card) :
    ∑ i ∈ range k, p i < e + (1-d) * k * c := by
  have h : ∑ i ∈ range k \ s, p i ≤ ((k : ℝ) - s.card) * c := by
    calc
      _ ≤ ∑ _i ∈ range k \ s, c := sum_le_sum (fun i _ => hcap i)
      _ = _ := by
        rw [sum_const, nsmul_eq_mul, card_sdiff hs, card_range,
          Nat.cast_sub (by simpa using card_le_card hs)]
  have he := sum_sdiff hs (f := p)
  nlinarith [mul_lt_mul_of_pos_right many hc]

theorem tailAtom (j : ℕ)
    (hn : 0 ≤ p j) (order : ∀ i ≤ j, p j ≤ p i)
    (s : Finset ℕ) (hs : s ⊆ range (j+1)) (small : ∑ i ∈ s, p i ≤ e)
    (many : d * ((j+1 : ℕ) : ℝ) < s.card) :
    d * p j ≤ e * (((j+1 : ℕ) : ℝ))⁻¹ := by
  have h : (s.card : ℝ) * p j ≤ e := by
    rw [← nsmul_eq_mul, ← sum_const]
    exact le_trans (sum_le_sum fun i hi => order i
      (Nat.le_of_lt_succ (mem_range.mp (hs hi)))) small
  rw [← div_eq_mul_inv, le_div_iff₀ (by positivity : 0 < ((j+1 : ℕ) : ℝ))]
  calc
    _ = d * ((j+1 : ℕ) : ℝ) * p j := by ring
    _ ≤ _ := le_trans (mul_le_mul_of_nonneg_right many.le hn) h

noncomputable def harmonic (k l : ℕ) : ℝ := ∑ j ∈ range l, (((k+j+1 : ℕ) : ℝ))⁻¹

/-- The selected length is common to all cheap sets, with an arbitrary
cap (in the application c = 1/m) and arbitrary minimum length k. -/
theorem commonPrefix (k l : ℕ)
    (weight : ∑ i ∈ range (k+l), p i = 1)
    (nonneg : ∀ i, 0 ≤ p i) (hcap : ∀ i, p i ≤ c)
    (order : Antitone p) (hc : 0 < c) (hd : 0 < d)
    (margin : e * (d + harmonic k l) ≤ d * (1 - (1-d)*k*c)) :
    ∃ j, k ≤ j ∧ j ≤ k+l ∧ ∀ s : Finset ℕ, s ⊆ range j →
      (∑ i ∈ s, p i) ≤ e → (s.card : ℝ) ≤ d*j := by
  by_contra! bad
  obtain ⟨s, hs, small, many⟩ := bad k le_rfl (Nat.le_add_right k l)
  have hh := headMass p c e d k hcap hc s hs small many
  have ht : d * (∑ j ∈ range l, p (k+j)) ≤ e * harmonic k l := by
    unfold harmonic
    rw [mul_sum, mul_sum]
    apply sum_le_sum
    intro j hj
    have hj' := mem_range.mp hj
    obtain ⟨t, h, sm, ma⟩ := bad (k+j+1) (by omega) (by omega)
    exact tailAtom p e d (k+j) (nonneg _) (fun _ hi => order hi) t h sm ma
  rw [sum_range_add] at weight
  linarith only [margin, ht, mul_lt_mul_of_pos_left hh hd,
    congrArg (fun x : ℝ => d * x) weight]

#print axioms headMass
#print axioms tailAtom
#print axioms commonPrefix
end Diffuse
