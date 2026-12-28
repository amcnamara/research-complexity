import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Tactic.Ring

namespace TileVote
open Finset Polynomial

-- Field-valued version of the Lift2 monic permission in l2-shallow-front/Prefix.lean.
-- Each child can supply an arbitrary field symbol or just zero.
theorem symbol {K : Type*} [Field K] (off : Finset K) (h : ℕ) (z : K) :
    (∃ p : K[X], p.natDegree ≤ h ∧ p.coeff h = z ∧ ∀ x ∈ off, p.eval x = 0) ↔
    z = 0 ∨ off.card ≤ h := by
  constructor
  · rintro ⟨p, hp, hz, hx⟩
    by_cases h0 : z = 0
    · exact Or.inl h0
    right
    have hn : p ≠ 0 := by
      intro e
      simp [e] at hz
      exact h0 hz.symm
    apply le_trans _ hp
    apply card_le_degree_of_subset_roots
    intro x hmem
    exact (mem_roots hn).2 (hx x hmem)
  · rintro (rfl | ho)
    · exact ⟨0, by simp⟩
    let f : K[X] := ∏ x ∈ off, (X - C x)
    have mf : f.Monic := monic_prod_X_sub_C (fun x : K => x) off
    let g : K[X] := f * X ^ (h - off.card)
    have mg : g.Monic := mf.mul (monic_X_pow _)
    have hg : g.natDegree = h := by
      unfold g
      rw [natDegree_mul mf.ne_zero (monic_X_pow _).ne_zero, natDegree_X_pow]
      have hf : f.natDegree = off.card :=
        natDegree_finset_prod_X_sub_C_eq_card off (fun x : K => x)
      omega
    refine ⟨C z * g, (natDegree_C_mul_le z g).trans hg.le, ?_, ?_⟩
    · rw [coeff_C_mul, ← hg, coeff_natDegree, mg.leadingCoeff, mul_one]
    · intro x hx
      have hx' : f.eval x = 0 := by
        apply (mem_roots mf.ne_zero).1
        unfold f
        rw [roots_prod_X_sub_C]
        simpa
      simp [g, hx']

-- m groups, B endpoints of each sign and A eligible leaves per endpoint.
-- The injective recovery of a restriction from its record gives 'encoded'.
theorem counting {bad m r A B u : ℕ} (hr : r ≤ m) (ha : 64*u ≤ A)
    (encoded : bad * 2^(m-r) ≤ (2*B)^m * (4*u)^r * A^(m-r)) :
    bad * 8^r ≤ (A*B)^m := by
  apply le_of_mul_le_mul_right _ (show 0 < (2:ℕ)^(m-r) from pow_pos (by decide) _)
  calc
    bad * 8^r * 2^(m-r) = bad * 2^(m-r) * 8^r := by ring
    _ ≤ (2*B)^m * (4*u)^r * A^(m-r) * 8^r := Nat.mul_le_mul_right _ encoded
    _ = 2^(m-r) * B^m * A^(m-r) * (64*u)^r := by
      rw [mul_pow 2 B, show (2:ℕ)^m = 2^(m-r)*2^r by rw [← pow_add, Nat.sub_add_cancel hr],
        show 64*u = 2*(4*u)*8 by ring, mul_pow (2*(4*u)) 8, mul_pow 2 (4*u)]
      ring
    _ ≤ 2^(m-r) * B^m * A^(m-r) * A^r :=
      Nat.mul_le_mul_left _ (Nat.pow_le_pow_left ha _)
    _ = (A*B)^m * 2^(m-r) := by
      rw [Nat.mul_assoc _ (A^(m-r)), ← pow_add, Nat.sub_add_cancel hr, mul_pow A B]
      ring

#print axioms symbol
#print axioms counting

end TileVote
