import Packing
import Delays

/-! One witness per discarded scale. Its supports use only positions
first touched in the corresponding interval. The cardinal estimate is
independent of how the witness is chosen within each scale. -/
namespace Critical
open Finset

variable {P : Type} [DecidableEq P]

/-- Record a support with the scale at which it is charged. -/
theorem charge (bad : Finset (Finset P)) (first : P → ℕ)
    (b t k S : ℕ) (scales : Finset ℕ) (w : ℕ → Finset (Finset P))
    (tk : t ≤ 3*k)
    (total : bad.card < 4096*t*S)
    (large : ∀ l ∈ scales, 4096*(2^8*S) ≤ (w l).card)
    (spent : ∀ l ∈ scales, w l ⊆ bad)
    (fresh : ∀ l ∈ scales, ∀ D ∈ w l, D.Nonempty ∧
      ∀ a ∈ D, b < first a + 5*2^l ∧ first a + 3*2^l ≤ b) :
    64 * scales.card ≤ k := by
  have one (l e : ℕ) (hl : l ∈ scales) (he : e ∈ scales) (lt : l < e)
      (D : Finset P) (hd : D ∈ w l) (hd' : D ∈ w e) : False := by
    obtain ⟨a,ha⟩ := (fresh l hl D hd).1
    have pow : 2*2^l ≤ 2^e := by
      rw [← pow_succ']
      exact Nat.pow_le_pow_right (by decide) lt
    exact RareTransition.separated b _ _ _ pow ((fresh l hl D hd).2 a ha).1
      ((fresh e he D hd').2 a ha).2
  have dis : (↑scales : Set ℕ).PairwiseDisjoint w := by
    intro l hl e he ne
    refine disjoint_left.mpr fun D h h' => ?_
    rcases lt_or_gt_of_ne ne with lt|gt
    · exact one l e hl he lt D h h'
    exact one e l he hl gt D h' h
  have sub : scales.biUnion w ⊆ bad := by
    intro D h
    obtain ⟨l,hl,hd⟩ := mem_biUnion.mp h
    exact spent l hl hd
  have cost : (∑ _l ∈ scales, 4096*(2^8*S)) ≤ bad.card := (sum_le_sum large).trans (by
    rw [← card_biUnion dis]
    exact card_le_card sub)
  rw [sum_const,nsmul_eq_mul,Nat.cast_id] at cost
  have cnt : scales.card * (4096*2^8) * S < 4096*t*S :=
    (by simpa only [Nat.mul_assoc] using cost.trans_lt total)
  have := Nat.lt_of_mul_lt_mul_right cnt
  omega

#print axioms charge
end Critical
