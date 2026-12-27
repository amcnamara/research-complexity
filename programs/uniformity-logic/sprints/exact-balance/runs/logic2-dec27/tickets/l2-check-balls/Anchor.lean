import Std

/-!
Two-sided replay of a closed trace. The token on a step includes its
departure and arrival port. Its two ends can also include decorations.
This proof deals with block traces, before interpreting vertex slots.
-/
namespace BallReplay

variable {V T : Type}

abbrev Word (T : Type) := List (T × T)

def back (w : Word T) : Word T := w.reverse.map Prod.swap

@[simp] theorem back_twice (w : Word T) : back (back w) = w := by
  simp [back, List.map_reverse, List.map_map, Function.comp_def]

@[simp] theorem back_len (w : Word T) : (back w).length = w.length := by
  simp [back]

inductive Run (E : V → T × T → V → Prop) : V → Word T → V → Prop
  | nil (x) : Run E x [] x
  | step {x y z a w} : E x a y → Run E y w z → Run E x (a :: w) z

structure Ports (E : V → T × T → V → Prop) : Prop where
  symm : ∀ {x y a}, E x a y → E y a.swap x
  det : ∀ {x y z a}, E x a y → E x a z → y = z

-- Ordinary deletion of adjacent inverse steps, in any order.
inductive Shrinks : Word T → Word T → Prop
  | same (w) : Shrinks w w
  | del (u v : Word T) (a : T × T) {w} :
      Shrinks (u ++ v) w → Shrinks (u ++ a :: a.swap :: v) w

variable {E N : V → T × T → V → Prop} {x y z : V} {u v w p core : Word T}

theorem Run.join (r : Run E x u y) (s : Run E y v z) : Run E x (u ++ v) z := by
  induction r with
  | nil => exact s
  | step e _ ih => exact .step e (ih s)

theorem Run.split (r : Run E x (u ++ v) z) : ∃ y, Run E x u y ∧ Run E y v z := by
  induction u generalizing x with
  | nil => exact ⟨x, .nil _, r⟩
  | cons a u ih =>
    cases r with
    | step e s =>
      obtain ⟨y, h, k⟩ := ih s
      exact ⟨y, .step e h, k⟩

theorem Run.flip (r : Run E x w y) (h : Ports E) : Run E y (back w) x := by
  induction r with
  | nil => exact .nil _
  | step e _ ih =>
    simp only [back, List.reverse_cons, List.map_append, List.map_cons, List.map_nil]
    exact ih.join (.step (h.symm e) (.nil _))

theorem Run.unique (r : Run E x w y) (s : Run E x w z) (h : Ports E) : y = z := by
  induction r with
  | nil => cases s; rfl
  | step e _ ih =>
    cases s with
    | step f t =>
      cases h.det e f
      exact ih t

theorem Run.shrink (r : Run E x u y) (h : Ports E) (c : Shrinks u v) : Run E x v y := by
  induction c with
  | same => exact r
  | del u v a _ ih =>
    obtain ⟨t, r₁, r₂⟩ := r.split
    cases r₂ with
    | step e s =>
      cases s with
      | step f t =>
        cases h.det (h.symm e) f
        exact ih (r₁.join t)

-- A cut in the surviving word lifts to some cut in the original word.
-- Each cancellation removed on the way back goes wholly on one side.
theorem Shrinks.cut (h : Shrinks w (u ++ v)) :
    ∃ a b, w = a ++ b ∧ Shrinks a u ∧ Shrinks b v := by
  generalize eq : u ++ v = t at h
  induction h generalizing u v with
  | same =>
    exact ⟨u, v, eq.symm, .same _, .same _⟩
  | del l r i _ ih =>
    obtain ⟨a, b, cut, hl, hr⟩ := ih eq
    rcases List.append_eq_append_iff.mp cut with ⟨m, rfl, rfl⟩ | ⟨m, rfl, rfl⟩
    · exact ⟨l ++ i :: i.swap :: m, b, by simp, .del l m i hl, hr⟩
    · exact ⟨a, m ++ i :: i.swap :: r, by simp, hl, .del m r i hr⟩

-- A bounded view at each block realizes the same traces in the old system,
-- possibly with different endpoints. It supplies no endpoint equalities.
def Replay (N E : V → T × T → V → Prop) (d : Nat) : Prop :=
  ∀ {x y w}, Run N x w y → w.length ≤ d → ∃ z, Run E x w z

theorem empty_returns (r : Run E x w y) (h : Ports E) (c : Shrinks w []) : x = y := by
  exact Run.unique (.nil _) (r.shrink h c) h

-- Split just BEFORE the first surviving step of the cyclic core. In the
-- new system the prefix u ends at z, the suffix v returns to x. The prefix
-- reduces to p, the suffix to the surviving loop followed by the reverse of p.
-- Only the loop itself has to traverse the same edges from z in the old system.
theorem anchor {d : Nat} (ho : Ports E) (hn : Ports N) (lift : Replay N E d)
    (left : Run N x u z) (right : Run N z v x) (bound : u.length + v.length ≤ d)
    (cu : Shrinks u p) (cv : Shrinks v (core ++ back p)) (fixed : Run E z core z) :
    ∃ b, Run E b u z ∧ Run E z v b ∧ Run E b (u ++ v) b := by
  obtain ⟨b, l⟩ := lift (left.flip hn) (by rw [back_len]; omega)
  obtain ⟨c, r⟩ := lift right (by omega)
  have oldLeft : Run E b u z := by simpa using l.flip ho
  have same : b = c :=
    (fixed.join ((oldLeft.shrink ho cu).flip ho)).unique (r.shrink ho cv) ho
  subst c
  exact ⟨b, oldLeft, r, oldLeft.join r⟩

-- No alignment with instruction boundaries is required. The only loop
-- that needs to lift at its *own* base is the middle word core.
theorem closed_replay {d : Nat} (ho : Ports E) (hn : Ports N) (lift : Replay N E d)
    (r : Run N x w x) (bound : w.length ≤ d)
    (red : Shrinks w (p ++ (core ++ back p)))
    (frozen : ∀ z, Run N z core z → Run E z core z) :
    ∃ b, Run E b w b := by
  obtain ⟨a, b, rfl, ca, cb⟩ := red.cut
  obtain ⟨z, l, t⟩ := r.split
  obtain ⟨q, loop, rev⟩ := (t.shrink hn cb).split
  have path : Run N x p q := by simpa using rev.flip hn
  have e : q = z := path.unique (l.shrink hn ca) hn
  subst q
  obtain ⟨u, _, _, h⟩ :=
    anchor ho hn lift l t (by simpa using bound) ca cb (frozen z loop)
  exact ⟨u, h⟩

#print axioms Run.shrink
#print axioms Shrinks.cut
#print axioms empty_returns
#print axioms anchor
#print axioms closed_replay

end BallReplay
