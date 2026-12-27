import Std

/-! Exact Boolean face interpolation for Theorem 11.
A bounded subcube derivation is the finite unfolding of a binary covering DAG.
We never transfer a *size* estimate through this unfolding. -/

namespace LiftFace

def Word (A : Type) : Nat → Type
  | 0 => Unit
  | n + 1 => A × Word A n

abbrev Bits := Word Bool
abbrev Cube := Word (Option Bool)

def top : (n : Nat) → Cube n
  | 0 => ()
  | n + 1 => (none, top n)

def width : (n : Nat) → Cube n → Nat
  | 0, _ => 0
  | n + 1, p => (if p.1.isSome then 1 else 0) + width n p.2

def holds : (n : Nat) → Cube n → Bits n → Prop
  | 0, _, _ => True
  | n + 1, p, x => (p.1 = none ∨ p.1 = some x.1) ∧ holds n p.2 x.2

variable {Z : Type} {n k : Nat}
abbrev Rel (n : Nat) (Z : Type) := Bits n → Z → Prop

inductive Deriv (R : Rel n Z) (k : Nat) : Cube n → Prop
  | leaf (p : Cube n) (z : Z) (cost : width n p ≤ k)
      (valid : ∀ x, holds n p x → R x z) : Deriv R k p
  | cover (p q r : Cube n) (cost : width n p ≤ k)
      (covers : ∀ x, holds n p x → holds n q x ∨ holds n r x)
      (left : Deriv R k q) (right : Deriv R k r) : Deriv R k p

abbrev Fits (R : Rel n Z) (k : Nat) := Deriv R k (top n)

def child (R : Rel (n+1) Z) (b : Bool) : Rel n Z := fun x => R (b, x)

def push (b : Bool) (p : Cube n) : Cube (n+1) := (some b, p)

theorem graft {R : Rel (n+1) Z} {b : Bool} {p : Cube n}
    (h : Deriv (child R b) k p) : Deriv R (k+1) (push b p) := by
  induction h with
  | leaf p z cost valid =>
    refine .leaf _ z (by simpa [width, push, Nat.add_comm] using Nat.succ_le_succ cost) ?_
    rintro ⟨a, x⟩ hx
    simp [holds, push] at hx
    rw [← hx.1]
    exact valid x hx.2
  | cover p q r cost covers _ _ ihq ihr =>
    refine .cover _ _ _ (by simpa [width, push, Nat.add_comm] using Nat.succ_le_succ cost) ?_ ihq ihr
    rintro ⟨a, x⟩ hx
    simp [holds, push] at hx ⊢
    exact (covers x hx.2).imp (And.intro hx.1) (And.intro hx.1)

theorem join {R : Rel (n+1) Z} (l : Fits (child R false) k)
    (r : Fits (child R true) k) : Fits R (k+1) := by
  have zero (i : Nat) : width i (top i) = 0 := by
    induction i with
    | zero => rfl
    | succ j ih => simp [width, top, ih]
  refine .cover _ _ _ (by rw [zero]; omega) ?_ (graft l) (graft r)
  rintro ⟨a, x⟩ hx
  cases a <;> simp_all [holds, push, top]

/-- The two parties choose their own extensions locally. -/
def read (m : Nat) : (n : Nat) → Word (Fin m) n → Word (Fin m → Bool) n → Bits n
  | 0, _, _ => ()
  | n + 1, a, b => (b.1 a.1, read m n a.2 b.2)

def Embeds (m : Nat) {q : Nat} (S : Rel q Z) (R : Rel n Z) : Prop :=
  ∃ (f : Word (Fin m) q → Word (Fin m) n)
    (g : Word (Fin m → Bool) q → Word (Fin m → Bool) n),
    ∀ a b z, R (read m n (f a) (g b)) z ↔ S (read m q a b) z

theorem interpolate (m : Nat) (hm : 0 < m) (R : Rel n Z) (total : ∀ x, ∃ z, R x z)
    (hard : ¬ Fits R k) :
    ∃ q ≤ n, ∃ S : Rel q Z, (∀ x, ∃ z, S x z) ∧
      Fits S (k+1) ∧ ¬ Fits S k ∧ Embeds m S R := by
  induction n with
  | zero =>
    obtain ⟨z, hz⟩ := total ()
    exact (hard (.leaf _ z (Nat.zero_le _) (by rintro ⟨⟩ _; exact hz))).elim
  | succ n ih =>
    by_cases h : Fits R (k+1)
    · exact ⟨_, Nat.le_refl _, R, total, h, hard, id, id, fun _ _ _ => Iff.rfl⟩
    have bad : ∃ c, ¬ Fits (child R c) k := by
      by_cases l : Fits (child R false) k
      · exact ⟨true, fun r => h (join l r)⟩
      · exact ⟨false, l⟩
    obtain ⟨c, hc⟩ := bad
    obtain ⟨q, hq, S, ts, hs, ns, f, g, eq⟩ :=
      ih (child R c) (fun x => total (c, x)) hc
    refine ⟨q, by omega, S, ts, hs, ns, fun a => (⟨0, hm⟩, f a),
      fun b => (fun _ => c, g b), ?_⟩
    exact fun a b z => eq a b z

#print axioms interpolate
end LiftFace
