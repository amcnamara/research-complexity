import Std

/- The list at each coordinate is in input order. No independence, injectivity
   or equal visit count is assumed. Empty lists are allowed. -/
namespace TapeLayout

def bad (a b : Bool) : Nat := if a = b then 0 else 1

def errors (a : Bool) : List Bool → Nat
  | [] => 0
  | b :: bs => bad a b + errors a bs

def misses (start : Bool) : List Bool → Nat
  | [] => 0
  | b :: bs => bad start b + misses b bs

theorem changes (bs : List Bool) (start truth : Bool) :
    misses start bs ≤ bad start truth + 2 * errors truth bs := by
  induction bs generalizing start with
  | nil => simp [misses, errors]
  | cons b bs ih =>
    have step : bad start b + bad b truth ≤ bad start truth + 2 * bad truth b := by
      cases start <;> cases b <;> cases truth <;> decide
    rw [misses, errors]
    have := ih b
    omega

abbrev Visits := List (List Bool)

def totalMisses : Visits → Nat
  | [] => 0
  | bs :: rest => misses false bs + totalMisses rest

def distance : Visits → Nat
  | [] => 0
  | bs :: rest => min (errors false bs) (errors true bs) + distance rest

def choose (bs : List Bool) : Bool := decide (errors true bs < errors false bs)

def cost (vs : Visits) (seed : List Bool) : Nat :=
  ((vs.zip seed).map (fun p => errors p.2 p.1)).sum

theorem optimal (vs : Visits) :
    cost vs (vs.map choose) = distance vs := by
  induction vs with
  | nil => rfl
  | cons bs rest ih =>
    have head : errors (choose bs) bs = min (errors false bs) (errors true bs) := by
      by_cases h : errors true bs < errors false bs
      · simp [choose, h, Nat.min_eq_right (Nat.le_of_lt h)]
      · simp [choose, h, Nat.min_eq_left (Nat.le_of_not_lt h)]
    change errors (choose bs) bs + cost rest (rest.map choose) =
        min (errors false bs) (errors true bs) + distance rest
    rw [head, ih]

theorem lower (vs : Visits) (seed : List Bool) (len : seed.length = vs.length) :
    distance vs ≤ cost vs seed := by
  induction vs generalizing seed with
  | nil => simp [distance]
  | cons bs rest ih =>
    cases seed with
    | nil => simp at len
    | cons b tail =>
      have recBound := ih tail (by simpa using len)
      change distance (bs :: rest) ≤ errors b bs + cost rest tail
      rw [distance]
      cases b <;> omega

theorem quota (vs : Visits) :
    totalMisses vs ≤ vs.length + 2 * distance vs := by
  induction vs with
  | nil => simp [totalMisses]
  | cons bs rest ih =>
    have h₀ := changes bs false false
    have h₁ := changes bs false true
    simp only [bad, ↓reduceIte, Bool.false_eq_true] at h₀ h₁
    rw [totalMisses, List.length_cons, distance]
    omega

theorem certificate (vs : Visits) (e : Nat) :
    (∃ seed, List.length seed = vs.length ∧ cost vs seed ≤ e) ↔ distance vs ≤ e := by
  constructor
  · rintro ⟨seed, len, h⟩
    exact Nat.le_trans (lower vs seed len) h
  · intro h
    exact ⟨vs.map choose, by simp, by rwa [optimal]⟩

#print axioms changes
#print axioms quota
#print axioms certificate

end TapeLayout
