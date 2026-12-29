import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Fintype.Sets
import Mathlib.Data.Fintype.EquivFin

namespace LiftThree.Interleaving

variable {k : ℕ} {X : Type}

/-- Erase positions determined by the remaining positions, with no
    contiguity or ordering requirement. -/
theorem capacity [Fintype X] (p : X → Fin k → Bool) (inj : Function.Injective p)
    (keep : Finset (Fin k))
    (determined : ∀ x y, (∀ i ∈ keep, p x i = p y i) →
        ∀ j ∉ keep, p x j = p y j) :
    Fintype.card X ≤ 2 ^ keep.card := by
  let short : X → (↥keep → Bool) := fun x i => p x i.val
  have h : Function.Injective short := by
    intro x y hxy
    have eq : ∀ i ∈ keep, p x i = p y i :=
      fun i hi => congrFun hxy ⟨i, hi⟩
    apply inj
    funext i
    by_cases hi : i ∈ keep
    · exact eq i hi
    · exact determined x y eq i hi
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective short h

/-- Equal control vectors and constant answers on each control setting
    keep a tree root determined after any further restriction. -/
theorem extend {D T : Type} (smaller larger : Set X) (sub : smaller ⊆ larger)
    (p : X → D) (ctrl : X → T) (root : X → Bool)
    (previous : ∀ x ∈ larger, ∀ y ∈ larger, p x = p y → ctrl x = ctrl y)
    (fixed : ∀ t, ∃ b, ∀ x ∈ smaller, ctrl x = t → root x = b) :
    ∀ x ∈ smaller, ∀ y ∈ smaller, p x = p y → root x = root y := by
  intro x hx y hy hxy
  obtain ⟨_, hb⟩ := fixed (ctrl x)
  exact (hb x hx rfl).trans (hb y hy (previous x (sub hx) y (sub hy) hxy).symm).symm

/-- Upper and lower values at the endpoints of a sorted run
    certify the intermediate answer throughout a face. -/
theorem between (f : X → ℕ → Bool) (mono : ∀ x, Monotone (f x))
    (lo hi : ℕ) (b : Bool) (low : ∀ x, f x lo = b)
    (high : ∀ x, f x hi = b) (i : ℕ) (h : lo ≤ i) (g : i ≤ hi) :
    ∀ x, f x i = b := by
  intro x
  exact le_antisymm ((mono x g).trans_eq (high x))
    ((low x).symm.trans_le (mono x h))

#print axioms capacity
#print axioms extend
#print axioms between
end LiftThree.Interleaving
