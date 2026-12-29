import Std

/-! A fixed arity layout with no repeated names across both maps. -/
namespace SingleUse

abbrev Lab (I J : Type) := I × J

structure Rows (I J B : Type) where
  sign : I → J
  β : B → Lab I J
  γ : I → B

structure V (I J B : Type) where
  w : B → Bool
  r : Lab I J → Bool
  d : Lab I J → Bool

inductive Coord (I J B : Type)
  | w (b : B)
  | r (z : Lab I J)
  | d (z : Lab I J)

inductive Site (I J B : Type)
  | s (j : Coord I J B)
  | p (j : Coord I J B)

variable {I J B : Type} [DecidableEq J] (x : Rows I J B)
def pos (i : I) : Lab I J := (i, x.sign i)
def live (z : Lab I J) := decide (z.2 = x.sign z.1)
def legal := (∀ {a b}, x.β a = x.β b → a = b) ∧ (∀ {i j}, x.γ i = x.γ j → i = j)

def start : V I J B := ⟨fun _ => false, fun _ => false, fun _ => false⟩
def u : V I J B := ⟨fun _ => false, live x, fun _ => false⟩
def s (v : V I J B) : V I J B :=
  ⟨fun b => v.r (x.β b), live x, fun _ => false⟩
def p (v : V I J B) : V I J B :=
  ⟨fun _ => false, fun z => if live x z then v.w (x.γ z.1) else v.d z, fun _ => false⟩

def readBit (v : V I J B) : Coord I J B → Bool
  | .w b => v.w b
  | .r z => v.r z
  | .d z => v.d z

def probe (v : V I J B) : Site I J B → Bool
  | .s j => readBit (s x v) j
  | .p j => readBit (p x v) j

/-- A none field denotes an arity-zero record. -/
def name : Site I J B → Option (Coord I J B)
  | .s (.w b) => some (.r (x.β b))
  | .p (.r z) => some (if live x z then .w (x.γ z.1) else .d z)
  | _ => none

def bit0 : Site I J B → Bool
  | .s (.r z) => live x z
  | _ => false

theorem records (v : V I J B) (t : Site I J B) :
    probe x v t = (name x t).elim (bit0 x t) (readBit v) := by
  cases t with
  | s j => cases j <;> rfl
  | p j =>
    cases j with
    | r z => simp only [probe, p, readBit, name, Option.elim]; split <;> rfl
    | _ => rfl

theorem live_pos (i : I) : live x (pos x i) = true := by simp [pos, live]

theorem live_eq {z : Lab I J} (h : live x z = true) : z = pos x z.1 :=
  Prod.ext rfl (of_decide_eq_true h)

theorem wired {t : Site I J B} {a : Coord I J B} (h : name x t = some a) :
    (∃ b, t = .s (.w b) ∧ a = .r (x.β b)) ∨
    (∃ i, t = .p (.r (pos x i)) ∧ a = .w (x.γ i)) ∨
    (∃ z, t = .p (.r z) ∧ a = .d z) := by
  cases t with
  | s j =>
    cases j with
    | w b => exact Or.inl ⟨b, rfl, (Option.some.inj h).symm⟩
    | _ => contradiction
  | p j =>
    cases j with
    | r z =>
      right
      simp only [name, Option.some.injEq] at h
      split at h
      next e =>
        left
        refine ⟨z.1, ?_, h.symm⟩
        exact congrArg (fun a => Site.p (Coord.r a)) (live_eq x e)
      next => exact Or.inr ⟨z, rfl, h.symm⟩
    | _ => contradiction

def single := ∀ t t' a, name x t = some a → name x t' = some a → t = t'

theorem one (inj : legal x) : single x := by
  intro t t' a e e'
  rcases wired x e with ⟨b, rfl, rfl⟩ | ⟨i, rfl, rfl⟩ | ⟨z, rfl, rfl⟩ <;>
    rcases wired x e' with ⟨b', rfl, h⟩ | ⟨i', rfl, h⟩ | ⟨z', rfl, h⟩ <;>
    try contradiction
  · rw [inj.1 (Coord.r.inj h)]
  · rw [inj.2 (Coord.w.inj h)]
  · rw [Coord.d.inj h]

def dest (i : I) : Option I :=
  let z := x.β (x.γ i)
  if live x z then some z.1 else none

inductive Reach (f : I → I) (j : I) : I → Prop
  | here : Reach f j j
  | step {i : I} : Reach f j (f i) → Reach f j i

def cycle (f : I → I) := ∀ i j, Reach f j i
def intact (f : I → I) := cycle f ∧ ∀ i, dest x i = some (f i)
def broken (f : I → I) (j : I) := cycle f ∧ dest x j = none ∧
  ∀ i, i ≠ j → dest x i = some (f i)

def out (v : V I J B) := p x (s x v) = v
def inp (v : V I J B) := s x (p x v) = v
def endpoint (v : V I J B) :=
  v ≠ start ∧ ((inp x v ∧ ¬ out x v) ∨ (out x v ∧ ¬ inp x v))

def valid := p x start = start ∧ s x start ≠ start ∧ p x (s x start) = start

theorem source [Nonempty I] : valid x := by
  refine ⟨by simp [p, start], ?_, by simp [p, s, start]⟩
  intro e
  obtain ⟨i⟩ := ‹Nonempty I›
  have c := congrArg (fun v => v.r (pos x i)) e
  simp [s, start, live_pos] at c

theorem origin : out x start := by simp [out, s, p, start]
theorem first : inp x (u x) := by
  have h : p x (u x) = start := by simp [p, u, start]
  unfold inp
  rw [h]
  rfl

theorem off {v : V I J B} (t : out x v) (z : Lab I J) (e : live x z = false) :
    v.r z = false := by
  have h := congrArg (fun a => a.r z) t.symm
  simpa [p, s, e] using h

theorem walk {v : V I J B} (t : out x v) (i : I) :
    v.r (pos x i) = (dest x i).elim false (fun j => v.r (pos x j)) := by
  have h := congrArg (fun a => a.r (pos x i)) t.symm
  have e : v.r (pos x i) = v.r (x.β (x.γ i)) := by
    simpa [p, s, live_pos] using h
  rw [e]
  simp only [dest]
  split
  next hz => exact congrArg v.r (live_eq x hz)
  next hz => exact off x t _ (Bool.eq_false_iff.mpr hz)

theorem classify {v : V I J B} (t : out x v) (k : Bool)
    (h : ∀ i, v.r (pos x i) = k) : v = if k then u x else start := by
  have hr (z : Lab I J) : v.r z = (if live x z then k else false) := by
    split
    next hz => exact (congrArg v.r (live_eq x hz)).trans (h z.1)
    next hz => exact off x t _ (Bool.eq_false_iff.mpr hz)
  have hd : v.d = fun _ => false := congrArg V.d t.symm
  have hw : v.w = fun _ => false := congrArg V.w t.symm
  have eta : v = ⟨v.w, v.r, v.d⟩ := rfl
  rw [eta, hw, hd, funext hr]
  cases k <;> simp [u, start]

theorem point {f : I → I} (ok : intact x f) (i : I) :
    live x (x.β (x.γ i)) = true := by
  have h := ok.2 i
  simp only [dest] at h
  split at h <;> simp_all

theorem red {f : I → I} (ok : intact x f) (o : I) :
    (∀ v, out x v ↔ v = start ∨ v = u x) ∧
    (s x (u x)).w (x.γ o) = true ∧ (∀ v, endpoint x v ↔ v = s x (u x)) := by
  have to : out x (u x) := by
    simp [out, s, p, u, point x ok]
  have both (v : V I J B) : out x v ↔ v = start ∨ v = u x := by
    constructor
    · intro t
      have a (i : I) : v.r (pos x i) = v.r (pos x o) := by
        induction ok.1 i o with
        | here => rfl
        | @step j _ ih =>
          have w := walk x t j
          rw [ok.2 j] at w
          exact w.trans ih
      have h := classify x t _ a
      split at h <;> simp [h]
    · rintro (rfl|rfl)
      · exact origin x
      · exact to
  have mark : (s x (u x)).w (x.γ o) = true := point x ok o
  have nz : s x (u x) ≠ start := by
    intro h
    rw [h] at mark
    contradiction
  have nu : s x (u x) ≠ u x := by
    intro h
    rw [h] at mark
    contradiction
  refine ⟨both, mark, ?_⟩
  intro v
  constructor
  · rintro ⟨ne, ⟨hd, nt⟩|⟨t, nh⟩⟩
    · have pre : out x (p x v) := congrArg (p x) hd
      rcases (both _).mp pre with h|h
      · unfold inp at hd
        rw [h] at hd
        have e : u x = v := hd
        exact False.elim (nt (e ▸ to))
      · exact hd.symm.trans (congrArg (s x) h)
    · have hv := ((both _).mp t).resolve_left ne
      subst v
      exact False.elim (nh (first x))
  · rintro rfl
    exact ⟨nz, Or.inl ⟨congrArg (s x) to,
      fun t => nu (((both _).mp t).resolve_left nz)⟩⟩

theorem blue {f : I → I} {j : I} (bad : broken x f j) (b : B) :
    (∀ v, out x v ↔ v = start) ∧
    (u x).w b = false ∧ (∀ v, endpoint x v ↔ v = u x) := by
  have only (v : V I J B) : out x v ↔ v = start := by
    refine ⟨?_, fun h => h.symm ▸ origin x⟩
    intro t
    have base : v.r (pos x j) = false := by
      have h := walk x t j
      rwa [bad.2.1] at h
    apply classify x t false
    intro i
    induction bad.1 i j with
    | here => exact base
    | @step i _ ih =>
      by_cases e : i = j
      · exact e.symm ▸ base
      have w := walk x t i
      rw [bad.2.2 i e] at w
      exact w.trans ih
  refine ⟨only, rfl, ?_⟩
  intro v
  constructor
  · rintro ⟨ne, ⟨hd, _⟩|⟨t, _⟩⟩
    · have pre : out x (p x v) := congrArg (p x) hd
      exact hd.symm.trans (congrArg (s x) ((only _).mp pre))
    · exact False.elim (ne ((only v).mp t))
  · rintro rfl
    have nz : u x ≠ start := by
      intro h
      have h' := congrArg (fun v => v.r (pos x j)) h
      simp [u, start, live_pos] at h'
    exact ⟨nz, Or.inl ⟨first x, fun t => nz ((only _).mp t)⟩⟩

#print axioms records
#print axioms one
#print axioms source
#print axioms red
#print axioms blue
end SingleUse
