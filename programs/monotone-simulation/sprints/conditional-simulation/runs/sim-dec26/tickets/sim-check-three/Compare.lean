import Read

namespace ThreeCompare

-- Each component is a weighted sum of prefix wires. Rails need not be
-- complementary after a forcing pair. No validity bit is used by scan.
structure Rails where
  pos : Nat
  neg : Nat

def ready (x N h : Nat) (z : Rails) :=
  z.pos + z.neg + 2^h = N ∧ z.pos ≤ x ∧ x < z.pos + 2^h

def push (z : Rails) (i : Nat) (a b : Bool) : Rails :=
  ⟨z.pos + (if a then 2^i else 0), z.neg + (if b then 2^i else 0)⟩

def maj (a b c : Bool) : Bool := (a && b) || ((a || b) && c)

def spec (r : Nat) (tie : Bool) (t : Int) : Bool :=
  decide (t < (r : Int)) || (decide (t = (r : Int)) && tie)

def scan (signals : Nat → Rails → Bool × Bool)
    (finish : Rails → Bool) : Nat → Rails → Bool
  | 0, z => finish z
  | i+1, z =>
    let p := signals i z
    maj p.1 p.2 (scan signals finish i (push z i p.1 p.2))

-- The continuation may behave arbitrarily off the valid prefixes.
-- The second signal is STRICT even for a scan that must handle equality.
theorem scanSpec (x y N : Nat) (t : Int) (tie : Bool)
    (signals : Nat → Rails → Bool × Bool) (finish : Rails → Bool)
    (step : ∀ i z, ready x N (i+1) z →
      signals i z = (decide (z.pos + 2^i ≤ x), decide (t - ↑(z.pos + 2^i) < (y : Int))))
    (done : ∀ z, ready x N 0 z → finish z = spec y tie (t - z.pos))
    (h : Nat) (z : Rails) (ok : ready x N h z) :
    scan signals finish h z = spec (x+y) tie t := by
  induction h generalizing z with
  | zero =>
    rw [scan,done z ok]
    simp [ready] at ok
    have lt : t - z.pos < (y : Int) ↔ t < ((x+y : Nat) : Int) := by omega
    have eq : t - z.pos = (y : Int) ↔ t = ((x+y : Nat) : Int) := by omega
    simp only [spec,lt,eq]
  | succ i ih =>
    rw [scan,step i z ok]
    unfold ready at ok
    rw [Nat.pow_succ] at ok
    by_cases a : z.pos + 2^i ≤ x <;> by_cases b : t - ↑(z.pos + 2^i) < (y : Int)
    · have lt : t < ((x+y : Nat) : Int) := by omega
      simp only [a,b,lt,decide_true,maj,spec]
      simp
    · have next : ready x N i (push z i true false) := by
        simp [ready,push]
        omega
      simp only [a,b,decide_true,decide_false,ih _ next,maj]
      simp
    · have next : ready x N i (push z i false true) := by
        simp [ready,push]
        omega
      simp only [a,b,decide_true,decide_false,ih _ next,maj]
      simp
    · have ge : ¬t < ((x+y : Nat) : Int) := by omega
      have ne : t ≠ ((x+y : Nat) : Int) := by omega
      simp only [a,b,ge,ne,decide_false,maj,spec]
      simp

-- All cuts are for ONE score per child and raw input.
structure Child where
  r : Nat
  f : Bool
  cut : Int → Bool
  law : ∀ j, cut j = decide (j ≤ 2*(r : Int) + f.toNat)

namespace Child
def even (A : Child) (t : Int) := A.cut (2*t)
def odd (A : Child) (t : Int) := A.cut (2*t+1)

theorem evenSpec (A : Child) (t : Int) :
    A.even t = decide (t ≤ (A.r : Int)) := by
  rw [even,A.law]
  cases A.f <;> simp <;> omega

theorem oddSpec (A : Child) : A.odd A.r = A.f := by
  rw [odd,A.law]
  cases A.f <;> simp <;> omega
end Child

-- 'pay' is a positive continuation in this application. The base case
-- requires three probes even if none of the controls can be simplified.
def single (A : Child) (pay : Bool → Bool) (t : Int) : Bool :=
  A.even (t+1) || (A.even t && pay (A.odd t))

theorem singleSpec (A : Child) (pay : Bool → Bool) (t : Int) :
    single A pay t = spec A.r (pay A.f) t := by
  rw [single,A.evenSpec,A.evenSpec,spec]
  by_cases h : t = (A.r : Int)
  · subst t
    simp [A.oddSpec]
    omega
  · by_cases p : t < (A.r : Int)
    · have u : t+1 ≤ A.r := by omega
      simp [u,p]
    · have u : ¬t+1 ≤ A.r := by omega
      have v : ¬t ≤ (A.r : Int) := by omega
      simp [p,u,v,h]

def peel (d : Nat) (A : Child) (strict : Int → Bool)
    (endAt : Bool → Int → Bool) (t : Int) :=
  scan (fun i z => (A.even ↑(z.pos + 2^i), strict (t - ↑(z.pos + 2^i))))
    (fun z => endAt (A.odd z.pos) (t-z.pos)) d ⟨0,0⟩

theorem peelSpec (d : Nat) (A : Child) (y : Nat) (tie : Bool)
    (strict : Int → Bool) (endAt : Bool → Int → Bool)
    (room : A.r < 2^d)
    (hs : ∀ v, strict v = spec y false v)
    (he : ∀ v, endAt A.f v = spec y tie v)
    (t : Int) : peel d A strict endAt t = spec (A.r+y) tie t := by
  apply scanSpec A.r y (2^d) t tie
  · intro i z _
    simp [Child.evenSpec,hs,spec]
    omega
  · intro z ok
    simp [ready] at ok
    have eq : z.pos = A.r := by omega
    simp [eq,A.oddSpec,he]
  · simpa [ready] using room

def two (d : Nat) (A B : Child) (pay : Bool → Bool → Bool) :=
  peel d A (single B (fun _ => false)) (fun a => single B (pay a))

theorem twoSpec (d : Nat) (A B : Child) (pay : Bool → Bool → Bool)
    (room : A.r < 2^d) (t : Int) :
    two d A B pay t = spec (A.r+B.r) (pay A.f B.f) t :=
  peelSpec d A B.r _ _ _ room (singleSpec B _) (singleSpec B _) t

def three (d : Nat) (A B C : Child) (pay : Bool → Bool → Bool → Bool) :=
  peel d A (two d B C (fun _ _ => false)) (fun a => two d B C (pay a))

theorem threeSpec (d : Nat) (A B C : Child) (pay : Bool → Bool → Bool → Bool)
    (ra : A.r < 2^d) (rb : B.r < 2^d) (t : Int) :
    three d A B C pay t = spec (A.r+(B.r+C.r)) (pay A.f B.f C.f) t :=
  peelSpec d A _ _ _ _ ra (twoSpec d B C _ rb) (twoSpec d B C _ rb) t

-- The parity of k is static at each level of play. Even queries are
-- strict at k/2 - 1. Odd queries pay majority on the equality slice.
def joint (d : Nat) (A B C : Child) (k : Nat) : Bool :=
  three d A B C (fun a b c => decide (k%2 = 1) && maj a b c) (((k : Int)-1)/2)

theorem jointSpec (d : Nat) (A B C : Child) (room : A.r+(B.r+C.r) < 2^d)
    (k : Nat) :
    joint d A B C k = true ↔ k ≤ 2*(A.r+(B.r+C.r)) + (maj A.f B.f C.f).toNat := by
  rw [joint,threeSpec _ _ _ _ _ (by omega) (by omega),spec]
  cases h : maj A.f B.f C.f <;> simp <;> omega

theorem readout (d : Nat) (A B C : Child) (room : A.r+(B.r+C.r) < 2^d) :
    RunRead.play (joint d A B C) d 0 = (A.r+(B.r+C.r), maj A.f B.f C.f) :=
  RunRead.transcript _ _ _ _ (jointSpec d A B C room) room

-- Buy a separate scalar cut every time one is requested. For every
-- digit and once at the exit a level buys one head cut and one tail.
def twoPrice (m : Nat) := m * (1+3)
def threePrice (m : Nat) := m * (1 + twoPrice m)
def probes (d : Nat) := (d+1) * threePrice (d+1)

theorem cubic (d : Nat) : probes d ≤ 5 * (d+1)^3 := by
  let m := d+1
  change m * (m * (1 + m * (1+3))) ≤ 5 * m^3
  have h : 1 + m*(1+3) ≤ m*5 := by unfold m; omega
  calc
    _ ≤ m * (m * (m*5)) := Nat.mul_le_mul_left m (Nat.mul_le_mul_left m h)
    _ = 5 * m^3 := by rw [Nat.mul_comm 5, Nat.pow_succ, Nat.pow_two, Nat.mul_assoc, Nat.mul_assoc]

-- Two d-bit trials subtracted from a top-level cutoff. Check sign and
-- range before forming twice the residual or addressing the table.
theorem residual (d : Nat) (t : Int) (a b : Nat)
    (lo : -1 ≤ t) (hi : t < (2^d : Nat))
    (ha : a < 2^d) (hb : b < 2^d) :
    -((2^(d+1) : Nat) : Int) ≤ t-a-b ∧ t-a-b+1 < ((2^(d+1) : Nat) : Int) := by
  rw [Nat.pow_succ]
  have h := Nat.two_pow_pos d
  omega

-- Least inversion budget expressed by the first integer power that fits.
theorem save {q d D dx dg dy replacement delta : Nat} (positive : 1 ≤ q)
    (split : dx + dg + dy ≤ D) (change : replacement + delta ≤ dg)
    (fit : 1 + D - delta ≤ 2^(q-1))
    (least : ∀ k : Nat, 1 + dx + replacement + dy ≤ 2^k → d ≤ k) :
    d + 1 ≤ q := by
  have := least (q-1) (by omega)
  omega

#print axioms scanSpec
#print axioms singleSpec
#print axioms peelSpec
#print axioms threeSpec
#print axioms jointSpec
#print axioms readout
#print axioms cubic
#print axioms residual
#print axioms save
end ThreeCompare
