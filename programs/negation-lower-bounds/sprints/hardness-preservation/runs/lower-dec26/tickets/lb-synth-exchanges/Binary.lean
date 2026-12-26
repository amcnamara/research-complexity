import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset


/- X indexes the choice of one live position per block, D indexes
orientations, representatives and the set of deficient blocks.
The output word retains only the positions on those blocks. -/
namespace BinaryNames
open Finset

theorem rich {X D W : Type} [DecidableEq W] (xs : Finset X) (ds : Finset D)
    (ok : D → X → Prop) [∀ d, DecidablePred (ok d)] [∀ x, DecidablePred (fun d => ok d x)]
    (word : D → X → W) (L B N : ℕ)
    (dsne : ds.Nonempty) (bp : 0 < B) (lp : 0 < L)
    (success : ∀ x ∈ xs, ds.card ≤ (ds.filter (fun d => ok d x)).card * L)
    (cap : ∀ d ∈ ds, ∀ w, ((xs.filter (ok d)).filter (fun x => word d x = w)).card ≤ B)
    (size : N * B * L ≤ xs.card) :
    ∃ d ∈ ds, N ≤ ((xs.filter (ok d)).image (word d)).card := by
  by_contra! h
  have upper (d : D) (hd : d ∈ ds) : (xs.filter (ok d)).card * L < xs.card := by
    have u : (xs.filter (ok d)).card ≤ ((xs.filter (ok d)).image (word d)).card * B := by
      calc
        _ = _ := card_eq_sum_card_image (word d) (xs.filter (ok d))
        _ ≤ ∑ _w ∈ (xs.filter (ok d)).image (word d), B :=
          sum_le_sum (fun w _ => cap d hd w)
        _ = _ := by simp
    exact lt_of_le_of_lt (Nat.mul_le_mul_right L u)
      (lt_of_lt_of_le (Nat.mul_lt_mul_of_pos_right
        (Nat.mul_lt_mul_of_pos_right (h d hd) bp) lp) size)
  have swap : (∑ x ∈ xs, (ds.filter (fun d => ok d x)).card) =
      ∑ d ∈ ds, (xs.filter (ok d)).card := by
    simp only [card_eq_sum_ones, sum_filter]
    rw [sum_comm]
  have lo := sum_le_sum (s := xs) (f := fun _ => ds.card)
    (g := fun x => (ds.filter (fun d => ok d x)).card * L) success
  have hi := sum_lt_sum_of_nonempty dsne upper
  rw [← sum_mul, swap, sum_mul] at lo
  simp only [sum_const, Nat.nsmul_eq_mul] at lo hi
  rw [Nat.mul_comm xs.card ds.card] at lo
  exact (not_lt_of_ge lo) hi

theorem exponents (r s : ℕ) (sr : s ≤ r) :
    8^s * (2^23)^(r-s) * (2^20)^s = ((2^23)^r : ℕ) := by
  rw [mul_right_comm, ← mul_pow]
  have h : 8 * 2^20 = (2^23 : ℕ) := by decide
  rw [h, ← pow_add, Nat.add_sub_of_le sr]

theorem fraction {m r s d : ℕ} (round : m ≤ 2 * 2^23 * r)
    (mark : r ≤ 65536 * s) (pairs : 3*s ≤ s + 46*d) :
    m ≤ 2^45 * d := by omega

#print axioms rich
#print axioms exponents
#print axioms fraction
end BinaryNames
