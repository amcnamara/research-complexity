import Mathlib.Data.List.Basic
import Mathlib.Data.List.Count

namespace Prefix

/- The first bit says whether this position is payload. The second
   is the physical value. None retains the position of a payload slot. -/
abbrev Slots := List (Bool × Bool)

def mask (xs : Slots) : List (Option Bool) :=
  xs.map (fun t => if t.1 then none else some t.2)

def parity : Slots → Bool
  | [] => false
  | (d,b) :: xs => if d then b ^^ parity xs else parity xs

def replace (e : Bool) : Slots → Slots
  | [] => []
  | (d,b) :: xs =>
    if d then (true,e) :: replace false xs
    else (false,b) :: replace e xs

theorem shape (e : Bool) (xs : Slots) : mask (replace e xs) = mask xs := by
  induction xs generalizing e with
  | nil => rfl
  | cons h xs ih =>
    obtain ⟨d,b⟩ := h
    unfold mask at *
    cases d <;> simp [replace, ih]

theorem zero (xs ys : Slots) :
    parity (replace false xs ++ ys) = parity ys := by
  induction xs with
  | nil => rfl
  | cons h xs ih =>
    obtain ⟨d,b⟩ := h
    cases d <;> simp [replace, parity, ih]

theorem split (xs ys : Slots) :
    parity (xs ++ ys) = (parity xs ^^ parity ys) := by
  induction xs with
  | nil => simp [parity]
  | cons h xs ih =>
    obtain ⟨d,b⟩ := h
    cases d <;> simp [parity, ih, Bool.xor_assoc]

theorem keep (xs ys : Slots) :
    parity (replace (parity xs) xs ++ ys) = parity (xs ++ ys) := by
  induction xs with
  | nil => rfl
  | cons h xs ih =>
    obtain ⟨d,b⟩ := h
    cases d with
    | false => simpa [replace, parity] using ih
    | true => simp [replace, parity, zero, split xs ys, Bool.xor_assoc]

/- A false length can be detected using the mask length. No suffix
   assumption, including its first bit or how much payload it has. -/
theorem continuation (xs ys : Slots)
    (accept : List (Option Bool) → Bool → Prop) :
    let zs := replace (parity xs) xs ++ ys
    zs.length = (xs ++ ys).length ∧
      (accept (mask zs) (parity zs) ↔ accept (mask (xs ++ ys)) (parity (xs ++ ys))) := by
  have hm : mask (replace (parity xs) xs ++ ys) = mask (xs ++ ys) := by
    have h := shape (parity xs) xs
    unfold mask at *
    simp only [List.map_append, h]
  have hl := congrArg List.length hm
  unfold mask at hl
  simp only [List.length_map] at hl
  exact ⟨hl, by rw [hm, keep]⟩

theorem cost (xs : Slots) (e : Bool) :
    ((replace e xs).map Prod.snd).count true ≤
      (mask xs).count (some true) + e.toNat := by
  induction xs generalizing e with
  | nil => simp [replace]
  | cons h xs ih =>
    obtain ⟨d,b⟩ := h
    have h₀ := ih false
    have h₁ := ih true
    unfold mask at *
    cases d <;> cases b <;> cases e <;>
      simp [replace, List.count_cons] at * <;> omega

theorem sparse (xs : Slots) (h : (mask xs).count (some true) ≤ 2) :
    ((replace (parity xs) xs).map Prod.snd).count true ≤ 3 := by
  have le := cost xs (parity xs)
  have hb : (parity xs).toNat ≤ 1 := by cases parity xs <;> decide
  omega

#print axioms shape
#print axioms zero
#print axioms split
#print axioms keep
#print axioms continuation
#print axioms cost
#print axioms sparse
end Prefix
