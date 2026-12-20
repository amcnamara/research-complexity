import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PrimitiveFeedback
open Finset

/-- A factorial moment uses distinct edges. Each new edge can lose at
most two points per earlier edge. This division-free version avoids
subtraction at the empty family. -/
theorem union_size {I P : Type*} [DecidableEq I] [DecidableEq P] (E : I → Finset P)
    (k : ℕ) (regular : ∀ i, (E i).card = k)
    (meet : ∀ i j, i ≠ j → (E i ∩ E j).card ≤ 2) (s : Finset I) :
    k * s.card + s.card ≤ (s.biUnion E).card + s.card^2 := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have inter : (E a ∩ s.biUnion E).card ≤ s.card * 2 := by
      have eq : E a ∩ s.biUnion E = s.biUnion (fun j => E a ∩ E j) := by
        ext x
        simp only [mem_inter, mem_biUnion]
        constructor
        · rintro ⟨h, j, hj, hm⟩
          exact ⟨j, hj, h, hm⟩
        · rintro ⟨j, hj, h, hm⟩
          exact ⟨h, j, hj, hm⟩
      rw [eq]
      refine le_trans card_biUnion_le ?_
      calc
        _ ≤ ∑ _j ∈ s, (2 : ℕ) := by
          apply sum_le_sum
          intro j hj
          apply meet
          intro he
          exact ha (he.symm ▸ hj)
        _ = s.card * 2 := by simp
    rw [card_insert_of_not_mem ha, biUnion_insert]
    have h := card_union_add_card_inter (E a) (s.biUnion E)
    rw [regular] at h
    nlinarith

/-- Logarithmic cost of the subspace union. -/
theorem parity_vectors (n d a : ℝ) (hn : 0 ≤ n)
    (hd : d ≤ n/4) (ha : a ≤ n/4) :
    n*d + n*a + n*(d-n) ≤ -(n^2/4) := by
  nlinarith [mul_le_mul_of_nonneg_left hd hn, mul_le_mul_of_nonneg_left ha hn]

/-- After dividing by the falling factorial, the overlap penalty is quadratic. -/
theorem moment (k t : ℝ) (ht : 0 ≤ t) (hu : t ≤ k/4) (hk : 12 ≤ k) :
    t*(3-3*k/4)+t*(t-1) ≤ -t*k/4 := by
  nlinarith [mul_le_mul_of_nonneg_left hu ht, mul_le_mul_of_nonneg_left hk ht]

#print axioms union_size
#print axioms parity_vectors
#print axioms moment
end PrimitiveFeedback
