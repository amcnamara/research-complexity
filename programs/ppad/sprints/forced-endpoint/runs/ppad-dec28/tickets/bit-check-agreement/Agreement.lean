import Std

/- Abstract verification of the all-answer argument in traces.md.
   Data records the obligations for the unpadded hub and path words.
   No finiteness or reachability assumption occurs in the transfer. -/
namespace Agreement

/- Freeze the input pins of a partial trace at the opposite register's
   designated outputs. A clock of length t exposes depths strictly below t. -/
section Trace
variable {J : Type} (depth : J → Nat) (rule : J → (J → Bool) → Bool)
variable (lower : ∀ i x y, (∀ j, depth j < depth i → x j = y j) → rule i x = rule i y)
variable (a : J → Bool) (trace : ∀ i, rule i a = a i)

def prefixBits (t : Nat) (x : J → Bool) (i : J) :=
  if depth i < t then x i else false

def rebuild (t : Nat) (x : J → Bool) (i : J) :=
  if depth i < t then rule i x else false

include lower trace in
theorem refresh (t u : Nat) (step : u ≤ t + 1) :
    rebuild depth rule u (prefixBits depth t a) = prefixBits depth u a := by
  funext i
  by_cases hi : depth i < u
  · simp only [rebuild, prefixBits, if_pos hi]
    refine Eq.trans (lower i _ a ?_) (trace i)
    intro j hj
    exact if_pos (by omega)
  · simp [rebuild, prefixBits, hi]

include lower trace in
theorem uniquePrefix (t : Nat) (x : J → Bool) :
    x = rebuild depth rule t x ↔ x = prefixBits depth t a := by
  constructor
  · intro fixed
    have filled (n : Nat) : ∀ i, depth i < n → depth i < t → x i = a i := by
      induction n with
      | zero => intro i hi; omega
      | succ n ih =>
        intro i hi ht
        have h := congrFun fixed i
        simp only [rebuild, if_pos ht] at h
        exact h.trans ((lower i x a (fun j hj => ih j (by omega) (by omega))).trans (trace i))
    funext i
    by_cases ht : depth i < t
    · simpa only [prefixBits, if_pos ht] using filled t i ht ht
    · simpa only [prefixBits, rebuild, if_neg ht] using congrFun fixed i
  · rintro rfl
    exact (refresh depth rule lower a trace t t (by omega)).symm

end Trace

abbrev Triple := Bool × Bool × Bool
def clean : Triple := (false, false, false)
def update (b : Bool) (a : Triple) : Triple := (b, a.1 && !a.2.2, a.2.1)

theorem roundTrip (b c : Bool) (t : Triple) :
    update c (update b t) = t ↔ b = false ∧ c = false ∧ t = clean := by
  rcases t with ⟨a,u,v⟩
  cases b <;> cases c <;> cases a <;> cases u <;> cases v <;> decide

variable {V W I Y : Type}
abbrev Padded (W I : Type) := W × (I → Triple)
def zeros : I → Triple := fun _ => clean
def passes (fail : W → I → Bool) (x : W) := ∀ j, fail x j = false
def guard (fail : W → I → Bool) (f : W → W) (x : Padded W I) : Padded W I :=
  (f x.1, fun j => update (fail x.1 j) (x.2 j))

def port (f g : V → V) (v : V) := g (f v) = v

theorem guardedPort (fail : W → I → Bool) (f g : W → W) (x : W) (a : I → Triple) :
    port (guard fail f) (guard fail g) (x, a) ↔
    port f g x ∧ passes fail x ∧ passes fail (f x) ∧ a = zeros := by
  unfold port guard
  simp only [Prod.mk.injEq]
  constructor
  · rintro ⟨h, e⟩
    have each (j : I) := (roundTrip (fail x j) (fail (f x) j) (a j)).mp (congrFun e j)
    exact ⟨h, fun j => (each j).1, fun j => (each j).2.1, funext fun j => (each j).2.2⟩
  · rintro ⟨h, hx, hy, rfl⟩
    exact ⟨h, funext fun j => (roundTrip _ _ _).mpr ⟨hx j, hy j, rfl⟩⟩

/-- Direction true selects sources and false selects sinks. -/
def oriented (d : Bool) (o i : Prop) := if d then o ∧ ¬i else i ∧ ¬o
def answer (f g : V → V) (s : V) (d : Bool) (v : V) :=
  v ≠ s ∧ oriented d (port f g v) (port g f v)

variable {S P : V → V} {F G : W → W} {fail : W → I → Bool}
variable {hub : V → W} {read : W → V}

/-- An existing port goes to a distinct interior word and comes straight
    back under the other map. Missing proposals stay at the hub. -/
structure Data (S P : V → V) (F G : W → W) (fail : W → I → Bool)
    (hub : V → W) (read : W → V) : Prop where
  decode : ∀ v, read (hub v) = v
  valid : ∀ v, passes fail (hub v)
  next : ∀ w, passes fail w → passes fail (F w)
  prev : ∀ w, passes fail w → passes fail (G w)
  start : ∀ v, port S P v → port F G (hub v) ∧ F (hub v) ≠ hub v
  finish : ∀ v, port P S v → port G F (hub v) ∧ G (hub v) ≠ hub v
  noStart : ∀ v, ¬port S P v → F (hub v) = hub v
  noFinish : ∀ v, ¬port P S v → G (hub v) = hub v
  interior : ∀ w, passes fail w → (∀ v, w ≠ hub v) → port F G w ∧ port G F w

/-- Two missing ports create a loop, whereas one missing port does not. -/
private theorem completed {o i : Prop} {x : W}
    (go : o → port F G x ∧ F x ≠ x) (stay : ¬o → F x = x)
    (back : i → port G F x ∧ G x ≠ x) (rest : ¬i → G x = x) :
    port F G x ↔ o ∨ ¬i := by
  by_cases ho : o
  · simp [ho, (go ho).1]
  · by_cases hi : i
    · simp [port, ho, hi, stay ho, (back hi).2]
    · simp [port, ho, hi, stay ho, rest hi]

theorem hubAnswer (h : Data S P F G fail hub read) (s v : V) (d : Bool) :
    answer (guard fail F) (guard fail G) (hub s, zeros) d (hub v, zeros) ↔
      answer S P s d v := by
  have same : hub v = hub s ↔ v = s := by
    constructor
    · intro e
      simpa only [h.decode] using congrArg read e
    · exact congrArg hub
  have outgoing := completed (h.start v) (h.noStart v) (h.finish v) (h.noFinish v)
  have incoming := completed (h.finish v) (h.noFinish v) (h.start v) (h.noStart v)
  unfold answer
  simp only [ne_eq, Prod.mk.injEq, same, guardedPort, h.valid v,
    h.next _ (h.valid v), h.prev _ (h.valid v), outgoing, incoming, and_true]
  by_cases o : port S P v <;> by_cases i : port P S v <;> simp [oriented, o, i]

theorem allAnswers (h : Data S P F G fail hub read) (s : V) (d : Bool) (w : Padded W I) :
    answer (guard fail F) (guard fail G) (hub s, zeros) d w ↔
      ∃ v, answer S P s d v ∧ w = (hub v, zeros) := by
  constructor
  · rintro a
    obtain ⟨x, r⟩ := w
    have ok : passes fail x ∧ r = zeros := by
      have either : port (guard fail F) (guard fail G) (x, r) ∨
          port (guard fail G) (guard fail F) (x, r) := by
        have b := a.2
        unfold oriented at b
        split at b
        · exact Or.inl b.1
        · exact Or.inr b.1
      rw [guardedPort, guardedPort] at either
      rcases either with e | e <;> exact ⟨e.2.1, e.2.2.2⟩
    obtain ⟨valid, rfl⟩ := ok
    by_cases isHub : ∃ v, x = hub v
    · obtain ⟨v, rfl⟩ := isHub
      exact ⟨v, (hubAnswer h s v d).mp a, rfl⟩
    · have both := h.interior x valid (fun v eq => isHub ⟨v, eq⟩)
      simp [answer, oriented, guardedPort, valid, h.next _ valid, h.prev _ valid,
        both.1, both.2] at a
  · rintro ⟨v, hv, rfl⟩
    exact (hubAnswer h s v d).mpr hv

/-- In particular, the coordinates can be permuted and translated. -/
structure Naming (X Y : Type) where
  put : X → Y
  get : Y → X
  undo : ∀ x, get (put x) = x
  redo : ∀ y, put (get y) = y

def Naming.rename (e : Naming V Y) (f : V → V) (y : Y) := e.put (f (e.get y))

theorem source (h : Data S P F G fail hub read) (e : Naming (Padded W I) Y)
    (s : V) (z : Y) (name : e.put (hub s, zeros) = z)
    (hp : P s = s) (hs : S s ≠ s) (hm : P (S s) = s) :
    let f := e.rename (guard fail F)
    let g := e.rename (guard fail G)
    g z = z ∧ f z ≠ z ∧ g (f z) = z := by
  have missing : ¬port P S s := by simpa [port, hp]
  have fixed : guard fail G (hub s, zeros) = (hub s, zeros) := by
    apply Prod.ext
    · exact h.noFinish s missing
    · funext j
      change update (fail (hub s) j) clean = clean
      rw [h.valid s j]
      rfl
  have step := h.start s hm
  have returns := (guardedPort fail F G (hub s) zeros).mpr
    ⟨step.1, h.valid s, h.next _ (h.valid s), rfl⟩
  rw [← name]
  simp only [Naming.rename, e.undo, fixed, true_and]
  refine ⟨?_, congrArg e.put returns⟩
  intro bad
  have eq := congrArg e.get bad
  simp only [e.undo] at eq
  exact step.2 (congrArg Prod.fst eq)

theorem transport (e : Naming V Y) (f g : V → V) (s : V) (d : Bool) (y : Y) :
    answer (e.rename f) (e.rename g) (e.put s) d y ↔ answer f g s d (e.get y) := by
  have injective (u v : V) : e.put u = e.put v ↔ u = v := by
    constructor
    · intro eq
      simpa only [e.undo] using congrArg e.get eq
    · exact congrArg e.put
  rw [← e.redo y]
  simp only [answer, ne_eq, port, Naming.rename, e.undo, injective]

/-- The decoder is a left inverse on *all* encoded hubs. -/
theorem decode (h : Data S P F G fail hub read) (e : Naming (Padded W I) Y) (v : V) :
    read (e.get (e.put (hub v, zeros))).1 = v := by rw [e.undo]; exact h.decode v

theorem bijection (h : Data S P F G fail hub read) (e : Naming (Padded W I) Y)
    (s : V) (L : V → Bool) (first : Y → Bool)
    (colour : ∀ v, v ≠ s → first (e.put (hub v, zeros)) = L v)
    (d : Bool) (y : Y) :
    answer (e.rename (guard fail F)) (e.rename (guard fail G)) (e.put (hub s, zeros)) d y ↔
      let v := read (e.get y).1
      answer S P s d v ∧ y = e.put (hub v, zeros) ∧ first y = L v := by
  rw [transport, allAnswers h]
  constructor
  · rintro ⟨v, hv, eq⟩
    have hy : y = e.put (hub v, zeros) := (e.redo y).symm.trans (congrArg e.put eq)
    simp only [eq, h.decode]
    exact ⟨hv, hy, hy ▸ colour v hv.1⟩
  · rintro ⟨hv, hy, _⟩
    exact ⟨_, hv, (congrArg e.get hy).trans (e.undo _)⟩

#print axioms refresh
#print axioms uniquePrefix
#print axioms roundTrip
#print axioms guardedPort
#print axioms allAnswers
#print axioms source
#print axioms decode
#print axioms bijection

end Agreement
