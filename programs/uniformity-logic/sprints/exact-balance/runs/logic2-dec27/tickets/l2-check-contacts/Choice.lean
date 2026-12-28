import Std

/- Eligible occurrences in one type. A directed conflict may join more than
   consecutive starts. A rank certifies acyclicity and is never input data. -/
namespace Contacts

variable {V : Type}

def rule (before : V → V → Prop) (chosen : V → Prop) : Prop :=
  ∀ x, chosen x ↔ ∀ y, before y x → ¬ chosen y

def iterate (before : V → V → Prop) : Nat → V → Prop
  | 0, _ => False
  | n+1, x => ∀ y, before y x → ¬ iterate before n y

def select (before : V → V → Prop) (height : V → Nat) (x : V) :=
  iterate before (height x + 1) x

theorem stable (before : V → V → Prop) (height : V → Nat)
    (down : ∀ {y x}, before y x → height y < height x)
    (n : Nat) (x : V) (m : Nat) (hn : height x < n) (hm : height x < m) :
    iterate before n x ↔ iterate before m x := by
  induction n generalizing x m with
  | zero => omega
  | succ n ih =>
    cases m with
    | zero => omega
    | succ m =>
      simp only [iterate]
      constructor
      · intro h y e hy
        have hyx := down e
        exact h y e ((ih y m (by omega) (by omega)).mpr hy)
      · intro h y e hy
        have hyx := down e
        exact h y e ((ih y m (by omega) (by omega)).mp hy)

theorem valid (before : V → V → Prop) (height : V → Nat)
    (down : ∀ {y x}, before y x → height y < height x) :
    rule before (select before height) := by
  intro x
  unfold select
  rw [iterate]
  constructor
  · intro h y e hy
    exact h y e ((stable before height down _ y _ (down e) (by omega)).mpr hy)
  · intro h y e hy
    apply h y e
    exact (stable before height down _ y _ (down e) (by omega)).mp hy

theorem unique (before : V → V → Prop) (height : V → Nat)
    (down : ∀ {y x}, before y x → height y < height x)
    (chosen : V → Prop) (ok : rule before chosen) :
    ∀ x, chosen x ↔ select before height x := by
  have agree (n : Nat) (x : V) (enough : height x < n) :
      chosen x ↔ iterate before n x := by
    induction n generalizing x with
    | zero => omega
    | succ n ih =>
      rw [ok x, iterate]
      constructor
      · intro h y e hy
        have hlt := down e
        exact h y e ((ih y (by omega)).mpr hy)
      · intro h y e hy
        have hlt := down e
        exact h y e ((ih y (by omega)).mp hy)
  intro x
  exact agree _ x (Nat.lt_succ_self _)

-- Even without acyclicity, each accepted choice covers and has no clash.
theorem independent {before : V → V → Prop} {chosen : V → Prop}
    (ok : rule before chosen) {x y : V} (both : chosen x ∧ chosen y) :
    ¬ (before x y ∨ before y x) := by
  rintro (e | e)
  · exact (ok y).mp both.2 x e both.1
  · exact (ok x).mp both.1 y e both.2

theorem cover {before : V → V → Prop} {chosen : V → Prop}
    (ok : rule before chosen) (x : V) :
    chosen x ∨ ∃ y, before y x ∧ chosen y := by
  apply Classical.or_iff_not_imp_left.mpr
  intro h
  apply Classical.byContradiction
  intro no
  exact h ((ok x).mpr (fun y e hy => no ⟨y, e, hy⟩))

#print axioms stable
#print axioms valid
#print axioms unique
#print axioms independent
#print axioms cover
end Contacts
