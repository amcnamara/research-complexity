import Std

/- Local lemmas for the geometric instance and the conversion from legal
   incidence words to total mutual pointers. These statements are generic
   so the two Lean files can be checked independently with core and Std. -/
namespace Encoding

abbrev Colour := Fin 3

def enter (a b : Colour) : Nat := if a = 0 ∧ b = 1 then 1 else 0
def count (a b c : Colour) : Nat := enter a b + enter b c + enter c a
def full (a b c : Colour) : Prop := a ≠ b ∧ b ≠ c ∧ c ≠ a
def sign (a b c : Colour) : Int :=
  if a ≠ b ∧ b ≠ c ∧ c ≠ a then
    if (a = 0 ∧ b = 1) ∨ (b = 0 ∧ c = 1) ∨ (c = 0 ∧ a = 1) then 1 else -1
  else 0

/-- Sum of oriented edge signs around one triangle. The reverse order
    counts the outgoing edges. Equality of degrees excludes both a
    through triangle and an isolate from the answers. -/
theorem triangle : ∀ a b c : Colour,
    count a b c ≤ 1 ∧ count a c b ≤ 1 ∧
    (Int.ofNat (count a b c) - Int.ofNat (count a c b) = sign a b c) ∧
    (count a b c ≠ count a c b ↔ full a b c) := by
  unfold full
  decide

theorem cancellation (a b : Colour) :
    ((enter a b : Int) - enter b a) + ((enter b a : Int) - enter a b) = 0 := by
  omega

/-- Derive strict alignment with the half sum from pairwise sign
    agreement. All other boxes of the half are recorded in rest. -/
theorem aligned (c : Int) (rest : List Int)
    (agree : ∀ x ∈ rest, (0 < c → 0 ≤ x) ∧ (c < 0 → x ≤ 0)) :
    (0 < c → 0 < c + rest.sum) ∧ (c < 0 → c + rest.sum < 0) := by
  induction rest with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨pos, neg⟩ := agree x (by simp)
    obtain ⟨p, n⟩ := ih (fun y h => agree y (by simp [h]))
    rw [List.sum_cons]
    constructor <;> intro h
    · have := pos h
      have := p h
      omega
    · have := neg h
      have := n h
      omega

section Pointers

variable {V : Type} (legal : V → Prop) [DecidablePred legal]
    (step : Bool → V → Option V)

def wire (d : Bool) (x : V) : V :=
  if legal x then (step d x).getD x else x

def hasEdge (d : Bool) (x : V) : Prop :=
  wire legal step (!d) (wire legal step d x) = x

variable (back : ∀ d x y, legal x → step d x = some y →
                    legal y ∧ step (!d) y = some x)

include back in
theorem present (x : V) (d : Bool) (ok : legal x) :
    hasEdge legal step d x ↔ step d x ≠ none ∨ step (!d) x = none := by
  cases e : step d x with
  | some y =>
    obtain ⟨valid, rev⟩ := back _ _ _ ok e
    simp [hasEdge, wire, e, ok, valid, rev]
  | none =>
    cases f : step (!d) x with
    | none => simp [hasEdge, wire, ok, e, f]
    | some y =>
      have ne : y ≠ x := by
        intro eq
        subst y
        have h := (back _ _ _ ok f).2
        simp [e] at h
      simp [hasEdge, wire, ok, e, f, ne]

include back in
theorem answers (x : V) (d : Bool) :
    (¬ hasEdge legal step d x ∧ hasEdge legal step (!d) x) ↔
      legal x ∧ step d x = none ∧ step (!d) x ≠ none := by
  by_cases ok : legal x
  · rw [present _ _ back x d ok, present _ _ back x (!d) ok]
    cases e : step d x <;> cases f : step (!d) x <;> simp [e, f, ok]
  · simp [hasEdge, wire, ok]

theorem source (s next : V) (zs : legal s) (zn : legal next) (different : next ≠ s)
    (pred : step false s = none) (succ : step true s = some next)
    (rev : step false next = some s) :
    wire legal step false s = s ∧ wire legal step true s ≠ s ∧
      wire legal step false (wire legal step true s) = s := by
  simp [wire, zs, zn, pred, succ, rev, different]

end Pointers

/-- Absolute charged mass depends only on emptiness and the parity
    of the number of full triangles. The signed sums have cancelled. -/
theorem mass (pos neg : Nat)
    (bounded : pos ≤ neg+2 ∧ neg ≤ pos+2)
    (covered : 0 < pos+neg → pos ≠ neg) :
    (pos-neg)+(neg-pos) =
      (if pos+neg = 0 then 0 else 2 - (pos+neg) % 2) := by
  split <;> omega

def absCount (x : Int) : Int := if x < 0 then -x else x

theorem winner (d : Int) :
    absCount d - absCount (1-d) = (if 0 < d then 1 else -1) := by
  unfold absCount
  split <;> split <;> split <;> omega

/-- Adding m aligned seam arcs changes both half totals while keeping
    their decision. Even a previously empty half acquires strict sign. -/
theorem patch (d m : Int) (active : 0 < m) :
    let shift := if 0 < d then m else -m
    (0 < d + shift ↔ 0 < d) ∧
      (1 - d - shift < 0 ↔ 0 < d) ∧
      d + shift ≠ 0 ∧ 1 - d - shift ≠ 0 := by
  dsimp
  split <;> omega

end Encoding

#print axioms Encoding.triangle
#print axioms Encoding.cancellation
#print axioms Encoding.aligned
#print axioms Encoding.answers
#print axioms Encoding.source
#print axioms Encoding.mass
#print axioms Encoding.winner
#print axioms Encoding.patch
