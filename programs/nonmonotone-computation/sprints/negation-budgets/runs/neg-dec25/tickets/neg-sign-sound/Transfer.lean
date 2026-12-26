import Std.Tactic

/- A four-cycle for edge e runs left(e) -> U(e) -> right(e) -> V(e) -> left(e).
A half-cycle uses its two arcs or the loop on its private label. -/
namespace SignedExchange

variable {I J E : Type}

structure Board (I J E : Type) where
  leftLoop : I → Prop
  rightLoop : J → Prop
  u : E → Prop
  v : E → Prop
  l : E → Prop
  a : E → Prop
  r : E → Prop
  b : E → Prop

def hits (f : E → I) (P : E → Prop) (i : I) := ∃ e, f e = i ∧ P e

def single (f : E → I) (P : E → Prop) :=
  ∀ e d, f e = f d → P e → P d → e = d

structure Side (f : E → I) (P Q : E → Prop) (loop : I → Prop) : Prop where
  out : single f P
  back : single f Q
  balance : ∀ i, hits f P i ↔ hits f Q i
  idle : ∀ i, ¬ hits f P i → loop i

structure Witness (i : E → I) (j : E → J) (x : Board I J E) (P Q : E → Prop) : Prop where
  left : Side i P Q x.leftLoop
  right : Side j Q P x.rightLoop
  first : ∀ e, P e → x.l e ∧ x.a e
  second : ∀ e, Q e → x.r e ∧ x.b e
  firstLoop : ∀ e, ¬ P e → x.u e
  secondLoop : ∀ e, ¬ Q e → x.v e

def PM (i : E → I) (j : E → J) (x : Board I J E) :=
  ∃ P Q, Witness i j x P Q

def project (x : Board I J E) : Board I J E :=
  { x with leftLoop := fun _ => True, u := x.v, a := fun _ => True,
           r := fun _ => True, b := fun _ => True }

def signal (i : E → I) (x : Board I J E) :=
  (∃ e, x.a e ∧ x.v e) ∨
  (∃ k, (∀ e, i e = k → x.u e) ∧ hits i x.l k)

structure Inside (i : E → I) (x : Board I J E) (A : E → Prop) : Prop where
  active : ∀ e, A e → x.a e ∧ x.r e ∧ x.b e
  unused : ∀ e, ¬ A e → x.u e
  idle : ∀ k, ¬ hits i A k → x.leftLoop k

/-- The projected witness has exactly the two halves named by the inside choices.
No bound on the weight of x, and no uniqueness premise on those choices. -/
theorem forced {i : E → I} {j : E → J} {x : Board I J E} {A P Q : E → Prop}
    (h : Inside i x A) (off : ¬ signal i x)
    (w : Witness i j (project x) P Q) : P = A ∧ Q = A := by
  have both (e : E) (he : A e) : P e ∧ Q e := by
    have absent : ¬ x.v e := fun hv => off (.inl ⟨e, (h.active e he).1, hv⟩)
    constructor
    · apply Classical.byContradiction; intro hp
      exact absent (w.firstLoop e hp)
    · apply Classical.byContradiction; intro hq
      exact absent (w.secondLoop e hq)
  have demand (k : I) (hk : hits i P k) : hits i A k := by
    apply Classical.byContradiction; intro no
    apply off
    apply Or.inr
    refine ⟨k, fun e eq => h.unused e (fun ha => no ⟨e, eq, ha⟩), ?_⟩
    obtain ⟨e, eq, hp⟩ := hk
    exact ⟨e, eq, (w.first e hp).1⟩
  constructor
  · funext e
    refine propext ⟨fun hp => ?_, fun ha => (both e ha).1⟩
    obtain ⟨d, eq, hd⟩ := demand (i e) ⟨e, rfl, hp⟩
    exact w.left.out d e eq (both d hd).1 hp ▸ hd
  · funext e
    refine propext ⟨fun hq => ?_, fun ha => (both e ha).2⟩
    obtain ⟨d, eq, hd⟩ := demand (i e) ((w.left.balance _).mpr ⟨e, rfl, hq⟩)
    exact w.left.back d e eq (both d hd).2 hq ▸ hd

theorem guarded_sound {i : E → I} {j : E → J} {x : Board I J E} {A : E → Prop}
    (h : Inside i x A) (off : ¬ signal i x) (ok : PM i j (project x)) :
    PM i j x := by
  obtain ⟨P, Q, w⟩ := ok
  obtain ⟨rfl, rfl⟩ := forced h off w
  exact ⟨_, _, ⟨w.left.out, w.left.back, w.left.balance, h.idle⟩, w.right,
    fun e hp => ⟨(w.first e hp).1, (h.active e hp).1⟩,
    fun e hq => (h.active e hq).2, h.unused, w.secondLoop⟩

/-- Positive union from a switch set X inside and a switch set Y outside. -/
def hybrid (i : E → I) (j : E → J) (X Y : E → Prop) : Board I J E :=
  ⟨fun k => ¬ hits i X k, fun k => ¬ hits j Y k,
   fun e => ¬ X e, fun e => ¬ Y e, Y, X, X, X⟩

theorem hybrid_equal {i : E → I} {j : E → J} {X Y : E → Prop}
    (h : PM i j (hybrid i j X Y)) : X = Y := by
  obtain ⟨P, Q, w⟩ := h
  funext e
  apply propext
  constructor
  · intro hx
    have hp : P e := by
      apply Classical.byContradiction; intro hn
      exact w.firstLoop e hn hx
    exact (w.first e hp).1
  · intro hy
    have hq : Q e := by
      apply Classical.byContradiction; intro hn
      exact w.secondLoop e hn hy
    exact (w.second e hq).1

theorem hybrid_off_iff {i : E → I} {j : E → J} {X Y : E → Prop}
    (hi : single i Y) (hj : single j Y) :
    ¬ signal i (hybrid i j X Y) ↔ X = Y := by
  constructor
  · intro off
    have h : Inside i (hybrid i j X Y) X :=
      ⟨fun _ hx => ⟨hx,hx,hx⟩, fun _ hn => hn, fun _ hn => hn⟩
    have ok : PM i j (project (hybrid i j X Y)) :=
      ⟨Y, Y, ⟨hi,hi,fun _ => Iff.rfl,fun _ _ => trivial⟩,
       ⟨hj,hj,fun _ => Iff.rfl,fun _ hn => hn⟩,
       fun _ hy => ⟨hy,trivial⟩, fun _ _ => ⟨trivial,trivial⟩,
       fun _ hn => hn, fun _ hn => hn⟩
    exact hybrid_equal (guarded_sound h off ok)
  · rintro rfl (⟨_,hx,hn⟩ | ⟨_,hu,e,he,hx⟩)
    · exact hn hx
    · exact hu e he hx

#print axioms hybrid_off_iff
#print axioms forced
#print axioms guarded_sound
#print axioms hybrid_equal
end SignedExchange
