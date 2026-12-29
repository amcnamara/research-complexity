import Std

/- Finite mutual edges, their signed cut and their endpoint parity.
   The vertex list enumerates the whole type exactly once. -/
namespace EndpointCheck

variable {V : Type}

def total (xs : List V) (f : V → Int) := (xs.map f).sum

private theorem pointwise {xs : List V} {f g : V → Int}
    (h : ∀ x, f x = g x) : total xs f = total xs g := by rw [funext h]

@[simp] private theorem zeroTotal (xs : List V) :
    total xs (fun _ => 0) = 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [total] at ih ⊢; exact ih

private theorem subTotal (xs : List V) (f g : V → Int) :
    total xs (fun x => f x - g x) = total xs f - total xs g := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp [total] at ih ⊢; omega

private theorem transpose (xs ys : List V) (a : V → V → Int) :
    total xs (fun x => total ys (a x)) =
      total ys (fun y => total xs (fun x => a x y)) := by
  have addTotal (f g : V → Int) :
      total ys (fun y => f y + g y) = total ys f + total ys g := by
    induction ys with
    | nil => rfl
    | cons y ys ih => simp [total] at ih ⊢; omega
  induction xs with
  | nil => exact (zeroTotal ys).symm
  | cons x xs ih =>
    change total ys (a x) + total xs (fun z => total ys (a z)) =
      total ys (fun y => a x y + total xs (fun z => a z y))
    rw [ih, addTotal]

variable [DecidableEq V]

private theorem spike (xs : List V) (t : V) (c : Int)
    (nd : xs.Nodup) (mem : t ∈ xs) :
    total xs (fun x => if x = t then c else 0) = c := by
  have absent (ys : List V) (h : t ∉ ys) :
      total ys (fun x => if x = t then c else 0) = 0 := by
    induction ys with
    | nil => rfl
    | cons y ys ih =>
      simp only [List.mem_cons, not_or] at h
      simpa [total, Ne.symm h.1] using ih h.2
  induction xs with
  | nil => simp at mem
  | cons x xs ih =>
    obtain ⟨hx, hd⟩ := List.nodup_cons.mp nd
    rw [List.mem_cons] at mem
    by_cases h : x = t
    · subst x
      have z := absent xs hx
      simp [total] at z ⊢
      omega
    · simpa [total, h] using ih hd (mem.resolve_left (Ne.symm h))

variable (S P : V → V)

def arc (u v : V) : Int := if S u = v ∧ P v = u then 1 else 0
def inc (v : V) : Int := if S (P v) = v then 1 else 0
def out (v : V) : Int := if P (S v) = v then 1 else 0
def delta (v : V) : Int := inc S P v - out S P v
abbrev endpoint (v : V) : Prop :=
  (S (P v) = v ∧ P (S v) ≠ v) ∨ (S (P v) ≠ v ∧ P (S v) = v)

variable (xs : List V) (nd : xs.Nodup) (all : ∀ x, x ∈ xs)
include nd all in
theorem column (v : V) : total xs (fun u => arc S P u v) = inc S P v := by
  refine Eq.trans ?_ (spike xs (P v) (inc S P v) nd (all _))
  apply pointwise
  intro u
  by_cases h : u = P v
  · subst u; simp [arc, inc]
  · simp [arc, h, Ne.symm h]

include nd all in
theorem row (u : V) : total xs (arc S P u) = out S P u := by
  refine Eq.trans ?_ (spike xs (S u) (out S P u) nd (all _))
  apply pointwise
  intro v
  by_cases h : v = S u
  · subst v; simp [arc, out]
  · simp [arc, h, Ne.symm h]

variable (red : V → Bool)

def flux : Int := total xs (fun v => if red v then delta S P v else 0)
def crossing (a b : Bool) : Int :=
  total xs (fun u => total xs (fun v =>
    if red u = a ∧ red v = b then arc S P u v else 0))

include nd all in
theorem cut : flux S P xs red =
    crossing S P xs red false true - crossing S P xs red true false := by
  let arrivals := fun u v => if red v then arc S P u v else 0
  let departures := fun u v => if red u then arc S P u v else 0
  calc
    flux S P xs red = total xs (fun v =>
        total xs (fun u => arrivals u v) - total xs (departures v)) := by
      apply pointwise
      intro v
      cases h : red v with
      | false => simp [arrivals, departures, h]
      | true =>
        simp only [arrivals, departures, h, if_true, delta]
        rw [column S P xs nd all, row S P xs nd all]
    _ = _ := by
      rw [subTotal, transpose xs xs (fun v u => arrivals u v)]
      unfold crossing
      rw [← subTotal, ← subTotal]
      apply pointwise
      intro u
      rw [← subTotal, ← subTotal]
      apply pointwise
      intro v
      cases hu : red u <;> cases hv : red v <;> simp [arrivals, departures, hu, hv]

include nd all in
theorem balance : total xs (delta S P) = 0 := by
  simpa [flux, crossing] using cut S P xs nd all (fun _ => true)

private theorem neutral (v : V) (h : ¬endpoint S P v) : delta S P v = 0 := by
  by_cases hi : S (P v) = v <;> by_cases ho : P (S v) = v <;>
    simp [endpoint, delta, inc, out, hi, ho] at h ⊢

variable (s : V) (hp : P s = s) (hs : S s ≠ s) (hm : P (S s) = s)

include hp hs hm in
theorem origin : endpoint S P s ∧ delta S P s = -1 := by
  simp [endpoint, delta, inc, out, hp, hs, hm]

include nd all hp hs hm in
theorem another : ∃ v, v ≠ s ∧ endpoint S P v := by
  apply Classical.byContradiction
  intro h
  have hz : total xs (delta S P) = -1 := by
    refine Eq.trans ?_ (spike xs s (-1) nd (all s))
    apply pointwise
    intro v
    by_cases e : v = s
    · subst v; simpa using (origin S P s hp hs hm).2
    · rw [if_neg e]
      exact neutral S P v (fun he => h ⟨v, e, he⟩)
  have h0 := balance S P xs nd all
  omega

def redEnds : Int := total xs (fun v => if red v = true ∧ endpoint S P v then 1 else 0)
def redSources : Int := total xs (fun v =>
  if red v = true ∧ S (P v) ≠ v ∧ P (S v) = v then 1 else 0)

/-- Exact correction to the signed sum, even on mixed inputs. -/
theorem correction : redEnds S P xs red = flux S P xs red + 2 * redSources S P xs red := by
  have localEq (v : V) :
      (if red v = true ∧ endpoint S P v then (1 : Int) else 0) =
      (if red v then delta S P v else 0) +
      2 * (if red v = true ∧ S (P v) ≠ v ∧ P (S v) = v then 1 else 0) := by
    cases h : red v <;> by_cases hi : S (P v) = v <;> by_cases ho : P (S v) = v <;>
      simp [endpoint, delta, inc, out, h, hi, ho]
  induction xs with
  | nil => rfl
  | cons v vs ih =>
    simp only [redEnds, flux, redSources, total, List.map_cons, List.sum_cons] at ih ⊢
    rw [localEq v, ih]
    omega

variable (blue : red s = false) (b : Bool)
variable (agree : ∀ v, v ≠ s → endpoint S P v → red v = b)

include nd all hp hs hm blue agree in
theorem forced : flux S P xs red = (if b then 1 else 0) := by
  cases b with
  | false =>
    refine Eq.trans ?_ (zeroTotal xs)
    apply pointwise
    intro v
    by_cases e : v = s
    · subst v; simp [blue]
    by_cases he : endpoint S P v
    · simp [agree v e he]
    · simp [neutral S P v he]
  | true =>
    have hz : flux S P xs red =
        total xs (fun v => delta S P v - (if v = s then -1 else 0)) := by
      apply pointwise
      intro v
      by_cases e : v = s
      · subst v; simp [blue, (origin S P s hp hs hm).2]
      by_cases he : endpoint S P v
      · simp [e, agree v e he]
      · simp [e, neutral S P v he]
    rw [hz, subTotal, balance S P xs nd all, spike xs s (-1) nd (all s)]
    rfl

include nd all hp hs hm blue agree in
theorem identities :
    let bit : Int := if b then 1 else 0
    flux S P xs red = bit ∧
    crossing S P xs red false true - crossing S P xs red true false = bit ∧
    redEnds S P xs red % 2 = bit := by
  have he := forced S P xs nd all red s hp hs hm blue b agree
  have hc := cut S P xs nd all red
  have hp' := correction S P xs red
  dsimp only
  refine ⟨he, hc.symm.trans he, ?_⟩
  rw [hp', he]
  cases b <;> simp <;> omega

include nd all hp hs hm agree in
/-- The two existential predicates restrict to opposite promise sides. -/
theorem witnessColour (c : Bool) :
    (∃ v, v ≠ s ∧ endpoint S P v ∧ red v = c) ↔ c = b := by
  constructor
  · rintro ⟨v, ne, he, hc⟩
    exact hc.symm.trans (agree v ne he)
  · intro h
    obtain ⟨v, ne, he⟩ := another S P xs nd all s hp hs hm
    exact ⟨v, ne, he, (agree v ne he).trans h.symm⟩

#print axioms column
#print axioms row
#print axioms balance
#print axioms origin
#print axioms another
#print axioms cut
#print axioms correction
#print axioms identities
#print axioms witnessColour

end EndpointCheck
