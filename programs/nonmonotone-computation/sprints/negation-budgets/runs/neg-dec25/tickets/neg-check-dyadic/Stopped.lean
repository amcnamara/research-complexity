import Dyadic

/-!
A circuit sampler is a single rule on finite prefixes. Its values strictly
below a stop are immaterial. No bound on depth or number of distinct rows is
needed. All counts at depth j have denominator 2^j. The cost counts bits
actually read, with truncation at j. The analytic and circuit-size arguments
that supply the error and non-extraction hypotheses are separate.
-/
namespace Stopped
open Dyadic

variable {X : Type} {z : X} {g : X → Prop}

structure Row (z : X) where
  rank : (Nat → X) → Bool
  out : (Nat → X) → Bool
  inc : ∀ v i x, v i = z → (rank v).toNat ≤ (rank (put v i x)).toNat

abbrev Tree (z : X) := List Bool → Option (Row z)

def child (s : Tree z) (b : Bool) : Tree z := fun p => s (b :: p)

/-- Sum a charge over completed prefixes, padding any earlier stop. -/
def tally (w : Row z → Nat) : Nat → Tree z → Nat
  | 0, s => match s [] with
    | none => 0
    | some r => w r
  | j+1, s => match s [] with
    | some r => 2^(j+1) * w r
    | none => tally w j (child s false) + tally w j (child s true)

def cost : Nat → Tree z → Nat
  | 0, _ => 0
  | j+1, s => match s [] with
    | some _ => 0
    | none => 2^(j+1) + cost j (child s false) + cost j (child s true)

def done (j : Nat) (s : Tree z) := tally (fun _ => 1) j s
def U (j : Nat) (s : Tree z) (v : Nat → X) := tally (fun r => (r.rank v).toNat) j s
def Y (j : Nat) (s : Tree z) (v : Nat → X) := tally (fun r => (r.out v).toNat) j s

theorem mono (a b : Row z → Nat) (le : ∀ r, a r ≤ b r) (j : Nat) (s : Tree z) :
    tally a j s ≤ tally b j s := by
  induction j generalizing s with
  | zero => cases h : s [] <;> simp [tally, h, le]
  | succ j ih =>
    cases h : s [] with
    | none => simpa [tally, h] using Nat.add_le_add (ih (child s false)) (ih (child s true))
    | some r => simpa [tally, h] using Nat.mul_le_mul_left (2^(j+1)) (le r)

theorem add (a b : Row z → Nat) (j : Nat) (s : Tree z) :
    tally (fun r => a r + b r) j s = tally a j s + tally b j s := by
  induction j generalizing s with
  | zero => cases h : s [] <;> simp [tally, h]
  | succ j ih =>
    cases h : s [] <;> simp [tally, h, ih, Nat.mul_add] <;> omega

/-- The wrong completed answers at each input fit in the error budget
of the entire depth. No conditioning on termination by this depth. -/
structure Errors (g : X → Prop) (j : Nat) (s : Tree z) : Prop where
  pos : ∀ v, hit g v → tally (fun r => 1 - (r.out v).toNat) j s ≤ 2^j / 3
  neg : ∀ v, ¬hit g v → Y j s v ≤ 2^j / 3

theorem rows {s : Tree z} {j : Nat} (e : Errors g j s) :
    ListBounds g z (done j s) (2^j / 3) (U j s) (Y j s) := by
  refine ⟨fun v => mono _ _ ?_ j s, fun v i x hv => mono _ _ ?_ j s, ?_, e.neg⟩
  · intro r
    cases r.rank v <;> decide
  · exact fun r => r.inc v i x hv
  · intro v hv
    have h := add (fun r : Row z => (r.out v).toNat)
      (fun r => 1 - (r.out v).toNat) j s
    have f : (fun r : Row z => (r.out v).toNat + (1 - (r.out v).toNat)) = fun _ => 1 := by
      funext r
      cases r.out v <;> decide
    rw [f] at h
    unfold done Y
    rw [h]
    exact Nat.add_le_add_left (e.pos v hv) _

theorem full {s : Tree z} {j : Nat} (e : Errors g j s)
    (hz : ¬g z) (cap : done j s = 2^j) :
    extracts g z (done j s) (2^j / 3) (U j s) (Y j s) := by
  have b := rows e
  rw [cap] at b ⊢
  exact fair j b hz

/-- Longer strings give two copies of each old bill plus one extra bit
for each copy of a prefix on which the sampler was still reading. -/
theorem step (j : Nat) (s : Tree z) :
    cost (j+1) s + 2 * done j s = 2 * cost j s + 2^(j+1) := by
  unfold done
  induction j generalizing s with
  | zero => cases h : s [] <;> simp [cost, tally, h]
  | succ j ih =>
    have l := ih (child s false)
    have r := ih (child s true)
    conv => rhs; lhs; rhs; rw [cost]
    rw [cost, tally, Nat.pow_succ _ (j+1)]
    cases h : s [] <;> simp <;> omega

theorem evenPower (k : Nat) : 2^(2*k) % 3 = 1 := by
  induction k with
  | zero => decide
  | succ k ih =>
    rw [Nat.mul_succ, Nat.pow_succ, Nat.pow_succ]
    omega

/-- On the first 2k levels assume that no cheap completed-list test can
compute the block. Divide by 3 times 2^(2k) for the truncated mean bound. -/
theorem mean (s : Tree z) (hz : ¬g z) (k : Nat)
    (err : ∀ j, j < 2*k → Errors g j s)
    (hard : ∀ j, j < 2*k →
      ¬extracts g z (done j s) (2^j / 3) (U j s) (Y j s)) :
    8 * 2^(2*k) ≤ 3 * cost (2*k) s + 8 := by
  induction k with
  | zero => simp [cost]
  | succ k ih =>
    rw [Nat.mul_succ] at err hard ⊢
    have prev := ih (fun j hj => err j (by omega)) (fun j hj => hard j (by omega))
    have gap (j : Nat) (hj : j < 2*k+2) : 2^j % 3 ≤ 2^j - done j s :=
      unfinished j (rows (err j hj)) hz (hard j hj)
    have a := gap (2*k) (by omega)
    have b := gap (2*k+1) (by omega)
    have e := evenPower k
    have c := step (2*k) s
    have d := step (2*k+1) s
    have odd : 2^(2*k+1) % 3 = 2 := by rw [Nat.pow_succ]; omega
    rw [e] at a
    rw [odd] at b
    rw [Nat.pow_succ] at c b
    rw [Nat.pow_succ, Nat.pow_succ] at d ⊢
    rw [show 2*k+1+1 = 2*k+2 by omega] at d
    omega

#print axioms rows
#print axioms full
#print axioms step
#print axioms mean
end Stopped
