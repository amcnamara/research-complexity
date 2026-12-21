import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Range
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

open Finset
namespace Multicast

-- Groups and digit indices are zero based. Every occupied pair is
-- comparable in the product order, so its sum is a distinct address.
theorem packing (s : Finset (ℕ × ℕ)) (G L : ℕ)
    (bounds : ∀ x ∈ s, x.1 < G ∧ x.2 < L)
    (chain : ∀ x ∈ s, ∀ y ∈ s, (x.1 ≤ y.1 ∧ x.2 ≤ y.2) ∨
      (y.1 ≤ x.1 ∧ y.2 ≤ x.2)) :
    s.card ≤ G + L - 1 := by
  rw [← card_range (G+L-1)]
  apply card_le_card_of_injOn (fun x => x.1 + x.2)
  · intro x hx
    have h := bounds x hx
    rw [mem_range]
    omega
  · intro x hx y hy h
    have hxy := chain x hx y hy
    change x.1 + x.2 = y.1 + y.2 at h
    exact Prod.ext (by omega) (by omega)

-- Successive signed bisections preserve the error interval.
theorem bisect (e w : ℝ) (h : |e| ≤ 2*w) :
    |e - (if e < 0 then -w else w)| ≤ w := by
  rw [abs_le] at h ⊢
  split <;> constructor <;> linarith

-- Scaled variance per layer after removing the common factor.
theorem layer (w m n : ℝ) (hm : 0 < m) (hw : 0 ≤ w)
    (scale : n*w ≤ 20*m) :
    n*w^2/m ≤ 20*w := by
  apply (div_le_iff₀ hm).2
  nlinarith [mul_le_mul_of_nonneg_right scale hw]

#print axioms packing
#print axioms bisect
#print axioms layer
end Multicast
