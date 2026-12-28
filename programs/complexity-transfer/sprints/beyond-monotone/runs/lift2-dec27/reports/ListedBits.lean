/- Two copies of a middle-layer data word may use different controls.
   These finite implications concern the five appended first entries only. -/
namespace ListedBits

abbrev Bit := Fin 5
abbrev Flags := Bit → Bool

def positive (i : Fin 3) (j : Bit) : Bool :=
  if j.val < 2 then i.val != 1 else i.val != 0

def negative (i : Fin 7) (j : Bit) : Bool :=
  let a := i.val - 1
  if i.val == 0 then false
  else if j.val < 2 then j.val == a / 3 else j.val - 2 != a % 3

def transcript (i left right : Bit) (z : Flags) : Bool × Bool :=
  (z i, z (if z i then right else left))

set_option maxHeartbeats 2000000 in
theorem twoReads :
    ∀ i left right : Bit, ∃ x ∈ List.finRange 3, ∃ y ∈ List.finRange 7,
      transcript i left right (positive x) = transcript i left right (negative y) := by
  decide

theorem oneReadOnSlice :
    ∀ h i : Bit, ∃ x ∈ List.finRange 3, ∃ y ∈ List.finRange 7,
      positive x h = false ∧ negative y h = false ∧
      positive x i = negative y i := by
  decide

/-- The auxiliary output tests the pivot on all retained negative copies. -/
theorem distinguish {U V A : Type} (f : U → A) (g : V → A) (d : A → Bool)
    (hit : ∃ x y, f x = g y)
    (low : ∀ x, d (f x) = true) :
    ∃ y, d (g y) = true := by
  obtain ⟨x, y, h⟩ := hit
  exact ⟨y, h ▸ low x⟩

def middleRank (z : Flags) : Nat :=
  (z 0 || z 1 || z 2).toNat + (z 0 || z 1).toNat + (z 0 && z 1).toNat

def twoBitAnswer (z : Flags) : Bool :=
  let k := (z 0).toNat + (z 1).toNat
  (k == 2) || ((k == 0) && decide (2 ≤ (z 2).toNat + (z 3).toNat + (z 4).toNat))

theorem middle :
    (∀ x, (middleRank (positive x) = 1 ∨ middleRank (positive x) = 3) ∧
      twoBitAnswer (positive x) = true) ∧
    (∀ y, (middleRank (negative y) = 0 ∨ middleRank (negative y) = 2) ∧
      twoBitAnswer (negative y) = false) := by
  decide

def joined (z : Flags) : Bool := (z 0 && z 1) || (z 2 && z 3 && z 4)

def below (u v : Flags) : Prop := ∀ i, u i = true → v i = true

/-- Every one of the 32 points is pinned by a minimal or maximal control. -/
theorem cover (a b c d e : Bool) :
    let z : Flags := fun j => match j.val with
      | 0 => a | 1 => b | 2 => c | 3 => d | _ => e
    (joined z = true ∧ ∃ x ∈ List.finRange 3, below (positive x) z) ∨
    (joined z = false ∧ ∃ y ∈ List.finRange 7, below z (negative y)) := by
  unfold below
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> decide

/-- Four ordered ranks with alternating pivot bits force two rises. -/
theorem alternating (a b c d : Nat) (h₁ : a ≤ b) (h₂ : b ≤ c) (h₃ : c ≤ d)
    (v : Nat → Bool) (ha : v a = false) (hb : v b = true)
    (hc : v c = false) (hd : v d = true) :
    a < b ∧ b < c ∧ c < d := by
  refine ⟨Nat.lt_of_le_of_ne h₁ ?_, Nat.lt_of_le_of_ne h₂ ?_, Nat.lt_of_le_of_ne h₃ ?_⟩
  · intro h
    rw [h, hb] at ha
    contradiction
  · intro h
    rw [h, hc] at hb
    contradiction
  · intro h
    rw [h, hd] at hc
    contradiction

#print axioms twoReads
#print axioms oneReadOnSlice
#print axioms distinguish
#print axioms middle
#print axioms cover
#print axioms alternating
end ListedBits
