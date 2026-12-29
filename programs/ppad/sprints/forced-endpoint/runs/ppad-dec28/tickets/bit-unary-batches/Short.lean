import Layers

/-! The one-answer construction of observations.md. -/
namespace UnaryBatches.Short
structure Rows (I B : Type) where
  sign : I → Bool
  β : B → Label I
  γ : I → B

structure V (I B : Type) where
  c : Bool
  d : Bool
  t : Bool
  r : Label I → Bool
  w : B → Bool

variable {I B : Type} (x : Rows I B) (o : I)

def pos (i : I) : Label I := (i, x.sign i)
def on (z : Label I) := z.2 == x.sign z.1

def start : V I B := ⟨false, false, false, fun _ => false, fun _ => false⟩
def u : V I B := ⟨true, false, false, on x, fun _ => false⟩
def s (v : V I B) : V I B :=
  ⟨!v.r (pos x o), false, v.r (pos x o), fun z => on x z ^^ v.d, fun b => v.r (x.β b)⟩
def p (v : V I B) : V I B :=
  ⟨v.t, false, false, fun z => if on x z then v.w (x.γ z.1) else v.d, fun _ => false⟩

def dest (i : I) : Option I :=
  let z := x.β (x.γ i)
  if on x z then some z.1 else none

def out (v : V I B) := p x (s x o v) = v
def inp (v : V I B) := s x o (p x v) = v
def endpoint (v : V I B) :=
  v ≠ start ∧ ((inp x o v ∧ ¬ out x o v) ∨ (out x o v ∧ ¬ inp x o v))

theorem valid : p x start = start ∧ s x o start = u x ∧ u x ≠ start ∧ p x (u x) = start := by
  refine ⟨by simp [p, start], by simp [s, u, start], ?_, by simp [p, u, start]⟩
  intro e
  exact Bool.noConfusion (congrArg V.c e)

theorem origin : out x o start := by
  unfold out
  rw [(valid x o).2.1, (valid x o).2.2.2]

theorem first : inp x o (u x) := by
  unfold inp
  rw [(valid x o).2.2.2, (valid x o).2.1]

theorem off {v : V I B} (t : out x o v) (z : Label I) (e : on x z = false) :
    v.r z = false := by
  have h := congrArg (fun a => a.r z) t.symm
  simpa [p, s, e] using h

theorem walk {v : V I B} (t : out x o v) (i : I) :
    v.r (pos x i) = (dest x i).elim false (fun j => v.r (pos x j)) := by
  have h := congrArg (fun a => a.r (pos x i)) t.symm
  have e : v.r (pos x i) = v.r (x.β (x.γ i)) := by
    simpa [p, s, pos, on] using h
  rw [e]
  simp only [dest]
  split
  next h =>
    have hz : x.β (x.γ i) = pos x (x.β (x.γ i)).1 :=
      Prod.ext rfl (beq_iff_eq.mp h)
    exact congrArg v.r hz
  next h => exact off x o t _ (Bool.eq_false_iff.mpr h)

theorem classify {v : V I B} (t : out x o v) (b : Bool)
    (h : ∀ i, v.r (pos x i) = b) : v = if b then u x else start := by
  have hr (z : Label I) : v.r z = (if on x z then b else false) := by
    split
    next hz =>
      have e : z = pos x z.1 := Prod.ext rfl (beq_iff_eq.mp hz)
      exact (congrArg v.r e).trans (h z.1)
    next hz => exact off x o t _ (Bool.eq_false_iff.mpr hz)
  have hd : v.d = false := congrArg V.d t.symm
  have ht : v.t = false := congrArg V.t t.symm
  have hw : v.w = fun _ => false := congrArg V.w t.symm
  have hc : v.c = b := (congrArg V.c t.symm).trans (h o)
  have eta : v = ⟨v.c, v.d, v.t, v.r, v.w⟩ := rfl
  rw [eta, hc, hd, ht, hw, funext hr]
  cases b <;> simp [u, start]

theorem uniqueBlue {f : I → I} (cy : cycle f) (ok : ∀ i, dest x i = some (f i)) :
    (∀ v, out x o v ↔ v = start ∨ v = u x) ∧
    (s x o (u x)).c = false ∧ (∀ v, endpoint x o v ↔ v = s x o (u x)) := by
  have e (i : I) : on x (x.β (x.γ i)) = true := by
    have h := ok i
    simp only [dest] at h
    split at h <;> simp_all
  have to : out x o (u x) := by
    unfold out
    have anchor : on x (pos x o) = true := by simp [on, pos]
    simp [s, p, u, e, anchor]
  have both (v : V I B) : out x o v ↔ v = start ∨ v = u x := by
    constructor
    · intro t
      have a (i : I) : v.r (pos x i) = v.r (pos x o) := by
        induction cy i o with
        | here => rfl
        | @step j _ ih =>
          have w := walk x o t j
          rw [ok j] at w
          exact w.trans ih
      have h := classify x o t _ a
      split at h <;> simp [h]
    · rintro (rfl|rfl)
      · exact origin x o
      · exact to
  have mark : (s x o (u x)).t = true := by simp [s, u, on, pos]
  have nz : s x o (u x) ≠ start := by
    intro h
    rw [h] at mark
    contradiction
  have nu : s x o (u x) ≠ u x := by
    intro h
    rw [h] at mark
    contradiction
  refine ⟨both, by simp [s, u, on, pos], ?_⟩
  intro v
  constructor
  · rintro ⟨ne, ⟨hd, nt⟩|⟨t, nh⟩⟩
    · have pre : out x o (p x v) := congrArg (p x) hd
      rcases (both _).mp pre with h|h
      · unfold inp at hd
        rw [h, (valid x o).2.1] at hd
        exact False.elim (nt (hd ▸ to))
      · exact hd.symm.trans (congrArg (s x o) h)
    · have hv := ((both _).mp t).resolve_left ne
      subst v
      exact False.elim (nh (first x o))
  · rintro rfl
    exact ⟨nz, Or.inl ⟨congrArg (s x o) to,
      fun t => nu (((both _).mp t).resolve_left nz)⟩⟩

theorem uniqueRed {f : I → I} {j : I} (cy : cycle f) (miss : dest x j = none)
    (rest : ∀ i, i ≠ j → dest x i = some (f i)) :
    (∀ v, out x o v ↔ v = start) ∧
    (u x).c = true ∧ (∀ v, endpoint x o v ↔ v = u x) := by
  have only (v : V I B) : out x o v ↔ v = start := by
    refine ⟨?_, fun h => h.symm ▸ origin x o⟩
    intro t
    have base : v.r (pos x j) = false := by
      have h := walk x o t j
      rwa [miss] at h
    apply classify x o t false
    intro i
    induction cy i j with
    | here => exact base
    | @step i _ ih =>
      by_cases e : i = j
      · exact e.symm ▸ base
      have w := walk x o t i
      rw [rest i e] at w
      exact w.trans ih
  refine ⟨only, rfl, ?_⟩
  intro v
  constructor
  · rintro ⟨ne, ⟨hd, _⟩|⟨t, _⟩⟩
    · have pre : out x o (p x v) := congrArg (p x) hd
      exact hd.symm.trans ((congrArg (s x o) ((only _).mp pre)).trans (valid x o).2.1)
    · exact False.elim (ne ((only v).mp t))
  · rintro rfl
    have nz := (valid x o).2.2.1
    exact ⟨nz, Or.inl ⟨first x o, fun t => nz ((only _).mp t)⟩⟩

#print axioms valid
#print axioms uniqueBlue
#print axioms uniqueRed
end UnaryBatches.Short
