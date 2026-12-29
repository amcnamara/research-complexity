import Std

/- Matching is internal to a box. The crossing of a shared edge supplies
   the other incidence. Use zero-based ranks among each sign separately. -/
namespace BoxPorts

inductive Port (i o : Nat) where
  | incoming (r : Fin i)
  | outgoing (r : Fin o)

variable {i o : Nat}

def mate : Port i o → Option (Port i o)
  | .incoming r => if h : r.val < o then some (.outgoing ⟨r.val,h⟩) else none
  | .outgoing r => if h : r.val < i then some (.incoming ⟨r.val,h⟩) else none

def enters : Port i o → Bool
  | .incoming _ => true
  | .outgoing _ => false

theorem mate_reverse {x y : Port i o} (e : mate x = some y) :
    mate y = some x ∧ enters y = !enters x := by
  cases x with
  | incoming r =>
    by_cases h : r.val < o
    · simp [mate, h] at e
      subst y
      simp [mate, enters, r.isLt]
    · simp [mate, h] at e
  | outgoing r =>
    by_cases h : r.val < i
    · simp [mate, h] at e
      subst y
      simp [mate, enters, r.isLt]
    · simp [mate, h] at e

theorem excess (x : Port i o) (h : mate x = none) :
    (enters x = true ∧ o < i) ∨ (enters x = false ∧ i < o) := by
  cases x with
  | incoming r =>
    have : ¬ r.val < o := by intro l; simp [mate,l] at h
    exact .inl ⟨rfl, by omega⟩
  | outgoing r =>
    have : ¬ r.val < i := by intro l; simp [mate,l] at h
    exact .inr ⟨rfl, by omega⟩

theorem has_end : (∃ x : Port i o, mate x = none) ↔ i ≠ o := by
  constructor
  · rintro ⟨x,hx⟩
    rcases excess x hx with ⟨_,h⟩ | ⟨_,h⟩ <;> omega
  · intro ne
    by_cases hi : o < i
    · exact ⟨.incoming ⟨o,hi⟩, by simp [mate]⟩
    · exact ⟨.outgoing ⟨i,by omega⟩, by simp [mate]⟩

/-- 'rest' is the signed sum of the other boxes in this half. -/
theorem vote (side : Bool) (x : Port i o) (hx : mate x = none)
    (rest d : Int)
    (agree : (o ≤ i ∧ 0 ≤ rest) ∨ (i ≤ o ∧ rest ≤ 0))
    (total : (i : Int) - o + rest = if side then d else 1-d) :
    (if enters x then side else !side) = decide (0 < d) := by
  rcases excess x hx with ⟨e,h⟩ | ⟨e,h⟩ <;> cases side <;>
    simp [e] at * <;> omega

end BoxPorts

namespace Placement

structure EndPoint where
  sink : Bool
  color : Bool

def side (v : EndPoint) : Bool := if v.sink then v.color else !v.color

def sign (v : EndPoint) : Int := if v.sink then 1 else -1

def mass : List EndPoint → Int
  | [] => 0
  | v :: vs => sign v + mass vs

def right : List EndPoint → Int
  | [] => 0
  | v :: vs => (if side v then sign v else 0) + right vs

theorem same_half (x y : EndPoint) (color : x.color = y.color)
    (h : side x = side y) : x.sink = y.sink := by
  cases x with
  | mk a c =>
    cases y with
    | mk b d =>
      cases a <;> cases b <;> cases c <;> cases d <;> simp_all [side]

private theorem bound (b : Bool) (vs : List EndPoint)
    (h : ∀ v ∈ vs, v.color = b) :
    if b then mass vs ≤ right vs else right vs ≤ 0 := by
  induction vs with
  | nil => cases b <;> simp [mass, right]
  | cons v vs ih =>
    have hv := h v (by simp)
    have hh := ih (fun w hw => h w (List.mem_cons_of_mem _ hw))
    cases b <;> cases s : v.sink <;> simp [mass, right, side, sign, s, hv] at * <;> omega

theorem threshold (b : Bool) (vs : List EndPoint)
    (h : ∀ v ∈ vs, v.color = b) (one : mass vs = 1) :
    decide (0 < right vs) = b := by
  have lim := bound b vs h
  cases b <;> simp at * <;> omega

end Placement

#print axioms BoxPorts.mate_reverse
#print axioms BoxPorts.has_end
#print axioms BoxPorts.vote
#print axioms Placement.same_half
#print axioms Placement.threshold
