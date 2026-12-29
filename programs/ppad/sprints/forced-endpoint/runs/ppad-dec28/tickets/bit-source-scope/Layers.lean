import Std

/- Depth j is present if j < limit. A limit of zero denotes the empty prefix.
   Wires outside the prefix may have arbitrary junk values. -/
namespace ReciprocalLayers

structure Network (I : Type) where
  depth : I → Nat
  rule : I → (I → Bool) → Bool
  ordered : ∀ i, depth i ≠ 0 → ∀ x y,
    (∀ k, depth k < depth i → x k = y k) → rule i x = rule i y

variable {I : Type} (N : Network I)
abbrev Word (I : Type) := I → Bool

def Writes (u v : Word I) (limit : Nat) : Prop :=
  ∀ i, N.depth i < limit → N.depth i ≠ 0 → v i = N.rule i u

def Agrees (u t : Word I) (limit : Nat) : Prop :=
  ∀ i, N.depth i < limit → u i = t i

def Inputs (u t : Word I) (limit : Nat) : Prop :=
  ∀ i, N.depth i < limit → N.depth i = 0 → u i = t i

/-- Two simultaneous refreshes. Every parent is available on the
    other side even if one side has one additional depth. -/
theorem both (u v t : Word I) (a b : Nat)
    (ab : a ≤ b+1) (ba : b ≤ a+1)
    (gu : Writes N v u a) (gv : Writes N u v b)
    (iu : Inputs N u t a) (iv : Inputs N v t b)
    (trace : ∀ i, N.depth i ≠ 0 → t i = N.rule i t) :
    Agrees N u t a ∧ Agrees N v t b := by
  have step (d : Nat) : ∀ i, N.depth i = d →
      (N.depth i < a → u i = t i) ∧ (N.depth i < b → v i = t i) := by
    induction d using Nat.strongRecOn with
    | ind d ih =>
      intro i eq
      by_cases hz : N.depth i = 0
      · exact ⟨fun p => iu i p hz, fun p => iv i p hz⟩
      constructor
      · intro lo
        rw [gu i lo hz, trace i hz]
        apply N.ordered i hz
        intro k hk
        exact (ih (N.depth k) (by omega) k rfl).2 (by omega)
      · intro lo
        rw [gv i lo hz, trace i hz]
        apply N.ordered i hz
        intro k hk
        exact (ih (N.depth k) (by omega) k rfl).1 (by omega)
  exact ⟨fun i => (step _ i rfl).1, fun i => (step _ i rfl).2⟩

/-- One mask passed the entire word unchanged, the reverse refreshed it. -/
theorem pass (u v t : Word I) (a : Nat)
    (copied : u = v) (refresh : Writes N u v a)
    (init : Inputs N u t a)
    (trace : ∀ i, N.depth i ≠ 0 → t i = N.rule i t) : Agrees N v t a := by
  subst v
  exact (both N u u t a a (by omega) (by omega) refresh refresh init init trace).1

/-- The two input supplies at the join might refer to corrupt output gates.
    They fix the edge only AFTER reciprocal refreshes force honest traces.
    read evaluates the input coordinates. Fout and Gout read the designated
    wires, including unshifting. Their correctness on actual traces is assumed. -/
theorem join {A : Type} (read Fout Gout : Word I → A) (F G : A → A)
    (eval : A → Word I)
    (trace : ∀ x i, N.depth i ≠ 0 → eval x i = N.rule i (eval x))
    (fo : ∀ x, Fout (eval x) = F x) (go : ∀ y, Gout (eval y) = G y)
    (m : Nat) (size : ∀ i, N.depth i < m)
    (x y x' y' : Word I)
    (copyX : Inputs N x' (eval (read x)) m)
    (copyY : Inputs N y (eval (read y')) m)
    (selfX : Inputs N x (eval (read x)) m)
    (selfY : Inputs N y' (eval (read y')) m)
    (sx : Writes N x x' m) (sy : Writes N y y' m)
    (px : Writes N x' x m) (py : Writes N y' y m)
    (next : read y' = Fout x) (prev : read x = Gout y') :
    read y' = F (read x) ∧ read x = G (read y') := by
  have hx : x = eval (read x) :=
    funext fun i => (both N x x' _ m m (by omega) (by omega) px sx selfX copyX
      (trace _)).1 i (size i)
  have hy : y' = eval (read y') :=
    funext fun i => (both N y' y _ m m (by omega) (by omega) sy py selfY copyY
      (trace _)).1 i (size i)
  exact ⟨next.trans ((congrArg Fout hx).trans (fo _)),
    prev.trans ((congrArg Gout hy).trans (go _))⟩

#print axioms both
#print axioms pass
#print axioms join
end ReciprocalLayers
