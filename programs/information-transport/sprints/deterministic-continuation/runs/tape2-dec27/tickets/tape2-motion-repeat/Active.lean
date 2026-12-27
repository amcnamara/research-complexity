import Axes

/- Keep the high inputs free while charging the selected coordinates.
   After fixing unused inputs, the prefix still supplies the same guard
   with one active address and all its single-coordinate neighbors. -/
namespace ActiveCore
open LateBlock
variable {α β : Type}

def full (x : α) : (k : Nat) → Dom α k
  | 0 => x
  | k+1 => (true, full x k)

def atFull {k : Nat} (f : Wire (Dom α k)) : Wire α :=
  fun x => f (full x k)

def neighbors (x : α) : (k : Nat) → Wire (Dom α k) → Prop
  | 0, _ => True
  | k+1, f => f (false, full x k) = false ∧ neighbors x k (f ∘ withBit true)

/-- The high prefix supplies all k witnesses even if the final block
    is completely unconstrained off the single intact slab. -/
theorem selectedPath {k : Nat} {f : Wire (Dom α k)} {g : Wire α} {x : α}
    (top : atFull f = g) (one : g x = true) (zeros : neighbors x k f) :
    path k f g := by
  induction k with
  | zero => exact top
  | succ k ih =>
    obtain ⟨off, rest⟩ := zeros
    refine ⟨true, ?_, ih top rest⟩
    intro he
    have on : f (true, full x k) = true := (congrFun top x).trans one
    have eq : f (true, full x k) = f (false, full x k) := congrFun he (full x k)
    rw [on, off] at eq
    contradiction

/-- A projection can fix or rename raw inputs. -/
theorem projectCost {P : Wire β → Prop} {Q : Wire α → Prop} {s : α → β}
    {z : Wire β} {r : Nat} (pins : ∀ v, P v → Has Q [] (v ∘ s))
    (low : Lower Q (z ∘ s) r) : Lower P z r := by
  intro n made
  obtain ⟨xs, ok, out, rfl⟩ := made
  have slice : Slice P Q s s :=
    ⟨fun v hv => ⟨pins v hv, pins v hv, fun ne => False.elim (ne rfl)⟩⟩
  obtain ⟨ys, _, _, _, ty, _, ly, _, all⟩ := project slice ok
  have bound := low ys.length ⟨ys, ty, (all z out).1, rfl⟩
  omega

/-- The reduced cores both cost at least c. On the active face they
    appear on the nonfinal and final high addresses respectively.
    The witness x can use any earlier high address with a one. -/
theorem altered {P : Wire α → Prop} {B : Wire β → Prop} {g v : Wire α}
    {h k c : Nat} {z : Wire β} {s : Dom (Dom α (h+1)) k → β}
    {x : Dom α (h+1)}
    (pins : ∀ w, B w → Has (inputs (inputs P (h+1)) k) [] (w ∘ s))
    (ng : ¬ K g) (nv : ¬ K v) (diff : g ≠ v)
    (cg : Lower P g c) (cv : Lower P v c)
    (face : atFull (z ∘ s) = blocks g v (h+1))
    (one : blocks g v (h+1) x = true)
    (zeros : neighbors x k (z ∘ s)) :
    Lower B z (c + (h+1) + k + 1) := by
  have base : Lower (inputs P (h+1)) (blocks g v (h+1)) (c + (h+1) + 1) :=
    fun _ made => equalBudget ng nv diff cg cv made
  have core := (pathLower (blocksVar ng v h) base (selectedPath face one zeros)).2
  rw [show c + (h+1) + k + 1 = c + (h+1) + 1 + k by omega]
  exact projectCost pins core

#print axioms selectedPath
#print axioms projectCost
#print axioms altered

end ActiveCore
