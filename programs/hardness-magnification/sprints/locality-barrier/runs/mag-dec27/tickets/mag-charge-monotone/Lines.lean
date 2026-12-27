import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Field.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! A coordinate image in characteristic two and the union of its products. -/
namespace IncreasingLines
open Finset

variable {F : Type} [Field F] [Fintype F] [DecidableEq F]

def phi (c x : F) := x + c * x ^ 2

def targets (c : F) := univ.image (phi c)

theorem pairs (two : ∀ x : F, x + x = 0) (c : F) (hc : c ≠ 0) :
    (targets c).card * 2 ≤ Fintype.card F := by
  have shift (x : F) : phi c (x + c⁻¹) = phi c x := by
    calc
      phi c (x + c⁻¹) = phi c x + (c⁻¹ + (c * c⁻¹) * c⁻¹) +
          (c * x * c⁻¹ + c * x * c⁻¹) := by unfold phi; ring
      _ = phi c x := by rw [mul_inv_cancel₀ hc, one_mul, two, two, add_zero, add_zero]
  have bound (y : F) (hy : y ∈ targets c) :
      2 ≤ (univ.filter fun x => phi c x = y).card := by
    obtain ⟨x, _, rfl⟩ := mem_image.mp hy
    have d : x ≠ x + c⁻¹ := by
      intro h
      exact inv_ne_zero hc (add_left_cancel ((add_zero x).trans h)).symm
    rw [← card_pair d]
    apply card_le_card
    intro z hz
    rcases mem_insert.mp hz with rfl | hx
    · simp
    · rw [mem_singleton.mp hx]
      simp [shift]
  calc
    (targets c).card * 2 = ∑ _y ∈ targets c, 2 := by simp
    _ ≤ ∑ y ∈ targets c, (univ.filter fun x => phi c x = y).card :=
      sum_le_sum bound
    _ = Fintype.card F := (card_eq_sum_card_image (phi c) univ).symm.trans card_univ

def slice (k : ℕ) (c : F) := Fintype.piFinset fun _ : Fin k => targets c

def marked (F : Type) [Field F] [Fintype F] [DecidableEq F] (k : ℕ) :=
  ((univ : Finset F).erase 0).biUnion (slice k)

theorem density (two : ∀ x : F, x + x = 0) (k : ℕ) :
    (marked F k).card * 2 ^ k ≤ (Fintype.card F - 1) * Fintype.card F ^ k := by
  calc
    (marked F k).card * 2 ^ k ≤
        (∑ c ∈ (univ : Finset F).erase 0, (slice k c).card) * 2 ^ k :=
      Nat.mul_le_mul_right _ card_biUnion_le
    _ = ∑ c ∈ (univ : Finset F).erase 0, (slice k c).card * 2 ^ k := sum_mul ..
    _ ≤ ∑ _c ∈ (univ : Finset F).erase 0, Fintype.card F ^ k := by
      apply sum_le_sum
      intro c hc
      have size : (slice k c).card = (targets c).card ^ k := by
        simp [slice, Fintype.card_piFinset]
      rw [size, ← mul_pow]
      exact Nat.pow_le_pow_left (pairs two c (mem_erase.mp hc).1) _
    _ = _ := by simp [card_erase_of_mem (mem_univ (0 : F))]

def line {k : ℕ} (x : Fin k → F) (c : F) (i : Fin k) := phi c (x i)

theorem punctured {k : ℕ} (x : Fin k → F) (c : F) (hc : c ≠ 0) :
    line x c ∈ marked F k := by
  refine mem_biUnion.mpr ⟨c, mem_erase.mpr ⟨hc, mem_univ _⟩, ?_⟩
  exact Fintype.mem_piFinset.mpr fun i => mem_image_of_mem (phi c) (mem_univ (x i))

theorem distinct {k : ℕ} (x : Fin k → F) (hx : x ∉ marked F k) :
    Function.Injective (line x) := by
  have nz : ∃ i, x i ≠ 0 := by
    by_contra! h
    have e : line x 1 = x := by funext i; simp [line, phi, h i]
    exact hx (e ▸ punctured x 1 one_ne_zero)
  obtain ⟨i, hi⟩ := nz
  intro c d eq
  have e : x i + c * (x i) ^ 2 = x i + d * (x i) ^ 2 := congrFun eq i
  exact mul_right_cancel₀ (pow_ne_zero 2 hi) (add_left_cancel e)

#print axioms pairs
#print axioms density
#print axioms punctured
#print axioms distinct
end IncreasingLines

namespace IncreasingSwaps
open Finset

variable {J R G : Type}

abbrev Prefix (J R : Type) := (J → Bool × Bool) × R

def move (mask : J → Bool) (p : Prefix J R) : Prefix J R :=
  (fun j => if mask j then (p.1 j).swap else p.1 j, p.2)

theorem undo (mask : J → Bool) : Function.Involutive (move (R := R) mask) := by
  intro p
  apply Prod.ext
  · funext j
    cases h : mask j <;> simp [move, h]
  · rfl

theorem plus (a b : J → Bool) (p : Prefix J R) :
    move a (move b p) = move (fun j => xor (a j) (b j)) p := by
  apply Prod.ext
  · funext j
    cases h : a j <;> cases h' : b j <;> simp [move, h, h']
  · rfl

/-- The group word of the paired prefix after swapping a mask. -/
theorem read_out (m : J → Bool) (p : Prefix J R)
    (paired : ∀ j, (p.1 j).2 = !(p.1 j).1) (j : J) :
    ((move m p).1 j).1 = xor (p.1 j).1 (m j) := by
  cases h : m j <;> simp [move, h, paired]

variable [Fintype J] [DecidableEq R] [Add G] [Fintype G]

/-- Exact part of the copy-permutation premise concerning the line.
The mask is the bit expansion of the parameter times the squared anchor. -/
theorem normalize (p : Prefix J R) (m : G → J → Bool)
    (add : ∀ a b j, m (a + b) j = xor (m a j) (m b j)) :
    let D := univ.image (fun t => move (m t) p)
    ∀ i ∈ D, ∃ e : Prefix J R ≃ Prefix J R, e p = i ∧
      (∀ y, e y ∈ D ↔ y ∈ D) ∧ ∀ t, e (move (m t) p) = move (m t) (e p) := by
  intro D i hi
  obtain ⟨s, _, rfl⟩ := mem_image.mp hi
  let e : Prefix J R ≃ Prefix J R :=
    ⟨move (m s), move (m s), undo _, undo _⟩
  have fw (y : Prefix J R) (h : y ∈ D) : e y ∈ D := by
    obtain ⟨t, _, rfl⟩ := mem_image.mp h
    refine mem_image.mpr ⟨s + t, mem_univ _, ?_⟩
    change _ = move (m s) (move (m t) p)
    rw [plus, funext (add s t)]
  refine ⟨e, rfl, fun y => ⟨?_, fw y⟩, ?_⟩
  · intro hy
    have h := fw _ hy
    exact (undo (m s) y) ▸ (show move (m s) (move (m s) y) ∈ D from h)
  · intro t
    change move (m s) (move (m t) p) = move (m t) (move (m s) p)
    rw [plus, plus]
    congr 1
    funext j
    exact Bool.xor_comm _ _

#print axioms read_out
#print axioms normalize
end IncreasingSwaps
