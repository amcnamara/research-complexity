import Std

namespace Blocks

/- q and y are the guessed and actual occupancy vectors.  The abstract
   label is additive on q plus a nonnegative increment. -/
theorem removed {ι G : Type} [Add G]
    (count : (ι → Nat) → Nat) (code : (ι → Nat) → G)
    (sum : ∀ a b, count (fun i => a i + b i) = count a + count b)
    (add : ∀ a b, code (fun i => a i + b i) = code a + code b)
    (cancel : ∀ a b c : G, a + b = a + c → b = c)
    (g : Nat)
    (uniq : ∀ a b, count a = g → count b = g → code a = code b → a = b)
    (q y d : ι → Nat) (sub : ∀ i, q i ≤ y i)
    (size : count y = count q + g) (mass : count d = g)
    (tag : code y = code q + code d) :
    ∀ i, y i = q i + d i := by
  let r := fun i => y i - q i
  have split : (fun i => q i + r i) = y :=
    funext fun i => Nat.add_sub_of_le (sub i)
  have nr := sum q r
  have cr := add q r
  rw [split, size] at nr
  rw [split, tag] at cr
  have eq := uniq d r mass (by omega) (cancel _ _ _ cr)
  rw [eq]
  intro i
  exact congrFun split.symm i

/- When a block loses no mass, every member is forced. -/
theorem stable_member (a b z w : Nat)
    (total : a + z = b + w) (left : a ≤ b) (other : z ≤ w) :
    a = b := by omega

/- Stability makes the two rails of a visible bit exact on feasible rows. -/
theorem rail {α : Type} (valid : α → Prop) (bit : α → Prop)
    (x : Prop) (existsRow : ∃ a, valid a)
    (fixed : ∀ a, valid a → (bit a ↔ x)) :
    (∃ a, valid a ∧ ¬ bit a) ↔ ¬ x := by
  constructor
  · rintro ⟨a, h, neg⟩ pos
    exact neg ((fixed a h).mpr pos)
  · intro neg
    obtain ⟨a,h⟩ := existsRow
    exact ⟨a,h,fun v => neg ((fixed a h).mp v)⟩

/- Existential prefix flags suffice to choose one whole descriptor. -/
theorem extend {α : Type} (admissible : List Bool → Prop)
    (completion : List Bool → α → Prop)
    (extendible : ∀ p, admissible p ↔ ∃ a, completion p a)
    (step : ∀ p, (∃ a, completion p a) →
      (∃ a, completion (p ++ [false]) a) ∨ (∃ a, completion (p ++ [true]) a))
    (p : List Bool) (ok : admissible p) [Decidable (admissible (p ++ [false]))] :
    admissible (p ++ [if admissible (p ++ [false]) then false else true]) := by
  split
  · assumption
  · next bad =>
    apply (extendible _).mpr
    exact (step p ((extendible p).mp ok)).resolve_left
      (fun h => bad ((extendible _).mpr h))

#print axioms removed
#print axioms stable_member
#print axioms rail
#print axioms extend
end Blocks
