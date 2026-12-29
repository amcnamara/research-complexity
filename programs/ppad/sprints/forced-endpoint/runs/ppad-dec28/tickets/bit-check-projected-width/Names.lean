import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- Any subfamily of argument positions in both maps. A name has one
   null code, irrespective of how the arity was printed. Own x = some i
   means that x occurs only in name i within the subfamily. -/
namespace Names
open Finset
variable {I X : Type} [DecidableEq I] {M : ℕ}

structure Family (I X : Type) (M : ℕ) where
  own : X → Option I
  read : I → (X → Bool) → Option (Fin M)
  observes : ∀ i u v, read i u = read i v →
    ∀ x, own x = some i → u x = v x
  localRead : ∀ i u v, (∀ x, own x = none ∨ own x = some i → u x = v x) →
    read i u = read i v

namespace Family
variable (f : Family I X M)
abbrev Bits (i : I) := { x // f.own x = some i }

/-- Set every shared variable to false. -/
def single (i : I) (p : f.Bits i → Bool) (x : X) :=
  if h : f.own x = some i then p ⟨x,h⟩ else false

def encode (i : I) (p : f.Bits i → Bool) := f.read i (f.single i p)

theorem inject (i : I) : Function.Injective (f.encode i) := by
  intro p q eq
  funext x
  have h := f.observes i _ _ eq x.val x.property
  simpa [single, x.property] using h

def together (p : ∀ i, f.Bits i → Bool) (x : X) :=
  match h : f.own x with
  | some i => p i ⟨x,h⟩
  | none => false

theorem simultaneous (p : ∀ i, f.Bits i → Bool) (i : I) :
    f.read i (f.together p) = f.encode i (p i) := by
  apply f.localRead
  intro x hx
  unfold together
  split
  next j hj =>
    have eq : j = i := by simpa [hj] using hx
    subst j
    simp [single, hj]
  next hn => simp [single, hn]

variable [Fintype X] [DecidableEq X] [Fintype I]
def possible (i : I) := univ.image (f.encode i)

theorem perName (c : ℕ) (cap : ∀ u y, (∑ i, if f.read i u = some y then 1 else 0) ≤ c)
    (y : Fin M) :
    (∑ i, if some y ∈ f.possible i then 1 else 0) ≤ c := by
  have ex (i : I) : ∃ p : f.Bits i → Bool, some y ∈ f.possible i →
      f.encode i p = some y := by
    by_cases h : some y ∈ f.possible i
    · obtain ⟨p, _, hp⟩ := mem_image.mp h
      exact ⟨p, fun _ => hp⟩
    · exact ⟨fun _ => false, fun ok => (h ok).elim⟩
  choose p hp using ex
  refine le_trans (sum_le_sum ?_) (cap (f.together p) y)
  intro i _
  rw [f.simultaneous]
  by_cases h : some y ∈ f.possible i
  · simp [h, hp i h]
  · simp [h]

theorem allNames (c : ℕ) (cap : ∀ u y, (∑ i, if f.read i u = some y then 1 else 0) ≤ c) :
    (∑ i, 2 ^ Fintype.card (f.Bits i)) ≤ Fintype.card I + M * c := by
  have count (i : I) :
      2 ^ Fintype.card (f.Bits i) =
      ∑ y : Option (Fin M), if y ∈ f.possible i then (1:ℕ) else 0 := by
    have eq : (f.possible i).card = 2 ^ Fintype.card (f.Bits i) := by
      unfold possible
      rw [card_image_of_injective _ (f.inject i), card_univ, Fintype.card_fun,
        Fintype.card_bool]
    simp [sum_boole, eq]
  simp_rw [count]
  rw [sum_comm, Fintype.sum_option]
  apply Nat.add_le_add
  · have h := sum_le_card_nsmul univ (fun i => if none ∈ f.possible i then 1 else 0)
      1 (by intro i _; dsimp only; split <;> omega)
    simpa using h
  · have h := sum_le_card_nsmul univ
      (fun y => ∑ i, if some y ∈ f.possible i then 1 else 0)
      c (fun y _ => f.perName c cap y)
    simpa using h

#print axioms simultaneous
#print axioms allNames
end Family
end Names
