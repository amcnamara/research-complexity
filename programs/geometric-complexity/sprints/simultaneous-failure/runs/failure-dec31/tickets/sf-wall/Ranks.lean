import Mathlib.Data.Nat.Choose.Vandermonde
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/- Counting chain demands in a fixed rank bin, with the actual sets of
   negative indices retained. No assumption on independence between masks. -/
namespace WallRanks
open Finset Finset.Nat

lemma blocks (n m : ℕ) (hm : 4 * n ≤ m) : 4^n ≤ m.choose n := by
  suffices lo : 4^n ≤ (4*n).choose n from lo.trans (Nat.choose_le_choose _ hm)
  clear hm
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, Nat.mul_succ 4 n, Nat.add_choose_eq]
    have mem : (n, 1) ∈ antidiagonal (n+1) := mem_antidiagonal.mpr rfl
    exact (Nat.mul_le_mul_right 4 ih).trans
      (single_le_sum (f := fun ij : ℕ × ℕ => (4*n).choose ij.1 * Nat.choose 4 ij.2)
        (fun _ _ => Nat.zero_le _) mem)

/-- For given rank j, T is the family of endpoints in the interval
    having that rank loss. M is the available negative mask, q is the
    integer loss of S, and N counts the chains in each interval.
    cap follows from the per-mask mass bound, since q is fixed per mask. -/
theorem rank_budget {Z I : Type} [DecidableEq I] (T : Finset Z) (M : Finset I)
    (j r : ℕ) (mask : Z → Finset I) (q N : Z → ℕ)
    (hmask : ∀ z ∈ T, mask z ⊆ M) (hsize : ∀ z ∈ T, 4 * q z ≤ r)
    (hrank : ∀ z ∈ T, (mask z).card + q z = j)
    (cap : ∀ J : Finset I, ∀ w : ℕ,
        (∑ z ∈ T.filter (fun z => mask z = J ∧ q z = w), N z) ≤ 2^w) :
    (∑ z ∈ T, N z * 2^(q z)) ≤ (M.card + r).choose j := by
  let kind (z : Z) := ((mask z).card, q z)
  have maps : ∀ z ∈ T, kind z ∈ antidiagonal j :=
    fun z hz => mem_antidiagonal.mpr (hrank z hz)
  rw [Nat.add_choose_eq, ← sum_fiberwise_of_maps_to maps]
  refine sum_le_sum ?_
  rintro ⟨s,w⟩ _
  let U := T.filter (fun z => kind z = (s,w))
  have sub (z) (hz : z ∈ U) : mask z ∈ M.powersetCard s := by
    obtain ⟨ht, he⟩ := mem_filter.mp hz
    exact mem_powersetCard.mpr ⟨hmask z ht, congrArg Prod.fst he⟩
  rw [← sum_fiberwise_of_maps_to sub]
  have bound (J : Finset I) :
      (∑ z ∈ U.filter (fun z => mask z = J), N z * 2^(q z)) ≤ r.choose w := by
    let V := U.filter (fun z => mask z = J)
    have eq (z) (hz : z ∈ V) : q z = w :=
      congrArg Prod.snd (mem_filter.mp (mem_filter.mp hz).1).2
    by_cases h : V.Nonempty
    · obtain ⟨z, hz⟩ := h
      have hr := hsize z (mem_filter.mp (mem_filter.mp hz).1).1
      rw [eq z hz] at hr
      have le : (∑ x ∈ V, N x) ≤ 2^w := by
        refine le_trans (sum_le_sum_of_subset ?_) (cap J w)
        intro x hx
        exact mem_filter.mpr ⟨(mem_filter.mp (mem_filter.mp hx).1).1,
          (mem_filter.mp hx).2, eq x hx⟩
      calc
        _ = ∑ x ∈ V, N x * 2^w := sum_congr rfl fun x hx => by rw [eq x hx]
        _ ≤ 2^w * 2^w := by rw [← sum_mul]; exact Nat.mul_le_mul_right _ le
        _ = 4^w := (mul_pow 2 2 w).symm
        _ ≤ _ := blocks w r hr
    · change (∑ z ∈ V, N z * 2^(q z)) ≤ _
      rw [not_nonempty_iff_eq_empty.mp h, sum_empty]
      exact Nat.zero_le _
  have all := sum_le_sum (s := M.powersetCard s) (fun J _ => bound J)
  rw [sum_const, smul_eq_mul, card_powersetCard] at all
  exact all

#print axioms blocks
#print axioms rank_budget
end WallRanks
