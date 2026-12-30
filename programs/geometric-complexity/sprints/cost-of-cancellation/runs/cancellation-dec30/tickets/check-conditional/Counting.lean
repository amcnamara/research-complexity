import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Finset.Union

namespace ConditionalCount
open Finset

abbrev Tag (c : ℕ) := Finset (Fin c) × Finset (Fin c)
abbrev Board (N t L : ℕ) := Fin N → Fin t → Fin (2^L)

variable {N t L k h c : ℕ}

private theorem box (T : Finset (Board N t L)) (E : Finset (Fin N))
    (kt : k ≤ t) (he : E.card = h)
    (cap : ∀ i ∈ E, (T.image fun A => A i).card ≤ (2^L)^k) :
    T.card * 2^(h*(t-k)*L) ≤ Fintype.card (Board N t L) := by
  classical
  let R (i : Fin N) := T.image fun A => A i
  let restrict (A : ↥T) (i : Fin N) : ↥(R i) :=
    ⟨A.val i, mem_image.mpr ⟨A.val, A.property, rfl⟩⟩
  have inj : Function.Injective restrict := by
    intro A B eq
    exact Subtype.ext (funext fun i => congrArg Subtype.val (congrFun eq i))
  have size : T.card ≤ ∏ i, (R i).card := by
    simpa only [Fintype.card_coe, Fintype.card_pi] using Fintype.card_le_of_injective restrict inj
  let factor (i : Fin N) := if i ∈ E then ((2:ℕ)^L)^(t-k) else 1
  have gain : ∏ i, factor i = 2^(h*(t-k)*L) := by
    unfold factor
    rw [← prod_filter, filter_mem_eq_inter, univ_inter, prod_const, he,
      ← pow_mul, ← pow_mul, mul_comm L, mul_comm (t-k)]
  calc
    _ ≤ (∏ i, (R i).card) * ∏ i, factor i := by
      rw [gain]
      exact Nat.mul_le_mul_right _ size
    _ = ∏ i, (R i).card * factor i := prod_mul_distrib.symm
    _ ≤ ∏ _i : Fin N, ((2:ℕ)^L)^t := by
      apply prod_le_prod (fun _ _ => Nat.zero_le _)
      intro i _
      dsimp only [factor]
      split
      · next hi =>
        apply (Nat.mul_le_mul_right _ (cap i hi)).trans
        rw [← pow_add, Nat.add_sub_of_le kt]
      · rw [mul_one]
        simpa [Fintype.card_fun] using (R i).card_le_univ
    _ = _ := by simp [Board, Fintype.card_fun]

/-- A possibly different witness subset for every successful array.
Its restriction bounds the projections of the entire matching class.
No subset or face label is included in Tag. -/
def Witness (S : Finset (Board N t L)) (tag : Board N t L → Tag c) (h k : ℕ) : Prop :=
  ∀ A ∈ S, ∃ E : Finset (Fin N), E.card = h ∧
    ∀ i ∈ E, ((S.filter fun B => tag B = tag A).image fun B => B i).card ≤ (2^L)^k

theorem count (S : Finset (Board N t L)) (tag : Board N t L → Tag c)
    (kt : k ≤ t) (witness : Witness S tag h k) :
    S.card * 2^(h*(t-k)*L) ≤ 2^(2*c) * Fintype.card (Board N t L) := by
  classical
  let fib (l : Tag c) := S.filter fun A => tag A = l
  have each (l) : (fib l).card * 2^(h*(t-k)*L) ≤ Fintype.card (Board N t L) := by
    rcases eq_empty_or_nonempty (fib l) with empty | ⟨A, ha⟩
    · simp [empty]
    obtain ⟨a, eq⟩ := mem_filter.mp ha
    obtain ⟨E, he, cap⟩ := witness A a
    rw [eq] at cap
    exact box (fib l) E kt he cap
  have cover : S ⊆ univ.biUnion fib := by
    intro A ha
    exact mem_biUnion.mpr ⟨tag A, mem_univ _, mem_filter.mpr ⟨ha, rfl⟩⟩
  calc
    _ ≤ (∑ l, (fib l).card) * 2^(h*(t-k)*L) :=
      Nat.mul_le_mul_right _ ((card_le_card cover).trans card_biUnion_le)
    _ ≤ ∑ _l : Tag c, Fintype.card (Board N t L) := by
      rw [sum_mul]
      exact sum_le_sum fun l _ => each l
    _ = _ := by simp [Tag, two_mul, pow_add]

theorem missed (tag : Board N t L → Tag c) (kt : k ≤ t)
    (lt : 2*c < N*(t-k)*L) : ¬Witness univ tag N k := by
  intro h
  have le := count univ tag kt h
  rw [card_univ, mul_comm] at le
  have pos : 0 < Fintype.card (Board N t L) := by
    simp only [Board, Fintype.card_fun, Fintype.card_fin]
    exact Nat.pow_pos (Nat.pow_pos (Nat.pow_pos (by decide)))
  exact not_le_of_gt (Nat.mul_lt_mul_of_pos_right (Nat.pow_lt_pow_right (by decide) lt) pos) le

#print axioms count
#print axioms missed
end ConditionalCount
