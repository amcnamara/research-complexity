import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Finset.Card

namespace TapeOrders
open Finset

-- header and row prefix stand for fixed encodings of the fields outside
-- the undistinguished columns. Each entry in a column codes one triple.
structure Listing (s t : ℕ) where
  header : ℕ
  row : Fin s → ℕ × (Fin t → ℕ)

variable {s t : ℕ}

def col (a : Listing s t) (j : Fin t) := fun i => (a.row i).2 j

def rows (a : Listing s t) (p : Equiv.Perm (Fin s)) : Listing s t :=
  ⟨a.header, fun i => a.row (p i)⟩

def tapes (a : Listing s t) (p : Equiv.Perm (Fin t)) : Listing s t :=
  ⟨a.header, fun i => ((a.row i).1, fun j => (a.row i).2 (p j))⟩

theorem separateRows (a : Listing s t) (d : Function.Injective a.row) :
    Function.Injective (rows a) := by
  intro p q eq
  ext i : 1
  exact d (congrArg (fun x => x.row i) eq)

theorem separateTapes (a : Listing s t) (d : Function.Injective (col a)) :
    Function.Injective (tapes a) := by
  intro p q eq
  ext j : 1
  apply d
  funext i
  exact congrArg (fun x => (x.row i).2 j) eq

-- Fix the counts and the total length. The observations in B are
-- numbered. U is a finite set of ordered strings at this length.
theorem spread {α : Type} (n : ℕ) (B : Finset ℕ) (U : Finset α)
    (readOut : α → ℕ) (f : ℕ → Equiv.Perm (Fin n) → α)
    (valid : ∀ i ∈ B, ∀ p, f i p ∈ U ∧ readOut (f i p) = i)
    (diff : ∀ i ∈ B, Function.Injective (f i)) :
    B.card * Nat.factorial n ≤ U.card := by
  classical
  let V := B ×ˢ (univ : Finset (Equiv.Perm (Fin n)))
  have bound : V.card ≤ U.card := by
    refine card_le_card_of_injOn (fun x => f x.1 x.2)
      (fun x hx => (valid x.1 (mem_product.mp hx).1 x.2).1) ?_
    rintro ⟨i,p⟩ hi ⟨j,q⟩ hj eq
    have mem := (mem_product.mp hi).1
    change f i p = f j q at eq
    have ij := (valid i mem p).2.symm.trans
      ((congrArg readOut eq).trans (valid j (mem_product.mp hj).1 q).2)
    subst j
    rw [diff i mem eq]
  simpa only [V, card_product, card_univ, Fintype.card_perm, Fintype.card_fin] using bound

theorem factorialBound (B : Finset ℕ) (U : Finset (Listing s t))
    (readOut : Listing s t → ℕ) (a : ℕ → Listing s t)
    (distinctR : ∀ i ∈ B, Function.Injective (a i).row)
    (distinctT : ∀ i ∈ B, Function.Injective (col (a i)))
    (validR : ∀ i ∈ B, ∀ p, rows (a i) p ∈ U ∧ readOut (rows (a i) p) = i)
    (validT : ∀ i ∈ B, ∀ p, tapes (a i) p ∈ U ∧ readOut (tapes (a i) p) = i) :
    B.card * Nat.factorial (max s t) ≤ U.card := by
  rcases le_total s t with h | h
  · rw [max_eq_right h]
    exact spread t B U readOut (fun i => tapes (a i)) validT
      (fun i hi => separateTapes _ (distinctT i hi))
  · rw [max_eq_left h]
    exact spread s B U readOut (fun i => rows (a i)) validR
      (fun i hi => separateRows _ (distinctR i hi))

-- The two actions together need not be free, even when rows and
-- columns separately are all different.
def diagonal (n : ℕ) : Listing n n :=
  ⟨0, fun i => (0, fun j => if i = j then 2 else 1)⟩

theorem matched (p : Equiv.Perm (Fin s)) :
    rows (tapes (diagonal s) p) p = diagonal s := by
  simp [rows, tapes, diagonal]

#print axioms separateRows
#print axioms separateTapes
#print axioms spread
#print axioms factorialBound
#print axioms matched
end TapeOrders
