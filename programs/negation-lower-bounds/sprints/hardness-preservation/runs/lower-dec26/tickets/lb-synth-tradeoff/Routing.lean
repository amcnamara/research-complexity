import Std

/-!
A selected family of disjoint paths. Inputs are numbered by their assigned
output, with the numbering chosen separately for each anchor. Arc slots use
one of three values. None represents the inactive option.
-/
namespace Anchor

variable {V I : Type}

inductive Trace (used : V → V → Prop) (u : V) : V → Prop
  | base : Trace used u u
  | step {v w} : Trace used u v → used v w → Trace used u w

structure Wires (V I : Type) where
  src : I → V
  dst : I → V
  used : V → V → Prop
  owner : V → Option I
  start : ∀ i, owner (src i) = some i
  linked : ∀ i, Trace used (src i) (dst i)
  disjoint : ∀ u v, used u v → owner u = owner v

def compatible (b d : Bool) (on : Prop) (a : Option Bool) : Prop :=
  (on ↔ a ≠ none) ∧ ∀ t, a = some t → b = t ∧ d = t

theorem arc (b d : Bool) (on : Prop) :
    (∃ a, compatible b d on a) ↔ (on → b = d) := by
  constructor
  · rintro ⟨a, h, val⟩ active
    cases a with
    | none => exact False.elim ((h.mp active) rfl)
    | some t =>
      obtain ⟨l, r⟩ := val t rfl
      exact l.trans r.symm
  · intro eq
    by_cases act : on
    · exact ⟨some b, by simp [compatible, act, eq act]⟩
    · exact ⟨none, by simp [compatible, act]⟩

theorem along {u v : V} {used : V → V → Prop} {α : Type}
    (f : V → α) (eq : ∀ a b, used a b → f a = f b) (path : Trace used u v) :
    f u = f v := by
  induction path with
  | base => rfl
  | step _ h ih => exact ih.trans (eq _ _ h)

def display (w : Wires V I) (x y : I → Bool) : Prop :=
  ∃ f : V → Bool, (∀ i, f (w.src i) = x i) ∧ (∀ i, f (w.dst i) = y i) ∧
    ∀ a b, ∃ z, compatible (f a) (f b) (w.used a b) z

/-- Inactive pairs impose no equality, so only actual network arcs need slots. -/
theorem route (w : Wires V I) (x y : I → Bool) : display w x y ↔ x = y := by
  constructor
  · rintro ⟨f, a, b, h⟩
    funext i
    rw [← a, ← b]
    exact along f (fun u v => (arc _ _ _).mp (h u v)) (w.linked i)
  · rintro rfl
    let bit : Option I → Bool := fun t => (t.map x).getD false
    refine ⟨fun u => bit (w.owner u), ?_, ?_, ?_⟩
    · intro i
      simp [w.start, bit]
    · intro i
      change bit (w.owner (w.dst i)) = x i
      rw [← along w.owner w.disjoint (w.linked i), w.start]
      rfl
    · intro u v
      exact (arc _ _ _).mpr fun h => congrArg bit (w.disjoint u v h)

/-- Each block can have different paths and its own labeling by outputs. -/
theorem projection {P : Type} (w : P → Wires V I)
    (g : (I → Bool) → Prop)
    (up : ∀ x y, (∀ i, x i = true → y i = true) → g x → g y)
    (X : P → I → Bool) (read : P → I → I → Prop)
    (diag : ∀ p i, read p i i ↔ X p i = true)
    (cross : ∀ p i j, i ≠ j → read p i j) :
    (∃ p x y, display (w p) x y ∧ g y ∧
      ∀ i j, x i = true → read p i j) ↔ ∃ p, g (X p) := by
  constructor
  · rintro ⟨p, x, y, d, gy, edges⟩
    obtain rfl := (route _ _ _).mp d
    exact ⟨p, up x _ (fun i hi => (diag p i).mp (edges i i hi)) gy⟩
  · rintro ⟨p, accepted⟩
    refine ⟨p, X p, X p, (route _ _ _).mpr rfl, accepted, ?_⟩
    intro i j hi
    by_cases h : i = j
    · subst j
      exact (diag p i).mpr hi
    · exact cross p i j h

theorem room {D J m v g E vertices : Nat} (size : m ≤ D)
    (data : 12 * (g * D) ≤ v) (small : 4096 * D ≤ v)
    (anchors : 8 * J ≤ v) (arcs : E ≤ 40 * D) (nodes : vertices ≤ 2*D + 2*E) :
    3 * (g * D) + 2*D + J + 2*vertices + 3*E + m ≤ v/2 := by
  omega

#print axioms arc
#print axioms along
#print axioms route
#print axioms projection
#print axioms room
end Anchor
