import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card

/-! Reverse image lower bound. The projection premise follows by
intersecting at most t-1 short paths on the isolated cube. -/
namespace Reverse
open Finset

variable {I X : Type}

def agree (q : List (I × Bool)) (y : I → Bool) : Prop :=
  ∀ p ∈ q, y p.1 = p.2

open Classical in
def Balanced (t : ℕ) (A : Finset (I → Bool)) : Prop :=
  ∀ q : List (I × Bool), q.length < t → (A.filter (agree q)).card % 2 = 0

/-- A nonempty set whose projections below order t have even fibers
contains at least 2^t points. The splitting coordinates can vary. -/
theorem min_card {t : ℕ} {A : Finset (I → Bool)}
    (live : A.Nonempty) (bal : Balanced t A) : 2^t ≤ A.card := by
  classical
  induction t generalizing A with
  | zero =>
    simpa using one_le_card.mpr live
  | succ t ih =>
    have even := bal [] (by simp)
    have all : A.filter (agree []) = A := by ext; simp [agree]
    rw [all] at even
    have one := one_le_card.mpr live
    obtain ⟨u, hu, v, hv, ne⟩ := one_lt_card.mp (show 1 < A.card by omega)
    obtain ⟨i, diff⟩ := Function.ne_iff.mp ne
    have part (a : Bool) (ok : ∃ y ∈ A, y i = a) :
        2^t ≤ (A.filter fun y => y i = a).card := by
      obtain ⟨y, hy, eq⟩ := ok
      refine ih ⟨y, mem_filter.mpr ⟨hy, eq⟩⟩ ?_
      intro q small
      have h := bal ((i,a) :: q) (by simpa)
      have sets : (A.filter (fun z => z i = a)).filter (agree q) =
          A.filter (agree ((i,a) :: q)) := by
        ext
        simp [agree, and_assoc]
      rwa [sets]
    have left := part (u i) ⟨u, hu, rfl⟩
    have right := part (v i) ⟨v, hv, rfl⟩
    have dis : Disjoint (A.filter fun y => y i = u i) (A.filter fun y => y i = v i) := by
      apply disjoint_left.mpr
      intro z hz hz'
      exact diff ((mem_filter.mp hz).2.symm.trans (mem_filter.mp hz').2)
    have union := card_le_card (union_subset (filter_subset (fun y => y i = u i) A)
      (filter_subset (fun y => y i = v i) A))
    rw [card_union_of_disjoint dis] at union
    rw [Nat.pow_succ]
    omega

open Classical in
/-- The output signatures with odd multiplicity inherit every
parity constraint on the original table of projection counts. -/
theorem odd_image [Fintype I] [DecidableEq I] (S : Finset X) (F : X → I → Bool) (t : ℕ)
    (proj : ∀ q : List (I × Bool), q.length < t →
      (S.filter fun x => decide (agree q (F x)) = true).card % 2 = 0)
    (y : I → Bool) (mem : y ∈ S.image F)
    (special : (S.filter fun x => F x = y).card % 2 = 1) :
    2^t ≤ ((S.image F).filter fun z =>
      (S.filter fun x => F x = z).card % 2 = 1).card := by
  classical
  let size := fun z => (S.filter fun x => F x = z).card
  let A := (S.image F).filter fun z => size z % 2 = 1
  have non : A.Nonempty := ⟨y, mem_filter.mpr ⟨mem, special⟩⟩
  refine min_card non ?_
  intro q hq
  let U := (S.image F).filter (agree q)
  have sumEq : ∑ z ∈ U, size z = (S.filter fun x => decide (agree q (F x)) = true).card := by
    unfold size
    rw [sum_card_fiberwise_eq_card_filter]
    congr 1
    ext x
    simp only [mem_filter, U, decide_eq_true_eq]
    exact ⟨fun h => ⟨h.1, h.2.2⟩, fun h => ⟨h.1, mem_image_of_mem _ h.1, h.2⟩⟩
  have val (z : I → Bool) : size z % 2 = if size z % 2 = 1 then 1 else 0 := by
    split <;> omega
  have ident : A.filter (agree q) = U.filter (fun z => size z % 2 = 1) := by
    ext
    simp [A, U, and_left_comm, and_comm, and_assoc]
  have orig := proj q hq
  rw [← sumEq, sum_nat_mod] at orig
  have replaceMod : (∑ z ∈ U, size z % 2) =
      ∑ z ∈ U, if size z % 2 = 1 then 1 else 0 :=
    sum_congr rfl (fun z _ => val z)
  rw [replaceMod] at orig
  rw [← sum_filter, sum_const, Nat.nsmul_eq_mul, Nat.mul_one] at orig
  rwa [ident]

end Reverse
#print axioms Reverse.min_card
#print axioms Reverse.odd_image
