import Mathlib.Combinatorics.Hall.Finite
import Mathlib.Algebra.Group.Pi.Basic
import Mathlib.Algebra.Group.Equiv.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Nat.Basic

/- A finite-group replacement for the rank step of the bundle argument.
The hypotheses describe the already contracted auxiliary components. -/
namespace Bundles
open Finset

variable {I R G : Type} [Fintype I] [DecidableEq G] [AddCommGroup G]

/-- If every word of a subgroup has small support, at most twice as many
coordinates occur in the whole subgroup. -/
theorem moving (K : Finset (I → G)) (zero : (0 : I → G) ∈ K)
    (closed : ∀ x ∈ K, ∀ y ∈ K, x + y ∈ K)
    (t : ℕ) (small : ∀ x ∈ K, (univ.filter fun i => x i ≠ 0).card ≤ t) :
    ∃ F : Finset I, Fintype.card I ≤ F.card + 2*t ∧
      ∀ i ∈ F, ∀ x ∈ K, x i = 0 := by
  classical
  let live (i : I) := ∃ y ∈ K, y i ≠ 0
  let U := univ.filter live
  have half (i : I) (hi : i ∈ U) : K.card ≤ 2 * (K.filter fun x => x i ≠ 0).card := by
    obtain ⟨y, hy, pos⟩ := (mem_filter.mp hi).2
    have inj : (K.filter fun x => x i = 0).card ≤ (K.filter fun x => x i ≠ 0).card := by
      apply card_le_card_of_injOn (fun x => x + y)
      · intro x hx
        obtain ⟨hk, eq⟩ := mem_filter.mp hx
        exact mem_filter.mpr ⟨closed x hk y hy, by simpa [eq] using pos⟩
      · exact fun _ _ _ _ eq => add_right_cancel eq
    have all := filter_card_add_filter_neg_card_eq_card (s := K) (fun x => x i = 0)
    change _ + (K.filter fun x => x i ≠ 0).card = _ at all
    omega
  have size : U.card ≤ 2*t := by
    apply Nat.le_of_mul_le_mul_right _ (card_pos.mpr ⟨0, zero⟩)
    calc
      _ = ∑ _i ∈ U, K.card := by simp
      _ ≤ ∑ i ∈ U, 2 * (K.filter fun x => x i ≠ 0).card :=
        sum_le_sum half
      _ = 2 * ∑ x ∈ K, (U.filter fun i => x i ≠ 0).card := by
        simp only [← mul_sum, card_filter]
        rw [sum_comm]
      _ ≤ 2 * ∑ _x ∈ K, t := by
        apply Nat.mul_le_mul_left
        refine sum_le_sum fun x hx => le_trans (card_le_card ?_) (small x hx)
        exact fun i hi => mem_filter.mpr ⟨mem_univ _, (mem_filter.mp hi).2⟩
      _ = _ := by simp [Nat.mul_comm, Nat.mul_left_comm, Nat.mul_assoc]
  refine ⟨univ.filter (fun i => ¬live i), ?_, ?_⟩
  · have all := filter_card_add_filter_neg_card_eq_card (s := univ) live
    rw [card_univ] at all
    unfold U at size
    omega
  · intro i hi x hx
    exact by_contra (fun ne => (mem_filter.mp hi).2 ⟨x, hx, ne⟩)

variable [Fintype G] [Nontrivial G] [DecidableEq R]
variable (A : (I → G) →+ (R → G)) (adj : I → Finset R)
variable (locality : ∀ (x : I → G) r, (∀ i, r ∈ adj i → x i = 0) → A x r = 0)

omit [Fintype I] [DecidableEq G] in
include locality in
/-- Coordinates vanishing on the kernel satisfy Hall's condition by
counting messages and the possible outputs on their neighboring rows. -/
theorem room (S : Finset I) (fixed : ∀ i ∈ S, ∀ x, A x = 0 → x i = 0) :
    S.card ≤ (S.biUnion adj).card := by
  classical
  let T := S.biUnion adj
  let pad (x : S → G) (i : I) := if h : i ∈ S then x ⟨i, h⟩ else 0
  let read (x : S → G) (r : T) := A (pad x) r
  have outside (x : S → G) (r : R) (hr : r ∉ T) : A (pad x) r = 0 := by
    apply locality
    intro i hi
    have his : i ∉ S := fun h => hr (mem_biUnion.mpr ⟨i, h, hi⟩)
    simp [pad, his]
  have inj : Function.Injective read := by
    intro x y eq
    have loss : A (pad x - pad y) = 0 := by
      rw [map_sub, sub_eq_zero]
      funext r
      by_cases hr : r ∈ T
      · exact congrFun eq ⟨r, hr⟩
      · rw [outside x r hr, outside y r hr]
    funext i
    have h := fixed i i.property _ loss
    simpa [pad, i.property, sub_eq_zero] using h
  have h := Fintype.card_le_of_injective read inj
  rw [Fintype.card_fun, Fintype.card_fun, Fintype.card_coe, Fintype.card_coe] at h
  exact (Nat.pow_le_pow_iff_right (Fintype.one_lt_card (α := G))).mp h

include locality in
/-- Match all but at most twice the maximum kernel weight to distinct rows. -/
theorem assign (t : ℕ)
    (sparse : ∀ x, A x = 0 → (univ.filter fun i => x i ≠ 0).card ≤ t) :
    ∃ F : Finset I, Fintype.card I ≤ F.card + 2*t ∧
      ∃ f : F → R, Function.Injective f ∧ ∀ i : F, f i ∈ adj i := by
  classical
  let K := univ.filter (fun x => A x = 0)
  have mem (x : I → G) : x ∈ K ↔ A x = 0 := by simp [K]
  obtain ⟨F, large, fixed⟩ := moving K ((mem 0).mpr (map_zero A))
    (fun x hx y hy => (mem _).mpr (by rw [map_add, (mem x).mp hx, (mem y).mp hy, add_zero]))
    t (fun x hx => sparse x ((mem x).mp hx))
  refine ⟨F, large, (all_card_le_biUnion_card_iff_existsInjective' (fun i : F => adj i)).mp ?_⟩
  intro s
  have hall := room A adj locality (s.image Subtype.val) (by
    intro i hi x hx
    obtain ⟨j, _, rfl⟩ := mem_image.mp hi
    exact fixed j j.property x ((mem x).mpr hx))
  rw [card_image_of_injective _ Subtype.val_injective] at hall
  apply hall.trans
  apply card_le_card
  intro r hr
  obtain ⟨i, hi, edge⟩ := mem_biUnion.mp hr
  obtain ⟨j, hj, rfl⟩ := mem_image.mp hi
  exact mem_biUnion.mpr ⟨j, hj, edge⟩

#print axioms moving
#print axioms room
#print axioms assign
end Bundles
