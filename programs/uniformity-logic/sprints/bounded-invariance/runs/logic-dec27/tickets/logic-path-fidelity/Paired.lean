/- Finite incidence calculations in lower.md. No expansion theorem assumed. -/
import Std
namespace Fidelity
variable {X : Type}

/-- A suffix can accept either or both orientations of a disagreement. -/
structure Test (X : Type) where
  a : X
  b : X
  left : Bool
  right : Bool

def weight (e : Test X) : Int := e.left.toNat + e.right.toNat

def accept (e : Test X) (f : X → Bool) : Int :=
  if f e.a == f e.b then 0 else (if f e.a then e.left else e.right).toNat

def cross (e : Test X) (f : X → Bool) : Int := if f e.a == f e.b then 0 else weight e

def total (es : List (Test X)) (h : Test X → Int) := (es.map h).sum

def cut (es : List (Test X)) (f : X → Bool) := total es (fun e => cross e f)

def score (es : List (Test X)) (f : X → Bool) := total es (fun e => accept e f)

theorem complement (es : List (Test X)) (f : X → Bool) :
    cut es f = score es f + score es (fun x => !(f x)) := by
  induction es with
  | nil => rfl
  | cons e es ih =>
    have h : cross e f = accept e f + accept e (fun x => !(f x)) := by
      cases ha : f e.a <;> cases hb : f e.b <;>
        simp [cross, accept, weight, ha, hb, Int.add_comm]
    simp only [cut, score, total, List.map_cons, List.sum_cons] at *
    omega

def between (e : Test X) (p q : X → Bool) : Int :=
  if (p e.a && q e.b) || (q e.a && p e.b) then weight e else 0

/-- For disjoint indicators, in particular two distinct singletons. -/
theorem two_sets (es : List (Test X)) (p q : X → Bool)
    (disj : ∀ x, (p x && q x) = false) :
    cut es p + cut es q - cut es (fun x => p x || q x) =
      2 * total es (fun e => between e p q) := by
  induction es with
  | nil => rfl
  | cons e es ih =>
    have h : cross e p + cross e q - cross e (fun x => p x || q x) =
        2 * between e p q := by
      have a := disj e.a
      have b := disj e.b
      cases h1 : p e.a <;> cases h2 : p e.b <;>
        cases h3 : q e.a <;> cases h4 : q e.b <;>
        simp [h1, h2, h3, h4, cross, between] at * <;> omega
    simp only [cut, total, List.map_cons, List.sum_cons] at *
    omega

def signed (e : Test X) (side f : X → Bool) : Int :=
  if side e.a == side e.b then 0 else if f e.a == f e.b then weight e else -weight e

/-- The change on negating one side is a signed sum on cross edges only. -/
theorem flip_side (es : List (Test X)) (side f : X → Bool) :
    cut es (fun x => xor (side x) (f x)) - cut es f =
      total es (fun e => signed e side f) := by
  induction es with
  | nil => rfl
  | cons e es ih =>
    have h : cross e (fun x => xor (side x) (f x)) - cross e f =
        signed e side f := by
      cases h1 : side e.a <;> cases h2 : side e.b <;>
        cases h3 : f e.a <;> cases h4 : f e.b <;>
        simp [h1, h2, h3, h4, cross, signed, xor]
    simp only [cut, total, List.map_cons, List.sum_cons] at *
    omega

def mass (pairs : List (X × X)) (f : X → Bool) : Nat :=
  (pairs.map (fun a => (f a.1).toNat + (f a.2).toNat)).sum

/-- Both labelings have exactly one positive per pair. -/
theorem paired_balance (pairs : List (X × X)) (side f : X → Bool)
    (hs : ∀ p ∈ pairs, side p.1 = side p.2)
    (hf : ∀ p ∈ pairs, f p.1 ≠ f p.2) :
    mass pairs f = pairs.length ∧
      mass pairs (fun x => xor (side x) (f x)) = pairs.length := by
  induction pairs with
  | nil => exact ⟨rfl, rfl⟩
  | cons p ps ih =>
    have k := ih (fun q h => hs q (List.mem_cons_of_mem p h))
      (fun q h => hf q (List.mem_cons_of_mem p h))
    have a := hs p List.mem_cons_self
    have b := hf p List.mem_cons_self
    simp only [mass, List.map_cons, List.sum_cons, List.length_cons, a] at *
    cases h1 : side p.2 <;> cases h2 : f p.1 <;> cases h3 : f p.2 <;>
      simp [h2, h3, xor] at b k ⊢ <;> constructor <;> omega

#print axioms complement
#print axioms two_sets
#print axioms flip_side
#print axioms paired_balance
end Fidelity
