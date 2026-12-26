import Std

/- Valid enabled declarations of path.md. A label denotes the wire named
   by a valid identifier. Invalid codes and invalid pairs cannot declare a
   wire. Distinct child occurrences can carry independent derivations. -/
namespace Tags

inductive Rule (α : Type) where
  | leaf
  | both (x y : α)
  | either (x y : α)

structure Network (α : Type) where
  rule : α → Rule α
  depth : α → Nat
  value : α → Prop
  sem : ∀ g, match rule g with
    | .leaf => depth g = 0
    | .both x y => depth g = max (depth x) (depth y) + 1 ∧
        (value g ↔ value x ∧ value y)
    | .either x y => depth g = max (depth x) (depth y) + 1 ∧
        (value g ↔ value x ∨ value y)

variable {α : Type} (P : Network α)

inductive Decl : Nat → α → Prop where
  | input {g l} : P.rule g = .leaf → P.value g → Decl l g
  | both {g x y l} : P.rule g = .both x y → P.depth g ≤ l+1 →
      Decl l x → Decl l y → Decl (l+1) g
  | left {g x y l} : P.rule g = .either x y → P.depth g ≤ l+1 →
      Decl l x → Decl l x → Decl (l+1) g
  | right {g x y l} : P.rule g = .either x y → P.depth g ≤ l+1 →
      Decl l y → Decl l y → Decl (l+1) g

theorem sound {l g} (h : Decl P l g) : P.depth g ≤ l ∧ P.value g := by
  induction h with
  | @input g l rule val =>
    have sem := P.sem g
    simp [rule] at sem
    exact ⟨by omega, val⟩
  | @both g x y l rule depth _ _ hx hy =>
    have sem := P.sem g
    simp only [rule] at sem
    exact ⟨depth, sem.2.mpr ⟨hx.2, hy.2⟩⟩
  | @left g x y l rule depth _ _ hx _ =>
    have sem := P.sem g
    simp only [rule] at sem
    exact ⟨depth, sem.2.mpr (Or.inl hx.2)⟩
  | @right g x y l rule depth _ _ hy _ =>
    have sem := P.sem g
    simp only [rule] at sem
    exact ⟨depth, sem.2.mpr (Or.inr hy.2)⟩

theorem complete (l g) (hd : P.depth g ≤ l) (hv : P.value g) : Decl P l g := by
  induction l generalizing g with
  | zero =>
    have sem := P.sem g
    cases rule : P.rule g with
    | leaf => exact .input rule hv
    | both x y | either x y => simp only [rule] at sem; omega
  | succ l ih =>
    have sem := P.sem g
    cases rule : P.rule g with
    | leaf => exact .input rule hv
    | both x y =>
      simp only [rule] at sem
      obtain ⟨hx, hy⟩ := sem.2.mp hv
      exact .both rule hd (ih x (by omega) hx) (ih y (by omega) hy)
    | either x y =>
      simp only [rule] at sem
      rcases sem.2.mp hv with hx | hy
      · have dx := ih x (by omega) hx
        exact .left rule hd dx dx
      · have dy := ih y (by omega) hy
        exact .right rule hd dy dy

theorem active_iff (l g) : Decl P l g ↔ P.depth g ≤ l ∧ P.value g :=
  ⟨sound P, fun h => complete P l g h.1 h.2⟩

#print axioms active_iff
end Tags
