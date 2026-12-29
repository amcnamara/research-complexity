import Std

/- V is the type of valid histories. The two Boolean tags designate
   the first and second incidence respectively. A missing incidence
   proposes self. Sign is the product of all signed fields. -/
namespace HistoryPorts

structure Rules (V : Type) where
  root : V
  answer : V → Prop
  positive : V → Bool
  go : V → Bool → V
  initial : positive root = true
  start : ¬ answer root
  first : ∀ v, go v false = v ↔ v = root
  second : ∀ v, go v true = v ↔ answer v
  /- Within an incidence (last sign flip or matched replay) the
     sign changes. Across incidences (append/delete) it is fixed. -/
  mate : ∀ v i, go v i ≠ v →
    (go (go v i) i = v ∧ positive (go v i) = !positive v) ∨
    (go (go v i) (!i) = v ∧ positive (go v i) = positive v)

variable {V : Type} (r : Rules V)

def S (v : V) := r.go v (r.positive v)
def P (v : V) := r.go v (!r.positive v)

theorem forward (v : V) (h : S r v ≠ v) : P r (S r v) = v := by
  unfold P S
  rcases r.mate v (r.positive v) h with ⟨pair, sign⟩ | ⟨pair, sign⟩
  · rw [sign, Bool.not_not, pair]
  · rw [sign, pair]

theorem backward (v : V) (h : P r v ≠ v) : S r (P r v) = v := by
  unfold S P
  rcases r.mate v (!r.positive v) h with ⟨pair, sign⟩ | ⟨pair, sign⟩
  · rw [sign, pair]
  · rw [sign]
    simpa only [Bool.not_not] using pair

theorem strict : P r r.root = r.root ∧ S r r.root ≠ r.root ∧
    P r (S r r.root) = r.root := by
  have h : S r r.root ≠ r.root := by
    simpa [S, r.initial, r.second] using r.start
  exact ⟨by simp [P, r.initial, r.first], h, forward r _ h⟩

def exactAt (v : V) :=
  v ≠ r.root ∧ ¬ (P r (S r v) = v ↔ S r (P r v) = v)

theorem answers (v : V) : exactAt r v ↔ r.answer v := by
  by_cases eq : v = r.root
  · subst v
    simp [exactAt, r.start]
  have first : r.go v false ≠ v := mt (r.first v).mp eq
  by_cases ans : r.answer v
  · have stop := (r.second v).mpr ans
    cases sign : r.positive v with
    | false =>
      have hs : S r v ≠ v := by simpa [S, sign] using first
      have hp : P r v = v := by simpa [P, sign] using stop
      simp [exactAt, eq, forward r _ hs, hp, hs, ans]
    | true =>
      have hp : P r v ≠ v := by simpa [P, sign] using first
      have hs : S r v = v := by simpa [S, sign] using stop
      simp [exactAt, eq, backward r _ hp, hs, hp, ans]
  · have move := mt (r.second v).mp ans
    have both (i : Bool) : r.go v i ≠ v := by cases i <;> assumption
    have hs : S r v ≠ v := both _
    have hp : P r v ≠ v := both _
    simp [exactAt, ans, forward r _ hs, backward r _ hp]

/-- A fixed layout accepts a word only if it re-encodes exactly.
    This also covers storing payload and label coordinates. -/
structure Layout (X Y : Type) where
  enc : X → Y
  dec : Y → Option X
  left : ∀ v, dec (enc v) = some v
  right : ∀ w v, dec w = some v → enc v = w

variable {W : Type} (e : Layout V W)

def liftMap (f : V → V) (w : W) : W :=
  match e.dec w with
  | none => w
  | some v => e.enc (f v)

theorem embedded (f : V → V) (v : V) :
    liftMap e f (e.enc v) = e.enc (f v) := by
  simp [liftMap, e.left]

theorem same (v u : V) : e.enc v = e.enc u ↔ v = u := by
  constructor
  · intro h
    have a := congrArg e.dec h
    simpa [e.left] using a
  · exact congrArg e.enc

theorem sourceWord :
    liftMap e (P r) (e.enc r.root) = e.enc r.root ∧
    liftMap e (S r) (e.enc r.root) ≠ e.enc r.root ∧
    liftMap e (P r) (liftMap e (S r) (e.enc r.root)) = e.enc r.root := by
  simp only [embedded, ne_eq, same]
  exact strict r

theorem decoded (w : W) :
    (w ≠ e.enc r.root ∧ ¬ (liftMap e (P r) (liftMap e (S r) w) = w ↔
        liftMap e (S r) (liftMap e (P r) w) = w)) ↔
      ∃ v, e.dec w = some v ∧ r.answer v := by
  cases h : e.dec w with
  | none =>
    have loop (f : V → V) : liftMap e f w = w := by simp [liftMap, h]
    simp [loop]
  | some x =>
    have eq := e.right w x h
    subst w
    simp only [embedded, ne_eq, same, Option.some.injEq]
    simpa [exactAt] using answers r x

#print axioms sourceWord
#print axioms decoded
#print axioms strict
#print axioms answers
end HistoryPorts
