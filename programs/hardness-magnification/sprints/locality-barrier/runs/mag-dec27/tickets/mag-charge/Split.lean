import Mathlib.Algebra.Group.Defs
import Mathlib.Logic.Basic

/-! Expose an affine form from a flat on which a Boolean function is constant.
    B stands for kernel generators and U for the ambient basis. -/
namespace Charge.Split

variable {X : Type} [AddCommMonoid X]

def delta (v : X) (f : X → Bool) (x : X) : Bool := xor (f x) (f (x + v))

def constant (f : X → Bool) : Prop := ∀ x y, f x = f y

def low : ℕ → (X → Bool) → Prop
  | 0, f => constant f
  | d+1, f => ∀ v, low d (delta v f)

def chain : List X → (X → Bool) → X → Bool
  | [], f => f
  | v :: vs, f => chain vs (delta v f)

def flat (K : X → Prop) (f : X → Bool) : Prop :=
  ∃ z, ∀ x, K x → f (z + x) = f z

def invariant (B : X → Prop) (f : X → Bool) : Prop :=
  ∀ v, B v → ∀ x, f (x + v) = f x

theorem expose (K B U : X → Prop) (closed : ∀ x v, K x → B v → K (x + v))
    (sub : ∀ v, B v → K v) (d : ℕ) (f : X → Bool)
    (hd : low d f) (nc : ¬ constant f) (start : flat K f ∨ invariant B f) :
    ∃ vs : List X, vs.length < d ∧ (∀ v ∈ vs, B v ∨ U v) ∧
      ¬ constant (chain vs f) ∧ invariant B (chain vs f) ∧
      ∀ v, U v → constant (delta v (chain vs f)) := by
  classical
  induction d generalizing f with
  | zero => exact (nc hd).elim
  | succ d ih =>
    have step (v : X) (allowed : B v ∨ U v) (good : ¬ constant (delta v f))
        (keep : flat K (delta v f) ∨ invariant B (delta v f)) :
        ∃ vs : List X, vs.length < d+1 ∧ (∀ u ∈ vs, B u ∨ U u) ∧
          ¬ constant (chain vs f) ∧ invariant B (chain vs f) ∧
          ∀ u, U u → constant (delta u (chain vs f)) := by
      obtain ⟨vs, len, mem, rest⟩ := ih _ (hd v) good keep
      refine ⟨v :: vs, Nat.succ_lt_succ len, ?_, rest⟩
      intro u hu
      rcases List.mem_cons.mp hu with rfl | h
      · exact allowed
      · exact mem u h
    by_cases inv : invariant B f
    · by_cases done : ∀ v, U v → constant (delta v f)
      · exact ⟨[], Nat.zero_lt_succ _, by simp, nc, inv, done⟩
      obtain ⟨v, h⟩ := not_forall.mp done
      obtain ⟨hv, good⟩ := Classical.not_imp.mp h
      refine step v (.inr hv) good (.inr ?_)
      intro u hu x
      unfold delta
      rw [inv u hu x, add_assoc x u v, add_comm u v, ← add_assoc x v u, inv u hu (x + v)]
    · obtain ⟨z, hz⟩ := start.resolve_right inv
      unfold invariant at inv
      obtain ⟨v, h⟩ := not_forall.mp inv
      obtain ⟨hv, h⟩ := Classical.not_imp.mp h
      obtain ⟨x, neq⟩ := not_forall.mp h
      have atZ : delta v f z = false := by simp [delta, hz v (sub v hv)]
      refine step v (.inl hv) ?_ (.inl ⟨z, ?_⟩)
      · intro c
        have hz' := (c x z).trans atZ
        unfold delta at hz'
        cases a : f x <;> cases b : f (x + v) <;> simp_all
      · intro y hy
        rw [atZ]
        unfold delta
        rw [add_assoc, hz _ hy, hz _ (closed y v hy hv)]
        simp

#print axioms expose
end Charge.Split

namespace Charge.Split
variable {X : Type} [AddCommMonoid X]

/-- All k-fold differences in the indicated directions vanish. -/
def vanishes (B : X → Prop) : ℕ → (X → Bool) → Prop
  | 0, f => ∀ x, f x = false
  | d+1, f => ∀ v, B v → vanishes B d (delta v f)

private theorem narrow (U B : X → Prop) (sub : ∀ v, B v → U v)
    (d : ℕ) (f : X → Bool) (h : vanishes U d f) : vanishes B d f := by
  induction d generalizing f with
  | zero => exact h
  | succ d ih => exact fun v hv => ih _ (h v (sub v hv))

private theorem swap (u v : X) (f : X → Bool) :
    delta u (delta v f) = delta v (delta u f) := by
  funext x
  unfold delta
  rw [add_assoc x u v, add_comm u v, ← add_assoc x v u]
  cases f x <;> cases f (x + v) <;> cases f (x + u) <;> cases f (x + v + u) <;> rfl

/-- If the top differences are nonzero on U but vanish on B, retain one
    nonzero slot that annihilates B. U can contain both bases. -/
theorem topSplit (U B : X → Prop) (sub : ∀ v, B v → U v)
    (k : ℕ) (f : X → Bool)
    (visible : ¬ vanishes U (k+1) f) (hidden : vanishes B (k+1) f) :
    ∃ vs : List X, vs.length = k ∧ (∀ v ∈ vs, U v) ∧
      ¬ vanishes U 1 (chain vs f) ∧ vanishes B 1 (chain vs f) := by
  classical
  induction k generalizing f with
  | zero => exact ⟨[], rfl, by simp, visible, hidden⟩
  | succ k ih =>
    have step : ∃ v, U v ∧ ¬ vanishes U (k+1) (delta v f) ∧
        vanishes B (k+1) (delta v f) := by
      by_cases hb : ∀ v, B v → vanishes U (k+1) (delta v f)
      · rw [vanishes] at visible
        obtain ⟨v, h⟩ := not_forall.mp visible
        obtain ⟨hv, live⟩ := Classical.not_imp.mp h
        refine ⟨v, hv, live, ?_⟩
        intro w hw
        rw [swap]
        exact narrow U B sub k _ (hb w hw v hv)
      · obtain ⟨v, h⟩ := not_forall.mp hb
        obtain ⟨hv, live⟩ := Classical.not_imp.mp h
        exact ⟨v, sub v hv, live, hidden v hv⟩
    obtain ⟨v, hv, live, drop⟩ := step
    obtain ⟨vs, len, mem, rest⟩ := ih _ live drop
    refine ⟨v :: vs, by simp [len], ?_, rest⟩
    intro u hu
    rcases List.mem_cons.mp hu with rfl | h
    · exact hv
    · exact mem u h

#print axioms topSplit
end Charge.Split
