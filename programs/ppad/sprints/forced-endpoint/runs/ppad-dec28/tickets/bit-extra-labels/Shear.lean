/- Two XOR updates on arbitrary Boolean registers. The caller keeps the
   colour register unchanged. No global inverse is assumed for the decoder. -/
import Init
set_option autoImplicit false

namespace Extra.Shear

abbrev Bits (A : Type) := A → Bool
variable {E Y : Type}

def add {A : Type} (x y : Bits A) : Bits A := fun i => xor (x i) (y i)
def zero {A : Type} : Bits A := fun _ => false

@[simp] theorem cancel {A : Type} (x z : Bits A) : add (add x z) z = x := by
  funext i
  simp [add]

variable (L : Bits E → Bits Y) (D : Bits Y → Bits E)

def change (p : Bits E × Bits Y) : Bits E × Bits Y :=
  let y := add p.2 (L p.1)
  (add p.1 (D y), y)

def back (q : Bits E × Bits Y) : Bits E × Bits Y :=
  let x := add q.1 (D q.2)
  (x, add q.2 (L x))

theorem left (p : Bits E × Bits Y) : back L D (change L D p) = p := by
  simp [back, change]

theorem right (q : Bits E × Bits Y) : change L D (back L D q) = q := by
  simp [back, change]

theorem on_good (x : Bits E) (recovers : D (L x) = x) :
    change L D (x, zero) = (zero, L x) := by
  have clean : add zero (L x) = L x := by
    funext i
    simp [zero, add]
  simp only [change, clean, recovers]
  have clear : add x x = zero := by
    funext i
    simp [zero, add]
  rw [clear]

theorem fixes (hz : L zero = zero) (dz : D zero = zero) :
    change L D (zero, zero) = (zero, zero) := by
  rw [on_good L D zero (by rw [hz, dz]), hz]

/-- Membership on the entire enlarged cube, including words with
    inconsistent helper bits. -/
theorem exact_image (good : Bits E → Prop)
    (recovers : ∀ x, good x → D (L x) = x) (q : Bits E × Bits Y) :
    (∃ x, good x ∧ change L D (x, zero) = q) ↔
    q.1 = zero ∧ ∃ x, good x ∧ L x = q.2 := by
  constructor
  · rintro ⟨x, hx, rfl⟩
    rw [on_good L D x (recovers x hx)]
    exact ⟨rfl, x, hx, rfl⟩
  · rintro ⟨hz, x, hx, he⟩
    refine ⟨x, hx, ?_⟩
    rw [on_good L D x (recovers x hx), he, ← hz]

#print axioms left
#print axioms right
#print axioms on_good
#print axioms fixes
#print axioms exact_image
end Extra.Shear
