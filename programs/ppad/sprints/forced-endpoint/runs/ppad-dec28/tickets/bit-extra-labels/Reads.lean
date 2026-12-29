/- Decoder reads, local extension from accepted words and image checks. -/
import Std
set_option autoImplicit false

namespace Extra

abbrev Bits (A : Type) := A → Bool
variable {E Y V : Type}

/-- A list upper bound is enough. Repeated uses are charged with multiplicity. -/
theorem length_bound (es : List E) (J : E → List Y) (b : Nat)
    (size : ∀ e, (J e).length ≤ b) :
    (es.flatMap J).length ≤ b * es.length := by
  induction es with
  | nil => simp
  | cons e es ih =>
    rw [List.flatMap_cons, List.length_append, List.length_cons, Nat.mul_succ]
    exact Nat.add_comm _ _ ▸ Nat.add_le_add ih (size e)

/-- T describes forward reads and J describes decoder reads. -/
structure Code (E Y : Type) where
  L : Bits E → Bits Y
  D : Bits Y → Bits E
  T : Y → List E
  J : E → List Y
  forward : ∀ x x' j, (∀ e ∈ T j, x e = x' e) → L x j = L x' j
  recover : ∀ y y' e, (∀ j ∈ J e, y j = y' j) → D y e = D y' e

variable (c : Code E Y)

/-- agreement on all marks makes *every* recovered coordinate agree -/
theorem marked (es : List E) (all : ∀ e, e ∈ es) (x y : Bits Y)
    (agree : ∀ j ∈ es.flatMap c.J, x j = y j) : c.D x = c.D y := by
  funext e
  exact c.recover x y e (fun j hj => agree j (List.mem_flatMap.mpr ⟨e, all e, hj⟩))

/-- The labels determining one recovery equality include its true value. -/
def needed (side : E → V) (e : E) : List V :=
  side e :: ((c.J e).flatMap c.T).map side

theorem needed_bound (side : E → V) (e : E) (a b : Nat)
    (enc : ∀ j, (c.T j).length ≤ a) (dec : ∀ f, (c.J f).length ≤ b) :
    (needed c side e).length ≤ a * b + 1 := by
  simp only [needed, List.length_cons, List.length_map]
  exact Nat.succ_le_succ (Nat.le_trans (length_bound _ _ a enc) (Nat.mul_le_mul_left a (dec e)))

def layer (side : E → V) (off : Bits E) (u : Bits V) : Bits E :=
  fun e => xor (off e) (u (side e))

/-- If every queried pattern occurs among the good assignments,
    recovery there implies recovery everywhere on this layer. -/
theorem extend (side : E → V) (off : Bits E) (good : Bits V → Prop)
    (covers : ∀ (u : Bits V) (e : E), ∃ v, good v ∧ ∀ i ∈ needed c side e, u i = v i)
    (back : ∀ v, good v → c.D (c.L (layer side off v)) = layer side off v)
    (u : Bits V) : c.D (c.L (layer side off u)) = layer side off u := by
  funext e
  obtain ⟨v, hv, he⟩ := covers u e
  have same (f : E) (hf : side f ∈ needed c side e) :
      layer side off u f = layer side off v f :=
    congrArg (xor (off f)) (he _ hf)
  have eq : c.D (c.L (layer side off u)) e = c.D (c.L (layer side off v)) e := by
    apply c.recover
    intro j hj
    apply c.forward
    intro f hf
    apply same
    exact List.mem_cons.mpr (.inr (List.mem_map.mpr
      ⟨f, List.mem_flatMap.mpr ⟨j, hj, hf⟩, rfl⟩))
  rw [eq, back v hv]
  exact (same e (List.mem_cons.mpr (.inl rfl))).symm

/-- The re-encoding condition is essential for an image-only decoder. -/
theorem image_test (accept : Bits E → Prop)
    (back : ∀ x, accept x → c.D (c.L x) = x) (y : Bits Y) :
    (∃ x, accept x ∧ c.L x = y) ↔ accept (c.D y) ∧ c.L (c.D y) = y := by
  constructor
  · rintro ⟨x, hx, rfl⟩
    rw [back x hx]
    exact ⟨hx, rfl⟩
  · exact fun h => ⟨c.D y, h⟩

#print axioms length_bound
#print axioms marked
#print axioms needed_bound
#print axioms extend
#print axioms image_test
end Extra
