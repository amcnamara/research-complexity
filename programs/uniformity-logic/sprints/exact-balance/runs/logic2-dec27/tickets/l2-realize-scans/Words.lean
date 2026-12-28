import Mathlib.Combinatorics.SimpleGraph.Path
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Card

/-!
V indexes all offsets of all requests. An edge prescribes a unit step,
a reverse unit step or an equality. The two orders agree on all short
words based at the same row. No relation between their long cycles is
assumed. The final theorem also handles *forbidden* coincidences.
-/

namespace NamedWords

open SimpleGraph
open scoped Classical

variable {V X C : Type} {b : ℕ}

structure Order (X C : Type) (b : ℕ) where
  step : ℤ → X → X
  zero : ∀ x, step 0 x = x
  comp : ∀ i j x, step i (step j x) = step (i+j) x
  short : ∀ x i j, -(b:ℤ) ≤ i → i ≤ b → -(b:ℤ) ≤ j → j ≤ b →
    step i x = step j x → i = j
  col : X → C

abbrev Edges (V : Type) := V → V → ℤ → Prop

def edge (E : Edges V) (v w : V) (z : ℤ) := -1 ≤ z ∧ z ≤ 1 ∧ E v w z

def graph (E : Edges V) : SimpleGraph V where
  Adj v w := v ≠ w ∧ ((∃ z, edge E v w z) ∨ (∃ z, edge E w v z))
  symm _ _ h := ⟨h.1.symm, h.2.symm⟩
  loopless _ h := h.1 rfl

def obey (A : Order X C b) (E : Edges V) (f : V → X) :=
  ∀ v w z, edge E v w z → A.step z (f v) = f w

private theorem walkShift {E : Edges V} {v w : V} (p : (graph E).Walk v w) :
    ∃ z : ℤ, -(p.length:ℤ) ≤ z ∧ z ≤ p.length ∧
      ∀ (A : Order X C b) (f : V → X), obey A E f → A.step z (f v) = f w := by
  induction p with
  | nil =>
    exact ⟨0, by simp, by simp, fun A f _ => A.zero _⟩
  | @cons v u w h p ih =>
    obtain ⟨z,lo,hi,hz⟩ := ih
    rw [SimpleGraph.Walk.length_cons]
    rcases h.2 with ⟨i,he⟩ | ⟨i,he⟩
    · obtain ⟨li,ui,_⟩ := he
      refine ⟨z+i,by omega,by omega,?_⟩
      intro A f ok
      rw [← A.comp, ok v u i ⟨li,ui,by assumption⟩]
      exact hz A f ok
    · obtain ⟨li,ui,_⟩ := he
      refine ⟨z-i,by omega,by omega,?_⟩
      intro A f ok
      rw [← ok u v i ⟨li,ui,by assumption⟩, A.comp, sub_add_cancel]
      exact hz A f ok

noncomputable def base (E : Edges V) (v : V) : V :=
  Quot.out ((graph E).connectedComponentMk v)

private theorem anchored (E : Edges V) (v : V) :
    (graph E).Reachable (base E v) v :=
  ConnectedComponent.exact (Quot.out_eq ((graph E).connectedComponentMk v))

private theorem sameBase {E : Edges V} {v w : V} (h : (graph E).Reachable v w) :
    base E v = base E w := congrArg Quot.out (ConnectedComponent.sound h)

private theorem edgeBase {E : Edges V} {v w : V} {i : ℤ} (e : edge E v w i) :
    base E v = base E w := by
  by_cases h : v = w
  · rw [h]
  have a : (graph E).Adj v w := ⟨h, Or.inl ⟨i,e⟩⟩
  exact sameBase a.reachable

variable [Fintype V]

private theorem displacement (E : Edges V) (bound : Fintype.card V ≤ b) (v : V) :
    ∃ z : ℤ, -(b:ℤ) < z ∧ z < b ∧
      ∀ (A : Order X C b) (f : V → X), obey A E f → A.step z (f (base E v)) = f v := by
  obtain ⟨p,hp⟩ := (anchored E v).exists_isPath
  obtain ⟨z,lo,hi,eq⟩ := walkShift (X := X) (C := C) (b := b) p
  have h := hp.length_lt
  exact ⟨z,by omega,by omega,eq⟩

def agree (A B : Order X C b) :=
  ∀ x i, -(b:ℤ) ≤ i → i ≤ b → A.col (A.step i x) = B.col (B.step i x)

def fits (A : Order X C b) (E : Edges V) (paint : V → C) (f : V → X) :=
  obey A E f ∧ ∀ v, A.col (f v) = paint v

noncomputable def send (A : Order X C b) (E : Edges V) (d : V → ℤ) (f : V → X) (v : V) :=
  A.step (d v) (f (base E v))

omit [Fintype V] in
private theorem transfer {A B : Order X C b} (h : agree A B) {E : Edges V} {d : V → ℤ}
    (size : ∀ v, -(b:ℤ) < d v ∧ d v < b)
    {paint : V → C} {f : V → X} (ok : fits A E paint f) (hf : send A E d f = f) :
    fits B E paint (send B E d f) ∧ send A E d (send B E d f) = f := by
  have atV (v : V) : A.step (d v) (f (base E v)) = f v := congrFun hf v
  refine ⟨⟨?_,?_⟩,?_⟩
  · intro v w i e
    have eq : A.step (i + d v) (f (base E w)) = A.step (d w) (f (base E w)) := by
      rw [← A.comp, ← edgeBase e, atV v, edgeBase e, atV w]
      exact ok.1 _ _ _ e
    have hv := size v
    have hw := size w
    have il := e.1
    have iu := e.2.1
    have dz := A.short _ _ _ (by omega) (by omega) (by omega) (by omega) eq
    unfold send
    rw [B.comp, edgeBase e, dz]
  · intro v
    have hv := size v
    unfold send
    rw [← h _ _ (by omega) (by omega), atV v]
    exact ok.2 v
  · funext v
    have q := sameBase (anchored E v)
    have hv := size (base E v)
    have t := atV (base E v)
    rw [q] at t
    have z : d (base E v) = 0 := by
      apply A.short (f (base E v)) _ _ (by omega) (by omega) (by omega) (by omega)
      rw [t, A.zero]
    unfold send
    rw [z, B.zero, q, atV]

noncomputable def tally {U : Type} [Fintype U] (P : U → Prop) :=
  (Finset.univ.filter P).card

variable [Fintype X]

/-- Counting with required shifts, repeated vertices and arbitrary colours. -/
theorem positive {A B : Order X C b} (h : agree A B) (bound : Fintype.card V ≤ b)
    (E : Edges V) (paint : V → C) :
    tally (fits A E paint) = tally (fits B E paint) := by
  choose d lo hi all using displacement (X := X) (C := C) E bound
  have size (v : V) := And.intro (lo v) (hi v)
  have h' : agree B A := fun x i l u => (h x i l u).symm
  have send_ok (P : Order X C b) (f : V → X) (hf : fits P E paint f) :
      send P E d f = f := funext (fun v => all v P f hf.1)
  unfold tally
  apply Finset.card_bij' (fun f _ => send B E d f) (fun f _ => send A E d f)
  · intro f hf
    have ok := (Finset.mem_filter.mp hf).2
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ _,(transfer h size ok (send_ok A f ok)).1⟩
  · intro f hf
    have ok := (Finset.mem_filter.mp hf).2
    exact Finset.mem_filter.mpr ⟨Finset.mem_univ _,(transfer h' size ok (send_ok B f ok)).1⟩
  · intro f hf
    have ok := (Finset.mem_filter.mp hf).2
    exact (transfer h size ok (send_ok A f ok)).2
  · intro f hf
    have ok := (Finset.mem_filter.mp hf).2
    exact (transfer h' size ok (send_ok B f ok)).2

def record (A : Order X C b) (E : Edges V) (paint : V → C)
    (bad : Finset (V × V)) (f : V → X) :=
  fits A E paint f ∧ ∀ p ∈ bad, f p.1 ≠ f p.2

def join (E : Edges V) (p : V × V) : Edges V :=
  fun v w i => E v w i ∨ (v = p.1 ∧ w = p.2 ∧ i = 0)

private theorem split (A : Order X C b) (E : Edges V) (paint : V → C)
    (bad : Finset (V × V)) (p : V × V) :
    tally (record A (join E p) paint bad) + tally (record A E paint (insert p bad)) =
      tally (record A E paint bad) := by
  let s := Finset.univ.filter (record A E paint bad)
  have pos : {f ∈ s | f p.1 = f p.2} = Finset.univ.filter (record A (join E p) paint bad) := by
    ext f
    simp only [s, Finset.mem_filter, Finset.mem_univ, true_and, record, fits]
    constructor
    · rintro ⟨⟨⟨h,c⟩,r⟩,a⟩
      refine ⟨⟨?_,c⟩,r⟩
      rintro v w i ⟨lo,hi,e | ⟨rfl,rfl,rfl⟩⟩
      · exact h v w i ⟨lo,hi,e⟩
      · rw [A.zero,a]
    · rintro ⟨⟨h,c⟩,r⟩
      refine ⟨⟨⟨?_,c⟩,r⟩,?_⟩
      · rintro v w i ⟨lo,hi,e⟩
        exact h v w i ⟨lo,hi,Or.inl e⟩
      · have t := h p.1 p.2 0 ⟨by omega,by omega, Or.inr ⟨rfl,rfl,rfl⟩⟩
        rwa [A.zero] at t
  have neg : {f ∈ s | ¬f p.1 = f p.2} =
      Finset.univ.filter (record A E paint (insert p bad)) := by
    ext f
    simp only [s, Finset.mem_filter, Finset.mem_univ, true_and, record, Finset.forall_mem_insert]
    exact ⟨fun ⟨⟨h,r⟩,a⟩ => ⟨h,a,r⟩, fun ⟨h,a,r⟩ => ⟨⟨h,r⟩,a⟩⟩
  have t := Finset.filter_card_add_filter_neg_card_eq_card (s := s) (fun f => f p.1 = f p.2)
  rw [pos,neg] at t
  exact t

/-- Transfer the exact collision pattern. A required equality is a zero
shift in E. Every unequal pair can be put into bad. -/
theorem exactRecord {A B : Order X C b} (h : agree A B) (bound : Fintype.card V ≤ b)
    (E : Edges V) (paint : V → C) (bad : Finset (V × V)) :
    tally (record A E paint bad) = tally (record B E paint bad) := by
  induction bad using Finset.induction_on generalizing E with
  | empty =>
    have baseCase (P : Order X C b) : record P E paint ∅ = fits P E paint := by
      funext f
      simp [record]
    rw [baseCase,baseCase]
    exact positive h bound E paint
  | @insert p bad _ ih =>
    have m := split A E paint bad p
    have n := split B E paint bad p
    rw [ih (join E p),ih E] at m
    exact Nat.add_left_cancel (m.trans n.symm)

#print axioms positive
#print axioms exactRecord

end NamedWords
