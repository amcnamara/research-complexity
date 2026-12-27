import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Local separation and the reduction to two prescribed indices. -/
namespace CommonBox

variable {X I C : Type*}

/-- A threshold on the common fine count, restricted by a coarse test
for a single group. A minimum exists on any nonempty group. -/
theorem masked (dist : X → X → ℝ)
    (tri : ∀ x y z, dist x z ≤ dist x y + dist y z)
    (p : X) (u : ℝ) (group lose pass : X → Prop) (N : X → ℕ)
    (near : ∀ y, group y → dist y p ≤ 4*u)
    (accept : ∀ y, group y → pass y)
    (reject : ∀ z, lose z → 4*128*u < dist p z → ¬pass z)
    (fine : ∀ y z, group y → lose z → dist y z ≤ 4*(128+1)*u → N z < N y)
    (nonempty : ∃ y, group y) :
    ∃ k : ℕ, (∀ y, group y → pass y ∧ k ≤ N y) ∧
      (∀ z, lose z → ¬(pass z ∧ k ≤ N z)) := by
  classical
  let value (n : ℕ) := ∃ y, group y ∧ N y = n
  obtain ⟨v, hv⟩ := nonempty
  have ex : ∃ n, value n := ⟨_, v, hv, rfl⟩
  refine ⟨Nat.find ex, ?_, ?_⟩
  · exact fun y h => ⟨accept y h, Nat.find_min' ex ⟨y, h, rfl⟩⟩
  · rintro z hz ⟨ok, le⟩
    have close : dist p z ≤ 4*128*u := le_of_not_gt (fun h => reject z hz h ok)
    obtain ⟨y, hy, eq⟩ := Nat.find_spec ex
    have bad := fine y z hy hz (by linarith [tri y p z, near y hy])
    rw [eq] at bad
    exact Nat.not_lt.mpr le bad

/-- A directed edge has a single chosen noneligible index. -/
structure Coloring (X I C : Type*) where
  edge : X → X → I → Prop
  color : X → C
  unique : ∀ x y i j, edge x y i → edge x y j → i = j

namespace Coloring

variable (G : Coloring X I C)

def good (x : X) : Prop :=
  ∀ y z i j, G.edge x y i → G.edge x z j → G.color y = G.color z → y = z

noncomputable def slot (x : X) (c : C) : Option I := by
  classical
  exact if h : ∃ i, ∃ y, G.edge x y i ∧ G.color y = c then some h.choose else none

theorem captures {x y : X} {i : I} (hx : G.good x) (he : G.edge x y i) :
    G.slot x (G.color y) = some i := by
  classical
  unfold slot
  have h : ∃ j, ∃ z, G.edge x z j ∧ G.color z = G.color y := ⟨i, y, he, rfl⟩
  rw [dif_pos h]
  obtain ⟨z, hz, hc⟩ := h.choose_spec
  have eq := hx z y _ _ hz he hc
  subst z
  exact congrArg some (G.unique _ _ _ _ hz he)

def member (x : X) (a b : C) (i : Option I) : Prop :=
  G.good x ∧ G.color x = a ∧ G.slot x b = i

/-- The only indices needed on one product of groups are the two
incoming slot parameters. None denotes absence of an outgoing edge. -/
theorem twoIndices (fails : X → X → I → Prop) {x y : X} {a b : C}
    {i j : Option I} (hx : G.member x a b i) (hy : G.member y b a j)
    (witness : (∃ k, fails x y k) →
      ∃ k, fails x y k ∧ (G.edge x y k ∨ G.edge y x k)) :
    (∃ k, fails x y k) → ∃ k, fails x y k ∧ (i = some k ∨ j = some k) := by
  intro h
  obtain ⟨k, hk, he⟩ := witness h
  refine ⟨k, hk, ?_⟩
  rcases he with h₁ | h₂
  · left
    rw [← hx.2.2, ← hy.2.1]
    exact G.captures hx.1 h₁
  · right
    rw [← hy.2.2, ← hx.2.1]
    exact G.captures hy.1 h₂

/-- The OR/AND inside a color pair comes before the OR/AND across colors.
No fixed slot for a point is assumed as the opposite color varies. -/
def joined (test : C → C → Option I → Option I → X → Prop) (x : X) : Prop :=
  ∃ a, ∀ b, ∃ i, ∀ j, test a b i j x

theorem assembly (win : X → Prop) (test : C → C → Option I → Option I → X → Prop)
    (yes : ∀ a b i j x, win x → G.member x a b i → test a b i j x)
    (no : ∀ a b i j y, ¬win y → G.member y b a j → ¬test a b i j y)
    (x : X) (hx : G.good x) :
    joined test x ↔ win x := by
  constructor
  · rintro ⟨a, all⟩
    by_contra lose
    obtain ⟨i, h⟩ := all (G.color x)
    exact no a _ i (G.slot x a) x lose ⟨hx, rfl, rfl⟩ (h _)
  · intro h
    exact ⟨G.color x, fun b => ⟨G.slot x b, fun j => yes _ b _ j x h ⟨hx, rfl, rfl⟩⟩⟩

end Coloring

/-- Once a correction has taken effect, subsequent one-sided gates
preserve the repaired label regardless of unspecified outputs. -/
theorem repair (label old force kill : Prop)
    (safeOR : force → label) (safeAND : label → kill)
    (covered : (old ↔ label) ∨ force ∨ ¬kill) :
    ((old ∨ force) ∧ kill ↔ label) := by
  constructor
  · rintro ⟨ho | hf, hk⟩
    · exact covered.elim (fun h => h.mp ho) (fun rest => rest.elim safeOR (fun h => (h hk).elim))
    · exact safeOR hf
  · intro hl
    refine ⟨?_, safeAND hl⟩
    rcases covered with h | h | h
    · exact Or.inl (h.mpr hl)
    · exact Or.inr h
    · exact False.elim (h (safeAND hl))

#print axioms masked
#print axioms Coloring.captures
#print axioms Coloring.twoIndices
#print axioms Coloring.assembly
#print axioms repair

end CommonBox
