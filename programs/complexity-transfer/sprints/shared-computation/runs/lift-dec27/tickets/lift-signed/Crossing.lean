import Std

/-! The directed crossing obstruction for the rank calculation in paths.md.
A path uses horizontal positions in Z, increasing by zero or one at each time.
The two sets need agree only by inclusion inside the finite triangle. -/
namespace PyramidCrossing

def Steps (h : Nat) (f : Nat → Int) : Prop :=
  ∀ t, t < h → f t ≤ f (t+1) ∧ f (t+1) ≤ f t + 1

def Live (h : Nat) (s : Nat → Int → Prop) (f : Nat → Int) : Prop :=
  f 0 = 0 ∧ Steps h f ∧ ∀ t, t ≤ h → s t (f t)

theorem inside {h : Nat} {p : Nat → Int} (p0 : p 0 = 0) (hp : Steps h p)
    (t : Nat) (ht : t ≤ h) : 0 ≤ p t ∧ p t ≤ (t : Int) := by
  induction t with
  | zero => simp [p0]
  | succ t ih =>
    have := hp t ht
    have := ih (by omega)
    omega

/-- A rightward crossing need not start inside the triangle. Only the
positive-time sites in the triangle have to belong to the smaller set. -/
theorem obstruct {h : Nat} {s d : Nat → Int → Prop} {p q : Nat → Int}
    (sub : ∀ t x, t ≤ h → 0 ≤ x → x ≤ (t : Int) → d t x → s t x)
    (live : Live h s p) (unique : ∀ f, Live h s f → f h = p h)
    (start : q 0 ≤ 0) (walk : Steps h q)
    (opens : ∀ t, 0 < t → t ≤ h → 0 ≤ q t → q t ≤ (t : Int) → d t (q t)) :
    q h ≤ p h := by
  obtain ⟨base, steps, occ⟩ := live
  let r := fun t => max (p t) (q t)
  have init : r 0 = 0 := by dsimp [r]; omega
  have moves : Steps h r := by
    intro t ht
    obtain ⟨_, _⟩ := steps t ht
    obtain ⟨_, _⟩ := walk t ht
    dsimp [r]
    omega
  have fired : Live h s r := by
    refine ⟨init, moves, ?_⟩
    intro t ht
    by_cases eq : r t = p t
    · rw [eq]
      exact occ t ht
    have pos : 0 < t := by
      apply Nat.pos_of_ne_zero
      intro hzero
      have : t = 0 := hzero
      subst t
      exact eq (init.trans base.symm)
    have qr : r t = q t := by unfold r at eq ⊢; omega
    obtain ⟨lo, hi⟩ := inside init moves t ht
    apply sub t (r t) ht lo hi
    rw [qr] at lo hi ⊢
    exact opens t pos ht lo hi
  have eq := unique r fired
  unfold r at eq
  omega

#print axioms inside
#print axioms obstruct
end PyramidCrossing
