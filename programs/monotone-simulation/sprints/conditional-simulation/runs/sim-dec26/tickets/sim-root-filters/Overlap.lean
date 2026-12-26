import Std

namespace Overlap

/- A fixed list of slots. Unused slots are initially absent. -/
variable {I X : Type}

def step (index : X → I) (edge : X → X → Prop)
    (alive : X → Prop) (x : X) : Prop :=
  alive x ∧ ∀ i, ∃ y, index y = i ∧ alive y ∧ edge x y

def live (index : X → I) (edge : X → X → Prop) (first : X → Prop) :
    Nat → X → Prop
  | 0 => first
  | k+1 => step index edge (live index edge first k)

theorem descending (index : X → I) (edge : X → X → Prop)
    (first : X → Prop) (k : Nat) (x : X) :
    live index edge first (k+1) x → live index edge first k x := by
  rw [live]
  exact And.left

theorem survives (index : X → I) (edge : X → X → Prop)
    (first keep : X → Prop) (valid : ∀ x, keep x → first x)
    (closed : ∀ x, keep x → ∀ i, ∃ y, index y = i ∧ keep y ∧ edge x y)
    (k : Nat) (x : X) (ok : keep x) : live index edge first k x := by
  induction k generalizing x with
  | zero => exact valid _ ok
  | succ n ih =>
    rw [live]
    refine ⟨ih x ok, ?_⟩
    intro i
    obtain ⟨y, eq, ky, e⟩ := closed x ok i
    exact ⟨y, eq, ih y ky, e⟩

theorem witness (index : X → I) (edge : X → X → Prop)
    (first : X → Prop) (chosen : I → X) (idx : ∀ i, index (chosen i) = i)
    (valid : ∀ i, first (chosen i)) (compat : ∀ i j, edge (chosen i) (chosen j))
    (k : Nat) (i : I) : live index edge first k (chosen i) := by
  induction k generalizing i with
  | zero => exact valid _
  | succ n ih =>
    rw [live]
    exact ⟨ih i, fun j => ⟨chosen j, idx j, ih j, compat i j⟩⟩

theorem fixed (index : X → I) (edge : X → X → Prop)
    (first : X → Prop) (k : Nat)
    (stable : ∀ x, live index edge first k x → live index edge first (k+1) x)
    (x : X) (hx : live index edge first k x) (i : I) :
    ∃ y, index y = i ∧ live index edge first k y ∧ edge x y := by
  have next := stable x hx
  rw [live] at next
  exact next.2 i

theorem smallGuard {W : Type} (h : W → Prop) (le : W → W → Prop)
    (mono : ∀ a b, le a b → h a → h b)
    (possible : W → Prop) (trueWord : ∀ v, possible v → h v)
    (high : W) (loses : ¬h high) (large : Prop)
    (pass : large ∨ ∃ v, possible v ∧ le v high) : large := by
  rcases pass with done | ⟨v, ok, sub⟩
  · exact done
  · exact (loses (mono v high sub (trueWord v ok))).elim

theorem exactSign {W : Type} (inSlot bit : W → Prop) (w : W)
    (occ : inSlot w) (single : ∀ v, inSlot v → v = w) :
    (∃ v, inSlot v ∧ bit v) ↔ bit w := by
  constructor
  · rintro ⟨v, h, ok⟩
    rwa [single v h] at ok
  · exact fun ok => ⟨w, occ, ok⟩

#print axioms descending
#print axioms survives
#print axioms witness
#print axioms fixed
#print axioms smallGuard
#print axioms exactSign
end Overlap
