import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! Cardinality and depth deductions for sharp.md. No assumption of
independent gate answers or of a balanced aggregation tree. -/

namespace PositiveIdentifier

open Finset

abbrev Bits (n : ℕ) := Fin n → Bool

/-- On the cube, agreement at the direct readers propagates in topological
order. Constant taps on this cube can be omitted. -/
theorem reader_count {k q : ℕ} (readers : Finset (Fin q))
    (answer : Bits k → Bits q) (identify : Function.Injective answer)
    (same : ∀ x y i, i ∉ readers →
      (∀ j, j < i → answer x j = answer y j) → answer x i = answer y i) :
    k ≤ readers.card := by
  let record : Bits k → (↥readers → Bool) := fun x j => answer x j.val
  have inj : Function.Injective record := by
    intro x y hxy
    apply identify
    funext i
    induction i using WellFoundedLT.induction with
    | ind i ih =>
      by_cases hi : i ∈ readers
      · exact congrFun hxy ⟨i, hi⟩
      · exact same x y i hi ih
  have bound := Fintype.card_le_of_injective _ inj
  simp only [Bits, Fintype.card_fun, Fintype.card_bool, Fintype.card_fin,
    Fintype.card_coe] at bound
  exact (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp bound

/-- The key includes both the affine interface and all raw suffix reads.
Equal keys imply a difference with the zero key. -/
theorem raw_suffix {N h r H : ℕ} (Y : Finset (Bits N))
    (key : Bits N → Bits h × Bits r)
    (sparse : Y.card ≤ 2^H)
    (affine : ∀ x y, key x = key y → key (fun i => xor (x i) (y i)) = key (fun _ => false))
    (accept : ∀ x, key x = key (fun _ => false) → x ∈ Y) :
    N ≤ h + r + H := by
  classical
  let rep := Function.invFun key
  have valid (x : Bits N) : key (rep (key x)) = key x :=
    Function.invFun_eq ⟨x, rfl⟩
  let encode : Bits N → (Bits h × Bits r) × ↥Y :=
    fun x => (key x, ⟨fun i => xor (x i) (rep (key x) i),
      accept _ (affine _ _ (valid x).symm)⟩)
  have inj : Function.Injective encode := by
    intro x y e
    have same : key x = key y := congrArg Prod.fst e
    funext i
    have eq : xor (x i) (rep (key x) i) = xor (y i) (rep (key y) i) :=
      congrArg (fun z => z.2.val i) e
    rw [same] at eq
    cases hx : x i <;> cases hy : y i <;> cases hc : rep (key y) i <;>
      simp_all only [Bool.false_xor, Bool.true_xor, Bool.not_true, Bool.not_false,
        Bool.false_eq_true, Bool.true_eq_false]
  have bound := Fintype.card_le_of_injective _ inj
  simp only [Bits, Fintype.card_prod, Fintype.card_fun, Fintype.card_bool,
    Fintype.card_fin, Fintype.card_coe] at bound
  apply (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
  rw [pow_add, pow_add]
  exact bound.trans (Nat.mul_le_mul_left _ sparse)

/-- Each assigned set of positions fits under a cone of depth d and
also under chunks of width b hanging below l aggregation levels. -/
theorem paths {I X : Type*} (bits : Finset I) (covered : Finset X)
    (positions : I → Finset X) (d l : I → ℕ) (b J : ℕ)
    (nonempty : bits.Nonempty) (hb : 1 ≤ b)
    (cover : ∀ x ∈ covered, ∃ i ∈ bits, x ∈ positions i)
    (below : ∀ i ∈ bits, (positions i).card ≤ b ^ d i)
    (above : ∀ i ∈ bits, (positions i).card ≤ b * b ^ l i)
    (depth : ∀ i ∈ bits, d i + (1 + l i) ≤ J) :
    covered.card ^ 2 ≤ bits.card ^ 2 * b ^ J := by
  classical
  obtain ⟨i, hi, large⟩ := exists_max_image bits (fun j => (positions j).card) nonempty
  have total : covered.card ≤ bits.card * (positions i).card := calc
    _ ≤ (bits.biUnion positions).card := card_le_card fun x hx => mem_biUnion.mpr (cover x hx)
    _ ≤ ∑ j ∈ bits, (positions j).card := card_biUnion_le
    _ ≤ ∑ _j ∈ bits, (positions i).card := sum_le_sum large
    _ = _ := by rw [sum_const]; rfl
  have localBound : (positions i).card ^ 2 ≤ b ^ J := calc
    _ = (positions i).card * (positions i).card := sq _
    _ ≤ b ^ d i * (b * b ^ l i) := Nat.mul_le_mul (below i hi) (above i hi)
    _ = b ^ (d i + (1 + l i)) := by rw [pow_add, pow_add, pow_one]
    _ ≤ b ^ J := Nat.pow_le_pow_right hb (depth i hi)
  refine (Nat.pow_le_pow_left total 2).trans ?_
  rw [mul_pow]
  exact Nat.mul_le_mul_left _ localBound

#print axioms reader_count
#print axioms raw_suffix
#print axioms paths

end PositiveIdentifier
