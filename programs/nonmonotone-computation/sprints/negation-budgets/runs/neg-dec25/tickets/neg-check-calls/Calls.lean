import Std

/- Signed calls. The two signs are compared separately. The charged events
   inspect just one positive support and do not assume an exact query.
   The edge list may have repetitions and is never conditioned on history. -/
namespace Calls

abbrev Word (α : Type) := α → Prop
def sub {α : Type} (p r : Word α) := ∀ i, p i → r i

structure Rails (α : Type) where
  p : Word α
  r : Word α

variable {α : Type}

def ordered (u v : Rails α) := sub u.p v.p ∧ sub u.r v.r
def flip (u : Rails α) : Rails α := ⟨fun i => ¬ u.r i, fun i => ¬ u.p i⟩
def full (u : Rails α) := ∀ i, u.p i ∨ u.r i
def clash (u : Rails α) := ∃ i, u.p i ∧ u.r i
def rising (H : Word α → Prop) := ∀ p r, sub p r → H p → H r

/-- mix = True gives priority to a clash, False to a missing pair. -/
def pos (mix : Prop) (f : Word α → Prop) (u : Rails α) :=
  (clash u ∧ (mix ∨ full u)) ∨ (full u ∧ f u.p)

def neg (mix : Prop) (f : Word α → Prop) (u : Rails α) :=
  ¬ pos mix f (flip u)

variable (H : Word α → Prop) (X Y : Word α)
def left (p : Word α) := H p ∨ sub X p
def right (p : Word α) := H p ∧ ¬ sub p Y
def low (v : Rails α) := ¬ H v.p ∧ sub X v.p
def high (u : Rails α) := H u.p ∧ sub u.p Y

variable (mix : Prop)
def replies (u v : Rails α) :=
  (pos mix (left H X) u → pos mix (right H Y) v) ∧
  (neg mix (left H X) u → neg mix (right H Y) v)

theorem liftGuard {u v : Rails α} {f g : Word α → Prop}
    (ord : ordered u v) (fg : f u.p → g v.p) : pos mix f u → pos mix g v := by
  have hc : full u → full v := fun h i => (h i).imp (ord.1 i) (ord.2 i)
  have hd : clash u → clash v := by
    rintro ⟨i, p, r⟩
    exact ⟨i, ord.1 i p, ord.2 i r⟩
  rintro (⟨d, e⟩ | ⟨c, a⟩)
  · exact Or.inl ⟨hd d, e.imp_right hc⟩
  · exact Or.inr ⟨hc c, fg a⟩

/-- Transport through a single call on an ordered edge outside the two charges. -/
theorem transport (hh : rising H) {u v : Rails α} (ord : ordered u v)
    (lo : ¬ low H X v) (hi : ¬ high H Y u) : replies H X Y mix u v := by
  constructor
  · intro out
    by_cases d : clash v
    · apply Or.inl
      refine ⟨d, ?_⟩
      have hc : full u → full v := fun h i => (h i).imp (ord.1 i) (ord.2 i)
      exact out.elim (fun h => h.2.imp_right hc) (fun h => Or.inr (hc h.1))
    have c : full u := by
      rcases out with ⟨⟨i, p, r⟩, _⟩ | h
      · exact False.elim (d ⟨i, ord.1 i p, ord.2 i r⟩)
      · exact h.1
    have rev : sub v.p u.p := by
      intro i p
      exact (c i).resolve_right (fun r => d ⟨i, p, ord.2 i r⟩)
    refine liftGuard mix ord ?_ out
    intro f
    have t : H v.p := by
      rcases f with t | x
      · exact hh _ _ ord.1 t
      · exact Classical.byContradiction fun nt => lo ⟨nt, fun i h => ord.1 i (x i h)⟩
    exact ⟨t, fun y => hi ⟨hh _ _ rev t, fun i p => y i (ord.1 i p)⟩⟩
  · intro n g
    have back : ordered (flip v) (flip u) :=
      ⟨fun i r p => r (ord.2 i p), fun i r p => r (ord.1 i p)⟩
    exact n (liftGuard mix back (fun h => Or.inl (hh _ _ back.1 h.1)) g)

/- Edges index paired runs. Endpoints, queries and histories are actual values. -/
variable {E : Type} (x y : E → Word α) (u v : E → Nat → Rails α)
def history (i : Nat) (e : E) :=
  ∀ j, j < i → replies H (x e) (y e) mix (u e j) (v e j)

open Classical in
noncomputable def mass (edges : List E) (P : E → Prop) :=
  edges.countP (fun e => decide (P e))

theorem cover (edges : List E) (P Q R : E → Prop)
    (h : ∀ e, P e → Q e ∨ R e) : mass edges P ≤ mass edges Q + mass edges R := by
  classical
  induction edges with
  | nil => simp [mass]
  | cons e es ih =>
    unfold mass at *
    simp only [List.countP_cons, decide_eq_true_eq]
    by_cases p : P e
    · rcases h e p with q | r
      · simp [p, q]; omega
      · simp [p, r]; omega
    · simp [p]; omega

theorem increase (edges : List E) (hh : rising H) (i : Nat)
    (wiring : ∀ e, history H mix x y u v i e → ordered (u e i) (v e i)) :
    mass edges (fun e => ¬ history H mix x y u v (i+1) e) ≤
    mass edges (fun e => ¬ history H mix x y u v i e) +
      (mass edges (fun e => low H (x e) (v e i)) +
       mass edges (fun e => high H (y e) (u e i))) := by
  let paid := fun e => low H (x e) (v e i) ∨ high H (y e) (u e i)
  apply Nat.le_trans (cover edges _ (fun e => ¬ history H mix x y u v i e) paid ?_)
  · exact Nat.add_le_add_left (cover edges _ _ _ (fun _ h => h)) _
  intro e failed
  by_cases past : history H mix x y u v i e
  · right
    apply Classical.byContradiction
    intro free
    apply failed
    intro j hj
    by_cases h : j = i
    · subst j
      exact transport H (x e) (y e) mix hh (wiring e past)
        (fun l => free (Or.inl l)) (fun r => free (Or.inr r))
    · exact past j (by omega)
  · exact Or.inl past

/-- Counts final downward edges assuming per-call bounds on the original list.
    The bounds themselves are the two incidence counts in the hand proof. -/
theorem budget (edges : List E) (hh : rising H) (q L R : Nat) (out : E → Prop)
    (wiring : ∀ i, i < q → ∀ e, history H mix x y u v i e → ordered (u e i) (v e i))
    (finalMap : ∀ e, history H mix x y u v q e → ¬ out e)
    (lo : ∀ i, i < q → mass edges (fun e => low H (x e) (v e i)) ≤ L)
    (hi : ∀ i, i < q → mass edges (fun e => high H (y e) (u e i)) ≤ R) :
    mass edges out ≤ q * (L + R) := by
  have bound (t : Nat) (ht : t ≤ q) :
      mass edges (fun e => ¬ history H mix x y u v t e) ≤ t * (L + R) := by
    induction t with
    | zero => simp [mass, history]
    | succ i ih =>
      rw [Nat.succ_mul]
      exact Nat.le_trans (increase H mix x y u v edges hh i (wiring i ht))
        (Nat.add_le_add (ih (by omega)) (Nat.add_le_add (lo i ht) (hi i ht)))
  have h := cover edges out (fun e => ¬ history H mix x y u v q e)
    (fun _ => False) (fun e o => Or.inl (fun h => finalMap e h o))
  have z : mass edges (fun _ => False) = 0 := by simp [mass]
  rw [z, Nat.add_zero] at h
  exact Nat.le_trans h (bound q (Nat.le_refl q))

#print axioms transport
#print axioms increase
#print axioms budget
end Calls
