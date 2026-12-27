import Std

/-! Distinct responses after a split, and the aggregate price of two variable
inputs. The family of fills uses sets of names for complete proofs. -/
namespace ContextSlots

variable {I P : Type}

def combine (a b : I → Prop) (i : I) := a i ∨ b i

def reply (ok : (I → Prop) → P → Prop) (a : I → Prop) :=
  fun (b : I → Prop) (p : P) => ok (combine a b) p

theorem separated (ok : (I → Prop) → P → Prop)
    (down : ∀ a b, (∀ i, a i → b i) → ∀ p, ok b p → ok a p)
    (witness : ∀ i : I, ∃ p, ok (fun j => j ≠ i) p ∧ ¬ok (fun _ => True) p)
    (a a' : I → Prop) (i : I) (hi : a i) (hj : ¬a' i) :
    reply ok a ≠ reply ok a' := by
  obtain ⟨p, good, bad⟩ := witness i
  let b := fun j => ¬a j
  have hgood : reply ok a' b p := by
    apply down (combine a' b) (fun j => j ≠ i) _ p good
    intro j h e
    subst j
    exact Or.elim h hj (fun h' => h' hi)
  intro eq
  rw [← eq] at hgood
  apply bad
  apply down (fun _ => True) (combine a b) _ p hgood
  intro j _
  exact Classical.em (a j)

structure Request where
  left : Nat
  right : Nat
  isAnd : Bool

def slots (r : Request) :=
  if r.isAnd then max r.left r.right else r.left + r.right

def expensive (r : Request) :=
  if r.isAnd then min r.left r.right else 0

def requests (r : Request) := r.left + r.right

theorem count (l : List Request) :
    (l.map expensive).sum + (l.map slots).sum = (l.map requests).sum := by
  induction l with
  | nil => rfl
  | cons r l ih =>
    simp only [List.map_cons, List.sum_cons]
    unfold expensive slots requests at *
    split <;> omega

theorem budget (l : List Request) (leaves fillers : Nat)
    (uses : (l.map requests).sum ≤ (l.map slots).sum + leaves + fillers) :
    (l.map expensive).sum ≤ leaves + fillers := by
  have h := count l
  omega

theorem repeatLeft (a b j : Nat) (hle : a ≤ b) (hj : min a b < j) :
    (if j ≤ a then j else 1) = 1 := by
  split <;> omega

#print axioms separated
#print axioms count
#print axioms budget
#print axioms repeatLeft
end ContextSlots
