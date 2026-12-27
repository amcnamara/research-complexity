import Prices

/-! Endpoint contraction, the inherited direct-list estimate and the final
loss accounting. All comparison weights in this file are multiplied by h. -/
namespace RareTransition
open Finset

variable {I V : Type} [DecidableEq I] [Fintype V] [DecidableEq V]

theorem size (n t k J T : ℕ) (E : Finset ℕ) (rank lag : V → ℕ) (root stop : V)
    (R D : V → Finset I) (G : Finset I) (chosen : ℕ → ℕ → Finset V)
    (kept : ℕ → Finset I) (w : ℕ → I → ℕ)
    (hk : k ≤ n) (tk : t ≤ 3*k) (many : 15*2^n ≤ 16*G.card)
    (len : T+1 ≤ 4*Fintype.card V)
    (inc : ∀ v, (D v).card ≤ 2^(n-k))
    (cost : ∀ j < J, ∀ τ ≤ T, (chosen j τ).card * 2^j ≤
      (role E rank lag 6 j τ).card + 2*(role E rank lag 5 j τ).card)
    (witness : ∀ τ ≤ T, ∀ i ∈ kept τ, ∃ u ∈ ends J rank root stop chosen τ,
      ∃ v ∈ ends J rank root stop chosen τ,
      i ∉ R u ∧ i ∈ R v ∧ R u ⊆ R v ∧ (R v \ R u).card * w τ i ≤ 7*2^n)
    (loss : 64 * (G.card*k*2^n) ≤
      64 * ((∑ τ ∈ range (T+1), ∑ i ∈ kept τ, w τ i) +
        ∑ τ ∈ range (T+1), ∑ i ∈ G, PartialRead.bill n k rank D i τ) +
      (3+18)*(2^n*k*2^n)) :
    2^n*t ≤ 15510*Fintype.card V := by
  have one (τ) (ht : τ ∈ range (T+1)) :
      ∑ i ∈ kept τ, w τ i ≤ (ends J rank root stop chosen τ).card * (7*2^n) := by
    apply Slack.contract (kept τ) _ R
    intro i hi
    obtain ⟨u,hu,v,hv,miss,see,sub,price⟩ :=
      witness τ (Nat.le_of_lt_succ (mem_range.mp ht)) i hi
    refine ⟨u,hu,v,hv,miss,see,R v \ R u,price,fun j _ hj => ⟨fun x => sub x,?_⟩⟩
    exact fun h => by_contradiction fun no => hj (mem_sdiff.mpr ⟨h,no⟩)
  have sum := sum_le_sum one
  rw [← sum_mul] at sum
  have main := sum.trans (Nat.mul_le_mul_right _ (budget J T E rank lag root stop chosen len cost))
  have direct := PartialRead.direct n k T G rank D hk inc
  have factor := Nat.mul_le_mul_right (2^n) (Nat.mul_le_mul_right k many)
  have lower : (2^n*k)*2^n ≤ 5170 * Fintype.card V * 2^n := by
    linarith only [loss,main,direct,factor,
      Nat.zero_le (2^n*k*2^n)]
  have reduced := Nat.le_of_mul_le_mul_right lower (by positivity)
  linarith only [reduced,Nat.mul_le_mul_left (2^n) tk]

#print axioms size
end RareTransition
