import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith

/-! Conditional direct observations of six independent shares of one bit. -/
namespace ControlSix
open scoped Classical
abbrev Row := Fin 6
abbrev Word := Row → Bool

def flip (i : Row) (x : Word) : Word := fun j => if j = i then !x j else x j

lemma inv (i : Row) (x : Word) : flip i (flip i x) = x := by
  funext j
  by_cases h : j = i <;> simp [flip,h]

def value (x : Word) : Bool :=
  x 0 ^^ x 1 ^^ x 2 ^^ x 3 ^^ x 4 ^^ x 5

lemma toggle (i : Row) (x : Word) : value (flip i x) = !value x := by
  have all : ∀ a b c d e f : Bool, ∀ j : Fin 6,
      let y := fun k : Fin 6 => match k.val with
          | 0 => a
          | 1 => b
          | 2 => c
          | 3 => d
          | 4 => e
          | _ => f
      value (flip j y) = !value y := by decide
  let y := fun k : Fin 6 => match k.val with
          | 0 => x 0
          | 1 => x 1
          | 2 => x 2
          | 3 => x 3
          | 4 => x 4
          | _ => x 5
  have eq : y = x := by
    funext ⟨k,h⟩
    match k with
    | 0 | 1 | 2 | 3 | 4 | 5 => rfl
    | k+6 => omega
  have a : value (flip i y) = !value y :=
    all (x 0) (x 1) (x 2) (x 3) (x 4) (x 5) i
  rwa [eq] at a

def compatible (seen : Row → Prop) (bits : Word) (b : Bool) :=
  { x : Word // (∀ i, seen i → x i = bits i) ∧ value x = b }

def change {seen : Row → Prop} {bits : Word} {i : Row} {b c : Bool}
    (miss : ¬seen i) (opp : (!b) = c) (x : compatible seen bits b) :
    compatible seen bits c :=
  ⟨flip i x.val, by
    constructor
    · intro j hj
      have ne : j ≠ i := by intro h; apply miss; rwa [← h]
      simpa [flip, ne] using x.property.1 j hj
    · rw [toggle, x.property.2, opp]⟩

def pair {seen : Row → Prop} (bits : Word) {i : Row} (miss : ¬seen i) :
    compatible seen bits false ≃ compatible seen bits true where
  toFun := change miss rfl
  invFun := change miss rfl
  left_inv := fun x => Subtype.ext (inv i x.val)
  right_inv := fun x => Subtype.ext (inv i x.val)

theorem budget (k t a calls : Nat)
    (packed : 15*k ≤ 64*t) (direct : 64*a ≤ k) (extra : 720*calls ≤ t) :
    80*(a/6 + calls) ≤ t := by omega

#print axioms toggle
#print axioms pair
#print axioms budget
end ControlSix
