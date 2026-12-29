import Mathlib.Data.Nat.Basic

/-! Equality of a packed transition and the OR of its unpacked copies.
The transition is arbitrary, including all collision behavior. -/
namespace MiddleCheck

variable {B C : Type*} {g s δ : ℕ} {src dst : ℕ → Prop}

def UniqueAt (g : ℕ) (live : ℕ → Prop) :=
  ∀ x y, live x → live y → x % g = y % g → x = y

def select (g : ℕ) (live : ℕ → Prop) (bits : ℕ → B → Prop) (s : ℕ) (b : B) :=
  ∃ w, live w ∧ w % g = s ∧ bits w b

theorem read (unique : UniqueAt g src) (bits : ℕ → B → Prop)
    (x : ℕ) (on : src x) (slot : x % g = s) :
    select g src bits s = bits x := by
  funext b
  apply propext
  constructor
  · rintro ⟨v, hv, same, h⟩
    rwa [unique v x hv on (same.trans slot.symm)] at h
  · exact fun h => ⟨x, on, slot, h⟩

def arc (g δ s : ℕ) (src dst : ℕ → Prop) (w : ℕ) :=
  dst w ∧ w % g = s ∧ δ ≤ w ∧ src (w-δ)

/-- δ is zero on a skip and one on an inclusion. A coefficient row at
zero can be arbitrary because a skip ignores it. Pairs of rails are bits
with separate indices. The inclusion also requires the input bit. -/
theorem packed (prev : UniqueAt g src) (next : UniqueAt g dst) (size : δ ≤ g)
    (coef : ℕ → C → Prop) (old : ℕ → B → Prop)
    (op : (C → Prop) → (B → Prop) → Prop) (s : ℕ) :
    ((∃ w, arc g δ s src dst w) ∧
      op (select g dst coef s) (select g src old ((s+(g-δ)) % g))) ↔
      ∃ w, arc g δ s src dst w ∧ op (coef w) (old (w-δ)) := by
  have eval (w) (h : arc g δ s src dst w) :
      op (select g dst coef s) (select g src old ((s+(g-δ)) % g)) =
        op (coef w) (old (w-δ)) := by
    obtain ⟨live, place, room, earlier⟩ := h
    have pred : (w-δ) % g = (s+(g-δ)) % g := by
      rw [← place, Nat.mod_add_mod, show w+(g-δ)=w-δ+g by omega, Nat.add_mod_right]
    rw [read next coef w live place, read prev old _ earlier pred]
  constructor
  · rintro ⟨⟨w, h⟩, bit⟩
    exact ⟨w, h, (eval w h).mp bit⟩
  · rintro ⟨w, h, bit⟩
    exact ⟨⟨w, h⟩, (eval w h).mpr bit⟩

#print axioms read
#print axioms packed
end MiddleCheck
